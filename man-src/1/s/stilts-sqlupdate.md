---
title: "stilts-sqlupdate(1)"
name: "stilts-sqlupdate"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-sqlupdate/"
description: "stilts-sqlupdate – Updates values in an SQL table"
---

<p>stilts-sqlupdate – Updates values in an SQL table</p> <h2>SYNOPSIS</h2>
<pre><code>stilts sqlupdate [db=&lt;jdbc-url&gt;] [user=&lt;value&gt;] [password=&lt;value&gt;] [select=&lt;select-stmt&gt;] [assign=&lt;col&gt;=&lt;expr&gt;] [progress=true|false]</code></pre><h2>DESCRIPTION</h2>
<p><i>sqlupdate</i> updates values in an existing table in an SQL database. The rows to update are specified, as a normal SELECT statement, using the <i>select</i> parameter. Each column to update, and the value to write to it, are given using the <i>assign</i> parameter.</p>

<p>Why not just use the database's own UPDATE statement? In most cases, that would be a much better idea. However, using <i>sqlupdate</i> you can write values using STILTS's expression language, and hence take advantage of its various functions, without having to embed them into the database. SQL column names can be used as variables in these expressions, in the same way that table column names are used as variables in other commands such as <i>tpipe</i>.</p>

<p>This command can only be used if you have access to an SQL database via JDBC. The details of how to configure a JDBC connection to a database are discussed in SUN/256 - obviously you will need a database to connect to and appropriate write permissions on it as well as the relevant drivers.</p>

<p>This is a somewhat specialised command, and several (database/driver-specific) things can go wrong with it. If you do not have a fairly good understanding of the database with which you are using it then you may run into problems (but then you'd be unlikely to have the permissions to do the updates in any case).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>db=</b><i>&lt;jdbc-url&gt;</i></dt> 

</dl>
<p>URL which defines a connection to a database. This has the form <i>jdbc:&lt;subprotocol&gt;:&lt;subname&gt;</i> - the details are database- and driver-dependent. Consult Sun's JDBC documentation and that for the particular JDBC driver you are using for details. Note that the relevant driver class will need to be on your classpath and referenced in the <i>jdbc.drivers</i> system property as well for the connection to be made.</p> <dl> 
<dt><b>user=</b><i>&lt;value&gt;</i></dt> 

</dl>
<p>User name for logging in to SQL database. Defaults to the current username.</p> <dl> 
<dt><b>password=</b><i>&lt;value&gt;</i></dt> 

</dl>
<p>Password for logging in to SQL database.</p> <dl> 
<dt><b>select=</b><i>&lt;select-stmt&gt;</i></dt> 

</dl>
<p>Gives the full text (including &quot;<i>SELECT</i>&quot;) of the SELECT statement to identify which rows undergo updates.</p> <dl> 
<dt><b>assign=</b><i>&lt;col&gt;=&lt;expr&gt;</i></dt> 

</dl>
<p>Assigns new values for a given column. The assignment is made in the form <i>&lt;colname&gt;=&lt;expr&gt;</i> where <i>&lt;colname&gt;</i> is the name of a column in the SQL table and <i>&lt;expr&gt;</i> is the text of an expression using STILTS's expression language, as described in SUN/256. SQL table column names or $ID identifiers may be used as variables in the usual way.</p><p>This parameter may be supplied more than once to effect multiple assignments, or multiple assignments may be made by separating them with semicolons in the value of this parameter.</p>
 <dl> 
<dt><b>progress=</b><i>true|false</i></dt> 

</dl>
<p>If true, a spinner will be drawn on standard error which shows how many rows have been updated so far.</p> <h2>SEE ALSO</h2>
<p><b>stilts</b>(1)</p>
<p>If the package stilts-doc is installed, the full documentation <b>SUN/256</b> is available in HTML format: <br/> file:///usr/share/doc/stilts/sun256/index.html</p> <h2>VERSION</h2>
<p>STILTS version 3.5.4-debian</p>
<p>This is the Debian version of Stilts, which lack the support of some file formats and network protocols. For differences see <br/> file:///usr/share/doc/stilts/README.Debian</p> <h2>AUTHOR</h2>
<p>Mark Taylor (Bristol University)</p>
