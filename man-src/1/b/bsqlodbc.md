---

title: "bsqlodbc(1)"
name: "bsqlodbc"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bsqlodbc/"
description: "bsqlodbc – batch SQL script processor using ODBC"
---

<p><code>bsqlodbc</code> – batch SQL script processor using ODBC</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>bsqlodbc</code></td> <td>[<code>-hqv</code>] [<code>-U</code> <var>username</var>] [<code>-P</code> <var>password</var>] [<code>-S</code> <var>server</var>] [<code>-D</code> <var>database</var>] [<code>-i</code> <var>input_file</var>] [<code>-o</code> <var>output_file</var>] [<code>-e</code> <var>error_file</var>] [<code>-t</code> <var>field_term</var>] [<code>-V</code> <var>odbc_version</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>bsqlodbc</code> is a utility program distributed with FreeTDS.</p>
<p><code>bsqlodbc</code> is a non-interactive equivalent of the ‘<code>isql</code>’ utility programs distributed by Sybase and Microsoft. Like them, <code>bsqlodbc</code> uses the command ‘<code>go</code>’ on a line by itself as a separator between batches. The last batch need not be followed by ‘<code>go</code>’.</p>
<p><code>bsqlodbc</code> makes use of the ODBC API provided by FreeTDS. This API is of course also available to application developers.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-U</code> <var>username</var></dt> 
<dd>Database server login name.</dd> 
<dt><code>-P</code> <var>password</var></dt> 
<dd>Database server password.</dd> 
<dt><code>-S</code> <var>server</var></dt> 
<dd>Database server to which to connect.</dd> 
<dt><code>-D</code> <var>database</var></dt> 
<dd>Database to use.</dd> 
<dt><code>-i</code> <var>input_file</var></dt> 
<dd>Name of script file, containing SQL.</dd> 
<dt><code>-o</code> <var>output_file</var></dt> 
<dd>Name of output file, holding result data.</dd> 
<dt><code>-e</code> <var>error_file</var></dt> 
<dd>Name of file for errors.</dd> 
<dt><code>-t</code> <var>field_term</var></dt> 
<dd>Specifies the field terminator. Default is two spaces ( ‘<code>  </code>’ ). Recognized escape sequences are tab ( ‘<code>\t</code>’ ), carriage return ( ‘<code>\r</code>’ ), newline ( ‘<code>\n</code>’ ), and backslash ( ‘<code>\\</code>’ ).</dd> 
<dt><code>-h</code></dt> 
<dd>Print column headers with the data to the same file.</dd> 
<dt><code>-q</code></dt> 
<dd>Do not print column metadata, return status, or rowcount. Overrides <code>-h</code>.</dd> 
<dt><code>-v</code></dt> 
<dd>Verbose mode, for more information about the ODBC interaction. This also reports the result set metadata, including and return code. All verbose data are written to standard error (or <code>-e</code>), so as not to interfere with the data stream.</dd> 
<dt><code>-V</code> <var>odbc_version</var></dt> 
<dd>Specify ODBC version (2 or 3).</dd>
</dl> <h2>NOTES</h2>
<p><code>bsqlodbc</code> is a filter; it reads from standard input, writes to standard output, and writes errors to standard error. The <code>-i</code>, <code>-o</code>, and <code>-e</code> options override these defaults.</p> <h2>EXIT STATUS</h2>
<p><code>bsqlodbc</code> exits 0 on success, and &gt;0 if the server cannot process the query.</p> <h2>HISTORY</h2>
<p><code>bsqlodbc</code> first appeared in FreeTDS 0.65.</p> <h2>AUTHORS</h2>
<p>The <code>bsqlodbc</code> utility was written by James K. Lowden ⟨jklowden@freetds.org⟩.</p>
