param([Parameter(Mandatory, Position=0)][string]$Path)

# Typora's "After Export" command. Update only Pandoc-generated list levels.
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.IO.Compression.FileSystem
$file = Get-Item -LiteralPath $Path
if ($file.Extension -ne '.docx') { throw 'Expected a DOCX file.' }
$temp = Join-Path $file.DirectoryName ([IO.Path]::GetRandomFileName())
$w = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
try {
    # Work on a sibling copy so a failed update leaves the original intact.
    [IO.File]::Copy($file.FullName, $temp)
    $zip = [IO.Compression.ZipFile]::Open($temp, 'Update')
    try {
        $part = $zip.GetEntry('word/numbering.xml')
        if (!$part) { return }
        $xml = [Xml.XmlDocument]::new()
        $xml.XmlResolver = $null
        $stream = $part.Open()
        try { $xml.Load($stream) } finally { $stream.Dispose() }
        $ns = [Xml.XmlNamespaceManager]::new($xml.NameTable)
        $ns.AddNamespace('w', $w)
        $changed = $false
        foreach ($list in $xml.SelectNodes('/w:numbering/w:abstractNum', $ns)) {
            $id = $list.GetAttribute('abstractNumId', $w)
            $nsid = $list.SelectSingleNode('w:nsid', $ns)
            if (!$nsid -or $nsid.GetAttribute('val', $w).TrimStart('0') -ne "A$id") { continue }
            foreach ($level in $list.SelectNodes('w:lvl', $ns)) {
                $index = [int]$level.GetAttribute('ilvl', $w) + 1
                $indent = $level.SelectSingleNode('w:pPr/w:ind', $ns)
                $align = $level.SelectSingleNode('w:lvlJc', $ns)
                if (!$indent -or !$align -or $indent.GetAttribute('left', $w) -ne (720 * $index) -or
                    $indent.GetAttribute('hanging', $w) -notin @('480', '360') -or
                    $level.SelectSingleNode('w:pPr/w:tabs', $ns)) { continue }

                # Twips: 24 pt per level, 7 pt after the right-aligned label.
                # A blank marker denotes a continuation paragraph.
                $left = [string](480 * $index)
                $label = $level.SelectSingleNode('w:lvlText', $ns).GetAttribute('val', $w)
                $gap = if ($label.Trim()) { '140' } else { '0' }
                [void]$align.SetAttribute('val', $w, 'right')
                [void]$indent.SetAttribute('left', $w, $left)
                [void]$indent.SetAttribute('hanging', $w, $gap)
                $tabs = $xml.CreateElement('w', 'tabs', $w)
                $tab = $xml.CreateElement('w', 'tab', $w)
                [void]$tab.SetAttribute('val', $w, 'num')
                [void]$tab.SetAttribute('pos', $w, $left)
                [void]$tabs.AppendChild($tab)
                [void]$indent.ParentNode.InsertBefore($tabs, $indent)
                $changed = $true
            }
        }
        if (!$changed) { return }
        $stream = $part.Open()
        try { $stream.SetLength(0); $xml.Save($stream) } finally { $stream.Dispose() }
    } finally { $zip.Dispose() }
    # WSL's network filesystem supports rename but not ReplaceFile.
    if ($file.FullName -match '^\\\\wsl(\.localhost|\$)\\') {
        $backup = $temp + '.original'
        [IO.File]::Move($file.FullName, $backup)
        try {
            [IO.File]::Move($temp, $file.FullName)
        } catch {
            [IO.File]::Move($backup, $file.FullName)
            throw
        }
        [IO.File]::Delete($backup)
    } else {
        [IO.File]::Replace($temp, $file.FullName, [NullString]::Value)
    }
} finally {
    if ([IO.File]::Exists($temp)) { [IO.File]::Delete($temp) }
}
