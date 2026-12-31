---

title: "mdb-sql(1)"
name: "mdb-sql"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdb-sql/"
description: "mdb-sql – SQL interface to MDB Tools"
---

<p><b>mdb-sql </b>- SQL interface to MDB Tools <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>mdb-sql [-HFp] [-d char] [-i file] [-o file] [database]
mdb-sql -h|--help
mdb-sql --version</code></pre><h2>DESCRIPTION</h2>
<p><b>mdb-sql</b> is a utility program distributed with MDB Tools.</p>
<p><b>mdb-sql</b> allows querying of an MDB <i>database</i> using a limited SQL subset language.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-H</b>, <b>--no-header</b></b></dt> 
<dd>Suppress header row.</dd> 
<dt><b><b>-F</b>, <b>--no-footer</b></b></dt> 
<dd>Suppress footer row.</dd> 
<dt><b><b>-p</b>, <b>--no-pretty-print</b></b></dt> 
<dd>Turn off pretty printing. By default results are printed in an ascii table format which looks nice but is not conducive to manipulating the output with unix tools. This option prints output plainly in a tab separated format.</dd> 
<dt><b><b>-d</b>, <b>--delimiter</b> <i>char</i></b></dt> 
<dd>Specify an alternative column delimiter. If no delimiter is specified, columns will be delimited by a tab character if pretty printing (<b>-p</b>) is turned off. If pretty printing is enabled this option is meaningless.</dd> 
<dt><b><b>-i</b>, <b>--input</b> <i>file</i></b></dt> 
<dd>Specify an input <i>file</i>. This option allows an input <i>file</i> containing the SQL to be passed to <b>mdb-sql</b>. See Notes.</dd> 
<dt><b><b>-o</b>, <b>--output</b> <i>file</i></b></dt> 
<dd>Specify an output <i>file</i>. This option allows the name of an output <i>file</i> to be used instead of stdout.</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Print the mdbtools version and exit.</dd>
</dl> <h2>COMMANDS</h2>
<p><b>mdb-sql</b> in interactive mode takes some special commands.</p>
<dl> 
<dt><b>connect to <i>database</i></b></dt> 
<dd>If no <i>database</i> was specified on the command line this command is necessary before any querys are issued. It also allows the switching of databases once in the tool.</dd> 
<dt><b>disconnect</b></dt> 
<dd>Will disconnect from the current <i>database</i>.</dd> 
<dt><b>go</b></dt> 
<dd>Each batch is sent to the parser using the 'go' command.</dd> 
<dt><b>reset</b></dt> 
<dd>A batch can be cleared using the 'reset' command.</dd> 
<dt><b>list tables</b></dt> 
<dd>The list tables command will display a list of available tables in this <i>database</i>, similar to the mdb-tables utility on the command line.</dd> 
<dt><b>describe table &lt;table&gt;</b></dt> 
<dd>Will display the column information for the specified table.</dd> 
<dt><b>quit</b></dt> 
<dd>Will exit the tool.</dd>
</dl> <h2>SQL LANGUAGE</h2>
<p>The currently implemented SQL subset is quite small, supporting only single table queries, no aggregates, and limited support for WHERE clauses. Here is a brief synopsis of the supported language.</p>
<dl> 
<dt><b>select:</b></dt> 
<dd>SELECT &lt;top clause&gt; [* | &lt;column list&gt;] FROM &lt;table&gt; WHERE &lt;where clause&gt; &lt;limit clause&gt;</dd> 
<dt><b>top clause:</b></dt> 
<dd>TOP &lt;integer&gt; [ PERCENT ]</dd> 
<dt><b>column list:</b></dt> 
<dd>&lt;column&gt; [, &lt;column list&gt;]</dd>
</dl>
<p>where clause: &lt;column&gt; &lt;operator&gt; &lt;literal&gt; [AND &lt;where clause&gt;]</p>
<p>limit clause: LIMIT &lt;integer&gt;</p>
<dl> 
<dt><b>operator:</b></dt> 
<dd>=, =&gt;, =&lt;, &lt;&gt;, like, ilike, &lt;, &gt;</dd> 
<dt><b>literal:</b></dt> 
<dd>integers, floating point numbers, or string literal in single quotes</dd>
</dl> <h2>NOTES</h2>
<p>When passing a <i>file</i> (<b>-i</b>) or piping output to <b>mdb-sql</b> the final 'go' is optional. This allow constructs like</p>
<p>echo &quot;Select * from Table1&quot; | <b>mdb-sql</b> mydb.mdb</p>
<p>to work correctly.</p>
<p>The <b>-i</b> command can be passed the string 'stdin' to test entering text as if using a pipe.</p>
<p>The 'like' operator performs a case-sensitive pattern match, with ANSI-style wildcards. An underscore in the pattern will match any single character, and a percent sign will match any run of characters.</p>
<p>The 'ilike' operator is similar, but performs a case-insensitive pattern match.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LC_COLLATE</b></dt> 
<dd>Defines the locale for string-comparison operations. See <b><a href="/docs/linux/man/1-locale/">locale</a></b>(1).</dd> 
<dt><b>MDB_JET3_CHARSET</b></dt> 
<dd>Defines the charset of the input JET3 (access 97) <i>file</i>. Default is CP1252. See <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1).</dd> 
<dt><b>MDBICONV</b></dt> 
<dd>Defines the output charset. Default is UTF-8. mdbtools must have been compiled with iconv.</dd> 
<dt><b>MDBOPTS</b></dt> 
<dd>Colon-separated list of options:</dd>
</dl> <ul> <li>debug_like</li> <li>debug_write</li> <li>debug_usage</li> <li>debug_ole</li> <li>debug_row</li> <li>debug_props</li> <li>debug_all is a shortcut for all debug_* options</li> <li>no_memo (deprecated; has no effect)</li> <li>use_index (experimental; requires libmswstr)</li>
</ul> <h2>HISTORY</h2>
<p><b>mdb-sql</b> first appeared in MDB Tools 0.3.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mdb-array/">mdb-array</a></b>(1) <b>mdb-count</b>(1) <b><a href="/docs/linux/man/1-mdb-export/">mdb-export</a></b>(1) <b><a href="/docs/linux/man/1-mdb-header/">mdb-header</a></b>(1) <b><a href="/docs/linux/man/1-mdb-hexdump/">mdb-hexdump</a></b>(1) <b>mdb-import</b>(1) <b>mdb-json</b>(1) <b><a href="/docs/linux/man/1-mdb-parsecsv/">mdb-parsecsv</a></b>(1) <b><a href="/docs/linux/man/1-mdb-prop/">mdb-prop</a></b>(1) <b>mdb-queries</b>(1) <b><a href="/docs/linux/man/1-mdb-schema/">mdb-schema</a></b>(1) <b><a href="/docs/linux/man/1-mdb-tables/">mdb-tables</a></b>(1) <b><a href="/docs/linux/man/1-mdb-ver/">mdb-ver</a></b>(1) <b><a href="/docs/linux/man/1-isql/">isql</a></b>(1)</p> <h2>AUTHORS</h2>
<p>The <b>mdb-sql</b> utility was written by Brian Bruns.</p> <h2>BUGS</h2>
<p>The supported SQL syntax is a very limited subset and deficient in several ways.</p>
