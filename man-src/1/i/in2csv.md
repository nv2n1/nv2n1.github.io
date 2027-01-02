---
title: "in2csv(1)"
name: "in2csv"
section: "1"
letter: "i"
url: "/docs/linux/man/1-in2csv/"
description: "in2csv – in2csv Documentation"
---

<p>in2csv – in2csv Documentation</p> <h2>DESCRIPTION</h2>
<p>Converts various tabular data formats into CSV.</p>
<p>Converting fixed width requires that you provide a schema file with the &quot;-s&quot; option. The schema file should have the following format:</p> 
<pre>column,start,length
name,0,30
birthday,30,10
age,40,3
</pre>
<p>The header line is required though the columns may be in any order:</p> 
<pre>usage: in2csv [-h] [-d DELIMITER] [-t] [-q QUOTECHAR] [-u {0,1,2,3}] [-b]
              [-p ESCAPECHAR] [-z FIELD_SIZE_LIMIT] [-e ENCODING] [-L LOCALE]
              [-S] [--blanks] [--null-value NULL_VALUES [NULL_VALUES ...]]
              [--date-format DATE_FORMAT] [--datetime-format DATETIME_FORMAT]
              [-H] [-K SKIP_LINES] [-v] [-l] [--zero] [-V]
              [-f {csv,dbf,fixed,geojson,json,ndjson,xls,xlsx}] [-s SCHEMA]
              [-k KEY] [-n] [--sheet SHEET] [--write-sheets WRITE_SHEETS]
              [--use-sheet-names] [--reset-dimensions]
              [--encoding-xls ENCODING_XLS] [-y SNIFF_LIMIT] [-I]
              [FILE]
Convert common, but less awesome, tabular data formats to CSV.
positional arguments:
  FILE                  The CSV file to operate on. If omitted, will accept
                        input as piped data via STDIN.
optional arguments:
  -h, --help            show this help message and exit
  -f {csv,dbf,fixed,geojson,json,ndjson,xls,xlsx}, --format {csv,dbf,fixed,geojson,json,ndjson,xls,xlsx}
                        The format of the input file. If not specified will be
                        inferred from the file type.
  -s SCHEMA, --schema SCHEMA
                        Specify a CSV-formatted schema file for converting
                        fixed-width files. See web documentation.
  -k KEY, --key KEY     Specify a top-level key to look within for a list of
                        objects to be converted when processing JSON.
  -n, --names           Display sheet names from the input Excel file.
  --sheet SHEET         The name of the Excel sheet to operate on.
  --write-sheets WRITE_SHEETS
                        The names of the Excel sheets to write to files, or
                        &quot;-&quot; to write all sheets.
  --use-sheet-names     Use the sheet names as file names when --write-sheets
                        is set.
  --reset-dimensions    Ignore the sheet dimensions provided by the XLSX file.
  --encoding-xls ENCODING_XLS
                        Specify the encoding of the input XLS file.
  -y SNIFF_LIMIT, --snifflimit SNIFF_LIMIT
                        Limit CSV dialect sniffing to the specified number of
                        bytes. Specify &quot;0&quot; to disable sniffing entirely, or
                        &quot;-1&quot; to sniff the entire file.
  -I, --no-inference    Disable type inference (and --locale, --date-format,
                        --datetime-format, --no-leading-zeroes) when parsing
                        CSV input.
 Some command-line flags only pertain to specific input formats.
</pre>
<p>See also: <i>Arguments common to all tools</i>.</p>
<p><b>NOTE:</b></p> <p>The &quot;ndjson&quot; format refers to &quot;newline delimited JSON&quot;, as used by many streaming APIs.</p><p><b>NOTE:</b></p> <p>If an XLS looks identical to an XLSX when viewed in Excel, they may not be identical as CSV. For example, XLSX has an integer type, but XLS doesn't. Numbers that look like integers from an XLS will have decimals in CSV, but those from an XLSX won't.</p><p><b>NOTE:</b></p> <p>To convert from HTML, consider <i>messytables</i>.</p><h2>EXAMPLES</h2>
<p>Convert the 2000 census geo headers file from fixed-width to CSV and from latin-1 encoding to utf8:</p> 
<pre>in2csv -e iso-8859-1 -f fixed -s examples/realdata/census_2000/census2000_geo_schema.csv examples/realdata/census_2000/usgeo_excerpt.upl
</pre>
<p><b>NOTE:</b></p> <p>A library of fixed-width schemas is maintained in the <b>ffs</b> project:</p><p><i>https://github.com/wireservice/ffs</i></p>
<p>Convert an Excel .xls file:</p> 
<pre>in2csv examples/test.xls
</pre>
<p>Standardize the formatting of a CSV file (quoting, line endings, etc.):</p> 
<pre>in2csv examples/realdata/FY09_EDU_Recipients_by_State.csv
</pre>
<p>Fetch csvkit's open issues from the GitHub API, convert the JSON response into a CSV and write it to a file:</p> 
<pre>curl https://api.github.com/repos/wireservice/csvkit/issues?state=open | in2csv -f json -v
</pre>
<p>Convert a DBase DBF file to an equivalent CSV:</p> 
<pre>in2csv examples/testdbf.dbf
</pre>
<p>This tool names unnamed headers. To avoid that behavior, run:</p> 
<pre>in2csv --no-header-row examples/test.xlsx | tail -n +2
</pre>
<h2>TROUBLESHOOTING</h2>
<p>If an error like the following occurs when providing an input file in CSV or Excel format:</p> 
<pre>ValueError: Row 0 has 11 values, but Table only has 1 columns.
</pre>
<p>Then the input file might have initial rows before the header and data rows. You can skip such rows with <b>--skip-lines</b> (<b>-K</b>):</p> 
<pre>in2csv --skip-lines 3 examples/test_skip_lines.csv
</pre>
<p>If an XLSX file yields too few rows or too few columns, then the application that created the file might have <i>incorrectly set the worksheet's dimensions</i>. Try again with the <b>--reset-dimensions</b> option.</p> <h2>AUTHOR</h2>
<p>Christopher Groskopf and contributors</p> <h2>COPYRIGHT</h2>
<p>2016, Christopher Groskopf and James McKinney</p>
