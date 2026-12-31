---

title: "fisql(1)"
name: "fisql"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fisql/"
description: "fisql – interactive SQL shell"
---

<p><code>fisql</code> – interactive SQL shell</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>fisql</code></td> <td>[<code>-eFgpnvXY</code>] [<code>-a</code> <var>display_charset</var>] [<code>-A</code> <var>packet_size</var>] [<code>-c</code> <var>cmdend</var>] [<code>-D</code> <var>database</var>] [<code>-E</code> <var>editor</var>] [<code>-h</code> <var>headers</var>] [<code>-H</code> <var>hostname</var>] [<code>-i</code> <var>inputfile</var>] [<code>-I</code> <var>interfaces_file</var>] [<code>-J</code> <var>client_charset</var>] [<code>-l</code> <var>login_timeout</var>] [<code>-m</code> <var>errorlevel</var>] [<code>-o</code> <var>outputfile</var>] [<code>-P</code> <var>password</var>] [<code>-s</code> <var>colseparator</var>] [<code>-S</code> <var>server</var>] [<code>-t</code> <var>timeout</var>] [<code>-U</code> <var>username</var>] [<code>-w</code> <var>width</var>] [<code>-y</code> <var>sybase_dir</var>] [<code>-z</code> <var>language</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>fisql</code> is very similar to the ‘<code>isql</code>’ utility programs distributed by Sybase and Microsoft. Like them, <code>fisql</code> uses the command ‘<code>go</code>’ on a line by itself as a separator between batches.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-a</code> <var>display_charset</var></dt> 
<dd>The client charset name. Not implemented.</dd> 
<dt><code>-A</code> <var>packet_size</var></dt> 
<dd>Set protocol packet size. You should not need to set this parameter.</dd> 
<dt><code>-c</code> <var>cmdend</var></dt> 
<dd>Command terminator, defaults to ‘<code>go</code>’.</dd> 
<dt><code>-D</code></dt> 
<dd>Database name on the server to use.</dd> 
<dt><code>-e</code></dt> 
<dd>Echo SQL input (usually in outputfile)</dd> 
<dt><code>-E</code> <var>editor</var></dt> 
<dd>Specify an editor to invoke. Defaults to vi.</dd> 
<dt><code>-F</code></dt> 
<dd>FIPS mode ON. Server returns a message (but processes the query anyway) when it encounters a non-standard SQL command.</dd> 
<dt><code>-g</code></dt> 
<dd>Display a brief help message</dd> 
<dt><code>-h</code> <var>headers</var></dt> 
<dd>Number of rows after which to repeat the column headers. Default is once per resultset.</dd> 
<dt><code>-H</code> <var>hostname</var></dt> 
<dd>Hostname of the client machine as it will be told to the server.</dd> 
<dt><code>-I</code> <var>interfaces_file</var></dt> 
<dd>Name of the interfaces or freetds.conf file to use.</dd> 
<dt><code>-i</code> <var>inputfile</var></dt> 
<dd>Name of script file, containing SQL.</dd> 
<dt><code>-J</code> <var>client_charset</var></dt> 
<dd>Not implemented.</dd> 
<dt><code>-l</code> <var>login_timeout</var></dt> 
<dd>How long to wait for the server to acknowledge a login attempt.</dd> 
<dt><code>-m</code> <var>errorlevel</var></dt> 
<dd>For errors of the severity level specified or higher, print only the message number, state, and error level. Below that level, print nothing.</dd> 
<dt><code>-n</code></dt> 
<dd>Suppress line numbers in echoed output.</dd> 
<dt><code>-o</code> <var>outputfile</var></dt> 
<dd>Name of output file, holding result data.</dd> 
<dt><code>-p</code></dt> 
<dd>Prints performance statistics. Not implemented.</dd> 
<dt><code>-P</code> <var>password</var></dt> 
<dd>Database server password.</dd> 
<dt><code>-s</code> <var>colseparator</var></dt> 
<dd>The column separator. Default is space. Shell metacharacters require quoting.</dd> 
<dt><code>-S</code> <var>server</var></dt> 
<dd>Database server to which to connect.</dd> 
<dt><code>-t</code> <var>timeout</var></dt> 
<dd>The query timeout, in seconds. How long to wait for a query to be processed. The default is indefinitely, or as determined by freetds.conf.</dd> 
<dt><code>-U</code> <var>username</var></dt> 
<dd>Database server login name.</dd> 
<dt><code>-v</code></dt> 
<dd>Display version and copyright.</dd> 
<dt><code>-w</code> <var>width</var></dt> 
<dd>How many characters wide to print the output. Defaults to 80.</dd> 
<dt><code>-X</code></dt> 
<dd>Use encrypted login. Not implemented in FreeTDS.</dd> 
<dt><code>-y</code> sybase_dir</dt> 
<dd>Sets the <code>SYBASE</code> environment variable. Not used by FreeTDS.</dd> 
<dt><code>-Y</code></dt> 
<dd>Use chained transactions.</dd> 
<dt><code>-z</code> <var>language</var></dt> 
<dd>Name of a language for fisql's prompts and messages. Cf. DBSETLNATLANG.</dd>
</dl> <h2>NOTES</h2>
<p><code>fisql</code> is a filter; it reads from standard input, writes to standard output, and writes errors to standard error. The <code>-i</code>, <code>-o</code>, and <code>-e</code> options override these defaults.</p>
<p><code>fisql</code> uses the DB-Library API provided by FreeTDS. It was first implemented using Sybase's own library and continues to work with it. Before (and after) modifying it, it would be well to test it with Sybase's library to assure compatibility between it and FreeTDS. EXIT STATUS</p>
<p><code>fisql</code> exits 0 on success, and &gt;0 if the server cannot process the query.</p>
<p><code>fisql</code> will report any errors returned by the server, but will continue processing. In a production environment, this behavior may be insufficiently stringent. To make it extremely intolerant of errors, change the message and error handlers to call <a href="/docs/linux/man/3-exit/">exit</a>(3).</p> <h2>HISTORY</h2>
<p><code>fisql</code> first appeared in FreeTDS 0.65.</p> <h2>AUTHORS</h2>
<p>The <code>fisql</code> utility was written by Nicholas S. Castellano ⟨entropy@freetds.org⟩, who contributed it to the FreeTDS project under the terms of the GPL.</p> <h2>BUGS</h2>
<p>Requires the GNU readline library.</p>
