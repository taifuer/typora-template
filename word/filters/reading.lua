-- Pandoc writes table widths and code span styles directly into the DOCX.
-- Only supply defaults when those would override the intended reading layout.
if FORMAT ~= 'docx' then return {} end

function Table(tbl)
  local columns = tbl.colspecs
  for _, col in ipairs(columns) do
    if (col[2] or 0) > 0 then return end
  end
  for _, col in ipairs(columns) do
    col[2] = 1 / #columns
  end
  tbl.colspecs = columns
  return tbl
end

function Link(link)
  return link:walk {
    Code = function(code)
      return pandoc.Span(pandoc.Str(code.text), {['custom-style'] = 'Linked Code'})
    end
  }
end
