---
title: "stilts-sqlclient(1)"
name: "stilts-sqlclient"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-sqlclient/"
description: "stilts-sqlclient – Executes SQL statements"
---

<p>stilts-sqlclient – Executes SQL statements</p> <h2>SYNOPSIS</h2>
<pre><code>stilts sqlclient [db=&lt;jdbc-url&gt;] [user=&lt;value&gt;] [password=&lt;value&gt;] [sql=&lt;sql&gt;] [ofmt=&lt;out-format&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><i>sqlclient</i> is a simple command-line client for use with SQL databases. One or more SQL statements can be supplied using the <i>sql</i> parameter. The result of each statement may be one or more update counts (for update-type statements) or tables (for query-type statements). Tables will be written to standard output in a format given by the <i>ofmt</i> parameter. Update results and timing information will be written to standard error.</p>

<p>In most cases, you will find life easier if you use either the database's own command-line or GUI client, or, if you require STILTS-type format conversion or post-processing, a <i>jdbc:</i>-format URL for the <i>in</i> parameter of the <i>tpipe</i> or <i>tcopy</i> commands (see SUN/256 for more explanation of the latter). However, this command enables you to submit multiple queries over the same JDBC connection, including ones which do not generate a tabular result. It may be useful if a command-line client is not available to you for the database you are using.</p>

<p>This command can only be used if you have access to an SQL database via JDBC. The details of how to configure a JDBC connection to a database are discussed in SUN/256 - obviously you will need a database to connect to and appropriate permissions on it as well as the relevant drivers.</p>

<p><b>This command is experimental</b>, and it may be enhanced, renamed or withdrawn in future releases.</p>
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
<dt><b>sql=</b><i>&lt;sql&gt;</i></dt> 

</dl>
<p>Text of an SQL statement for execution. This parameter may be repeated, or statements may be separated by semicolon (&quot;<i>;</i>&quot;) characters.</p> <dl> 
<dt><b>ofmt=</b><i>&lt;out-format&gt;</i></dt> 

</dl>
<p>Specifies the format in which the output table will be written (one of the ones in SUN/256 - matching is case-insensitive and you can use just the first few letters). If it has the special value &quot;<i>(auto)</i>&quot; (the default), then the output filename will be examined to try to guess what sort of file is required usually by looking at the extension. If it's not obvious from the filename what output format is intended, an error will result.</p> <h2>SEE ALSO</h2>
<p><b>stilts</b>(1)</p>
<p>If the package stilts-doc is installed, the full documentation <b>SUN/256</b> is available in HTML format: <br/> file:///usr/share/doc/stilts/sun256/index.html</p> <h2>VERSION</h2>
<p>STILTS version 3.5.4-debian</p>
<p>This is the Debian version of Stilts, which lack the support of some file formats and network protocols. For differences see <br/> file:///usr/share/doc/stilts/README.Debian</p> <h2>AUTHOR</h2>
<p>Mark Taylor (Bristol University)</p>
