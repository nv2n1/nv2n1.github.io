---

title: "bsqldb(1)"
name: "bsqldb"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bsqldb/"
description: "bsqldb – batch SQL script processor using DB-Library"
---

<p><code>bsqldb</code> – batch SQL script processor using DB-Library</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>bsqldb</code></td> <td>[<code>-hqv</code>] [<code>-S</code> <var>servername</var>] [<code>-D</code> <var>database</var>] [<code>-U</code> <var>username</var>] [<code>-P</code> <var>password</var>] [<code>-i</code> <var>input_file</var>] [<code>-o</code> <var>output_file</var>] [<code>-e</code> <var>error_file</var>] [<code>-H</code> <var>hostname</var>] [<code>-t</code> <var>field_term</var>] [<code>-R</code> <var>pivot_description</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>bsqldb</code> is a utility program distributed with FreeTDS. <code>bsqldb</code> is a non-interactive equivalent of the &quot;isql&quot; utility programs distributed by Sybase and Microsoft. Like them, <code>bsqldb</code> uses the command &quot;go&quot; on a line by itself as a separator between batches. The last batch need not be followed by &quot;go&quot;. <code>bsqldb</code> makes use of the DB-Library API provided by FreeTDS. This API is of course also available to application developers.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-D</code> <var>database</var></dt> 
<dd>Database to use.</dd> 
<dt><code>-H</code> <var>hostname</var></dt> 
<dd>hostname Override name of client sent to server.</dd> 
<dt><code>-P</code> <var>password</var></dt> 
<dd>Database server password.</dd> 
<dt><code>-S</code> <var>servername</var></dt> 
<dd>Database server to which to connect.</dd> 
<dt><code>-U</code> <var>username</var></dt> 
<dd>Database server login name. If username is not provided, a domain login is attempted for TDS 7+ connections.</dd> 
<dt><code>-e</code> <var>error_file</var></dt> 
<dd>Name of file for errors.</dd> 
<dt><code>-h</code></dt> 
<dd>Print column headers with the data to the same file.</dd> 
<dt><code>-i</code> <var>input_file</var></dt> 
<dd>Name of script file, containing SQL.</dd> 
<dt><code>-o</code> <var>output_file</var></dt> 
<dd>Name of output file, holding result data.</dd> 
<dt><code>-q</code></dt> 
<dd>Do not print column metadata, return status, or rowcount. Overrides <code>-h</code>.</dd> 
<dt><code>-t</code> <var>field_term</var></dt> 
<dd>Specifies the field terminator. Default is two spaces (' '). Recognized escape sequences are tab ('\t'), carriage return ('\r'), newline ('\n'), and backslash ('\\').</dd> 
<dt><code>-v</code></dt> 
<dd>Verbose mode, for more information about the DB-Library interaction. This also reports the result set metadata, including and return code. All verbose data are written to standard error (or <code>-e</code>), so as not to interfere with the data stream.</dd> 
<dt><code>-R</code> <var>pivot_description</var></dt> 
<dd>Specify pivot trasformation. The format is ⟨<var>down columns</var>⟩ ⟨<var>across columns</var>⟩ ⟨<var>function</var>⟩ ⟨<var>value</var>⟩. Columns are specified but numbers. The format of <var>down columns</var> and <var>across columns</var> is a comma separated list of columns. <var>function</var> is either count, sum, min or max.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><code>DSQUERY</code> default <var>servername</var></p> <h2>NOTES</h2>
<p><code>bsqldb</code> is a filter; it reads from standard input, writes to standard output, and writes errors to standard error. The <code>-i</code>, <code>-o</code>, and <code>-e</code> options override these defaults.</p>
<p>The source code for <code>bsqldb</code> is intended as a model for DB-Library users. DB-Library has a rich set of functions, and it can be hard sometimes to understand how to use them, particularly the first time. If you find something about the source code unclear, you are encouraged to email the author your comments.</p> <h2>EXIT STATUS</h2>
<p><code>bsqldb</code> exits 0 on success, and &gt;0 if the server cannot process the query.</p>
<p>For messages with severity &gt; 10, <code>bsqldb</code> calls <a href="/docs/linux/man/3-exit/">exit</a>(3) with the severity level. For example, if the severity level is 16, <code>bsqldb</code> will return an exit status of 16 to the shell.</p> <h2>HISTORY</h2>
<p><code>bsqldb</code> first appeared in FreeTDS 0.63.</p> <h2>AUTHORS</h2>
<p>The <code>bsqldb</code> utility was written by James K. Lowden ⟨jklowden@freetds.org⟩.</p> <h2>BUGS</h2>
<p>Microsoft servers as of SQL Server 7.0 SP 3 do not return output parameters unless the RPC functions are used. This means <code>bsqldb</code> cannot return output parameters for stored procedures with these servers.</p>
