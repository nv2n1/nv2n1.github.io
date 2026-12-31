---

title: "freebcp(1)"
name: "freebcp"
section: "1"
letter: "f"
url: "/docs/linux/man/1-freebcp/"
description: "freebcp – bulk loading utility for Sybase and Microsoft databases"
---

<p><code>freebcp</code> – bulk loading utility for Sybase and Microsoft databases</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>freebcp</code></td> <td>[[⟨<var>database</var>⟩.]⟨<var>owner</var>⟩.]⟨<var>object_name</var>⟩ {<var>in</var> | <var>[query]</var><var>out</var>} <var>datafile</var> {<code>-c</code> | <code>-n</code> | <code>-f</code> <var>formatfile</var>} [<code>-S</code> <var>servername</var>] [<code>-D</code> <var>dbname</var>] [<code>-U</code> <var>username</var>] [<code>-P</code> <var>password</var>] [<code>-b</code> <var>batchsize</var>] [<code>-F</code> <var>firstrow</var>] [<code>-L</code> <var>lastrow</var>] [<code>-e</code> <var>errfile</var>] [<code>-I</code> <var>interfaces</var>] [<code>-m</code> <var>maxerror</var>] [<code>-t</code> <var>field_term</var>] [<code>-r</code> <var>row_term</var>] [<code>-h</code> <var>hints</var>] [<code>-T</code> <var>textsize</var>] [<code>-A</code> <var>packet_size</var>] [<code>-O</code> <var>options</var>] [<code>-i</code> <var>inputfile</var>] [<code>-o</code> <var>outputfile</var>] [<code>-C</code> <var>charset</var>] [<code>-EdVv</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>freebcp</code> is a utility program distributed with FreeTDS. <code>freebcp</code> replicates (in part at least) the functionality of the bcp utility programs distributed by Sybase and Microsoft. <code>freebcp</code> makes use of the DB-Library bcp API provided by FreeTDS. This API is also available to application developers.</p>
<p>The manual pages or online help for Sybase or SQL Server can be referenced for more detailed information on bcp functionality.</p> <h2>TABLES AND FILES</h2>
<dl> 
<dt><var>database</var></dt> 
<dd>The name of the database containing object to be copied. Optional if the table/view is in the default database for <var>username</var>.</dd> 
<dt><var>schema</var></dt> 
<dd>The schema of the object being copied. If not provided, the default schema for <var>username</var> is used.</dd> 
<dt><var>object</var></dt> 
<dd>The name of the database object you wish to access, typically a table. It can also be a view. All views can be read; some can be written, subject to constraints. With <var>queryout</var>, <var>object</var> can also be an SQL query.</dd> 
<dt><var>in</var></dt> 
<dd>Copy data from a host file to a database table.</dd> 
<dt><var>out</var></dt> 
<dd>Copy data from a database table to a host file.</dd> 
<dt><var>queryout</var></dt> 
<dd>indicates that <var>table_name</var> is in fact SQL, rather than a database object. <code>freebcp</code> will execute the query and write the results to a file. (It is a good idea to have the query return one and only one result set.)</dd> 
<dt><var>datafile</var></dt> 
<dd>The name of an operating system file.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><code>-A</code> <var>packet_size</var></dt> 
<dd>Set the size of a TDS packet to packet_size. Not sure why you would want to do this, except as an experiment.</dd> 
<dt><code>-D</code> <var>dbname</var></dt> 
<dd>The name of the default database to use. Overrides default database associated with the login account. Causes <code>freebcp</code> to issue a <code>USE</code> <var>dbname</var> command immediately after logging in, before commencing BCP operations.</dd> 
<dt><code>-E</code></dt> 
<dd>Write the data in datafile to the table's IDENTITY column. Without this flag, the identity data present in the datafile will be ignored, and new IDENTITY values will be generated for the imported rows.</dd> 
<dt><code>-F</code> <var>firstrow</var></dt> 
<dd>The first row to copy from the input file or database table. The default is the first row, row 1.</dd> 
<dt><code>-I</code> <var>interfaces</var></dt> 
<dd>The name and location of the interfaces file to search when connecting to servername. Overrides freetds.conf.</dd> 
<dt><code>-L</code> <var>lastrow</var></dt> 
<dd>The last row to copy from an input file or database table. The default is the last row.</dd> 
<dt><code>-O</code> <var>options</var></dt> 
<dd>SQL text to set connection options prior to the bcp operation. If <var>options</var> is a valid filename, the SQL is read from the file instead. Sometimes needed for <var>queryout</var>. Example: <code>-O `SET QUOTED_IDENTIFIER ON'</code>.</dd> 
<dt><code>-P</code> <var>password</var></dt> 
<dd>The password associated with <var>username</var>.</dd> 
<dt><code>-S</code> <var>servername</var></dt> 
<dd>The name of the Database Server to which to connect.</dd> 
<dt><code>-T</code> <var>textsize</var></dt> 
<dd>For text or image columns, set the maximum number of characters to request from the server. Defaults to the setting in freetds.conf. If not specified anywhere, defaults to the full size of the data.</dd> 
<dt><code>-U</code> <var>username</var></dt> 
<dd>A database login name. For TDS 7+ connections, a domain login is attempted if <var>username</var> is not provided.</dd> 
<dt><code>-b</code> <var>batchsize</var></dt> 
<dd>The number of rows per batch of data copied. Batching applies only when you are bulk copying into the database. Each batch of data is effectively “committed” into the database. The default value for <var>batchsize</var> is 1000.</dd> 
<dt><code>-c</code></dt> 
<dd>The host data file is (or will be) in &quot;character&quot; format, i.e., a text file. Encoding is determined by the client charset attribute in freetds.conf.</dd> 
<dt><code>-d</code></dt> 
<dd>Turn off any logging. (Unintuitive, perhaps.)</dd> 
<dt><code>-e</code> <var>errfile</var></dt> 
<dd>Write errors to <var>errfile</var>. For uploads. Includes line and column information, and the row data.</dd> 
<dt><code>-f</code> <var>formatfile</var></dt> 
<dd>The format of the host data file is described by <var>formatfile</var>. The layout of <var>formatfile</var> is identical to that understood by the Sybase and Microsoft bcp utilities, but is too complicated to describe here.</dd> 
<dt><code>-h</code> <var>hints</var></dt> 
<dd>Set bcp hints. For valid values, cf. <code>bcp_options</code>() in the FreeTDS Reference Manual.</dd> 
<dt><code>-m</code> <var>maxerror</var></dt> 
<dd>Stop after encountering <var>maxerror</var> errors. Default 10.</dd> 
<dt><code>-n</code></dt> 
<dd>The host data file is in “native” format. This is a format that <code>freebcp</code> will be able to process, but is not portable or readable.</dd> 
<dt><code>-r</code> <var>row_term</var></dt> 
<dd>The row terminator for a character file. May be more than one character. Default is newline ('\n'). Cf. <code>-c</code>, above.</dd> 
<dt><code>-t</code> <var>field_term</var></dt> 
<dd>The field terminator for character file. Also known as a column delimiter. May be more than one character. Default is tab ('\t'). Cf. <code>-c</code>, above.</dd> 
<dt><code>-v</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>-V</code></dt> 
<dd>Print the version information and exit.</dd> 
<dt><code>-i</code> <var>inputfile</var></dt> 
<dd>Read input data from file specified.</dd> 
<dt><code>-o</code> <var>outputfile</var></dt> 
<dd>Write output data to file specified.</dd> 
<dt><code>-C</code> <var>charset</var></dt> 
<dd>Specify character set to use to talk to server.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><code>DSQUERY</code> default <var>servername</var></p> <h2>NOTES</h2>
<p>When connecting to a Sybase database server, it is required that the TDS 5.0 protocol be used. When connecting to a Microsoft SQL Server 2000 database server, the TDS 7 (or later) protocol is required.</p>
<p>Sybase and Microsoft define different versions of the bcp portion of TDS 4.2. Because FreeTDS has no way of knowing which type of server it's connected to, <code>freebcp</code> does not support version 4.2 of the TDS protocol.</p> <h2>HISTORY</h2>
<p><code>freebcp</code> first appeared in FreeTDS 0.60</p> <h2>AUTHORS</h2>
<p>The <code>freebcp</code> utility was written by Bill Thompson ⟨thompbil@exchange.uk.ml.com⟩</p> <h2>BUGS</h2>
<p>Currently, there is no support for text data types in <code>freebcp</code>, when SQL Server 2000 is the target server.</p>
