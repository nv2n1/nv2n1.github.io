---

title: "mdb-schema(1)"
name: "mdb-schema"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdb-schema/"
description: "mdb-schema – Generate schema creation DDL"
---

<p><b>mdb-schema </b>- Generate schema creation DDL <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>mdb-schema [options] [-T tablename] [-N prefix] database [backend]
mdb-schema -h|--help
mdb-schema --version</code></pre><h2>DESCRIPTION</h2>
<p><b>mdb-schema</b> is a utility program distributed with MDB Tools.</p>
<p>It produces DDL (data definition language) output for the given <i>database</i>. This can be passed to another <i>database</i> to create a replica of the original access table format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-T</b>, <b>--table</b> <i>tablename</i></b></dt> 
<dd>Single table option. Create schema for this table only. Default is to export all tables.</dd> 
<dt><b><b>-N</b>, <b>--namespace</b> <i>prefix</i></b></dt> 
<dd>Prefix identifiers with namespace.</dd> 
<dt><b><b>--drop-table</b></b></dt> 
<dd>Issue DROP TABLE statement.</dd> 
<dt><b><b>--no-drop-table</b></b></dt> 
<dd>Don't issue DROP TABLE statement. This is the default.</dd> 
<dt><b><b>--not-null</b></b></dt> 
<dd>Issue NOT NULL constraints. This is the default.</dd> 
<dt><b><b>--no-not-null</b></b></dt> 
<dd>Don't issue NOT NULL constraints.</dd> 
<dt><b><b>--default-values</b></b></dt> 
<dd>Issue DEFAULT values.</dd> 
<dt><b><b>--no-default-values</b></b></dt> 
<dd>Don't issue DEFAULT values. This is the default.</dd> 
<dt><b><b>--not-empty</b></b></dt> 
<dd>Issue CHECK &lt;&gt; '' constraints.</dd> 
<dt><b><b>--no-not-empty</b></b></dt> 
<dd>Don't issue CHECK &lt;&gt; '' constraints. This is the default.</dd> 
<dt><b><b>--comments</b></b></dt> 
<dd>Issue COMMENT ON statements with column/table descriptions. This is the default, but it's not supported by all backends.</dd> 
<dt><b><b>--no-comments</b></b></dt> 
<dd>Don't issue COMMENT ON statements.</dd> 
<dt><b><b>--indexes</b></b></dt> 
<dd>Export INDEXes. This is the default.</dd> 
<dt><b><b>--no-indexes</b></b></dt> 
<dd>Don't export INDEXes.</dd> 
<dt><b><b>--relations</b></b></dt> 
<dd>Export foreign keys constraints. This is the default.</dd> 
<dt><b><b>--no-relations</b></b></dt> 
<dd>Don't export foreign keys constraints.</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Print the mdbtools version and exit.</dd> 
<dt><b><i>backend</i></b></dt> 
<dd>Specifies target DDL dialect. Supported values are access, sybase, oracle, postgres, mysql and sqlite. If not specified the generated DDL will be in access format.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>MDB_JET3_CHARSET</b></dt> 
<dd>Defines the charset of the input JET3 (access 97) file. Default is CP1252. See <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1).</dd> 
<dt><b>MDBICONV</b></dt> 
<dd>Defines the output charset to use for the SQL file. Default is UTF-8. mdbtools must have been compiled with iconv.</dd> 
<dt><b>MDBOPTS</b></dt> 
<dd>Colon-separated list of <i>options</i>:</dd>
</dl> <ul> <li>debug_like</li> <li>debug_write</li> <li>debug_usage</li> <li>debug_ole</li> <li>debug_row</li> <li>debug_props</li> <li>debug_all is a shortcut for all debug_* <i>options</i></li> <li>no_memo (deprecated; has no effect)</li> <li>use_index (experimental; requires libmswstr)</li>
</ul>  <h2>HISTORY</h2>
<p><b>mdb-schema</b> first appeared in MDB Tools 0.1.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mdb-array/">mdb-array</a></b>(1) <b>mdb-count</b>(1) <b><a href="/docs/linux/man/1-mdb-export/">mdb-export</a></b>(1) <b><a href="/docs/linux/man/1-mdb-header/">mdb-header</a></b>(1) <b><a href="/docs/linux/man/1-mdb-hexdump/">mdb-hexdump</a></b>(1) <b>mdb-import</b>(1) <b>mdb-json</b>(1) <b><a href="/docs/linux/man/1-mdb-parsecsv/">mdb-parsecsv</a></b>(1) <b><a href="/docs/linux/man/1-mdb-prop/">mdb-prop</a></b>(1) <b>mdb-queries</b>(1) <b><a href="/docs/linux/man/1-mdb-sql/">mdb-sql</a></b>(1) <b><a href="/docs/linux/man/1-mdb-tables/">mdb-tables</a></b>(1) <b><a href="/docs/linux/man/1-mdb-ver/">mdb-ver</a></b>(1)</p> <h2>AUTHORS</h2>
<p>The <b>mdb-schema</b> utility was written by Brian Bruns and others.</p> <h2>BUGS</h2>
<p>Relationships and other features may not be supported by all databases. Access datatypes are mapped to their closest counterparts in the target <i>backend</i>. This may not always yield an exact fit.</p>
