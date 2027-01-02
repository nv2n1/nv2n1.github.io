---
title: "stag-selectall_xml(1)"
name: "stag-selectall_xml"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stag-selectall_xml/"
description: "stag-selectall_xml – Query all elements from database with an XML output"
---

<p>stag-selectall_xml – Query all elements from database with an XML output</p> <h2>SYNOPSIS</h2>
<pre><code>  stag-selectall_xml [-d &lt;dbi&gt;] [-f file of sql] [-nesting|n &lt;nesting&gt;] SQL</code></pre><h2>DESCRIPTION</h2>
<p>This script will query a database using either SQL provided by the script user, or using an SQL templates; the query results will be turned into XML using the DBIx::DBStag module. The nesting of the XML can be controlled by the DBStag SQL extension &quot;USE NESTING...&quot;</p> <h3>EXAMPLES</h3>
<pre>  stag-selectall_xml -d &quot;dbi:Pg:dbname=mydb;host=localhost&quot;\
        &quot;SELECT * FROM a NATURAL JOIN b&quot;
</pre> <h3>TEMPLATES</h3>
<p>A parameterized SQL template (canned query) can be used instead of specifying the full SQL</p>
<p>For example:</p>

<pre>  stag-selectall_xml -d genedb /genedb-gene gene_symbol=Adh
</pre>
<p>Or:</p>

<pre>  stag-selectall_xml -d genedb /genedb-gene Adh
</pre>
<p>Or:</p>

<pre>  stag-selectall_xml -d genedb /genedb-gene gene_symbol@=Adh,dpp,bam,indy
</pre>
<p>A template is indicated by the syntactic shorthand of using a slash to precede the template name; in this case the template is called <b>genedb-gene</b>. the -t option can also be used.</p>
<p>All the remaining arguments are passed in as SQL template parameters. They can be passed in as either name=value pairs, or as a simple list of arguments which get passed into the template in order</p>
<p>To use templates, you should have the environment variable <b>DBSTAG_TEMPLATE_DIRS</b> set. See <b>DBIx::DBStag</b> for details.</p> <h3>LISTING AVAILABLE TEMPLATES FOR A DB</h3>
<pre>   stag-selectall_xml -d mydb -h
</pre> <h3>LISTING VARIABLES FOR A TEMPLATE</h3>
<pre>   stag-selectall_xml /genedb-gene -h
</pre> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>DBSTAG_DBIMAP_FILE</dt> 
<dd>A file containing configuration details for local databases</dd> 
<dt>DBSTAG_TEMPLATE_DIRS</dt> 
<dd>list of directories (separated by <b>:</b>s) to be searched when templates are requested</dd>
</dl> <h2>COMMAND LINE ARGUMENTS</h2>
<dl> 
<dt>-h|help</dt> 
<dd>shows this page if no other arguments are given <p>if a template is specified, gives template details</p> <p>if a db is specified, lists templates for that db</p> <p>use in conjunction with -v for full descriptions</p> </dd> 
<dt>-d|dbname DBNAME</dt> 
<dd>this is either a full DBI locator string (eg <b>dbi:Pg:dbname=mydb;host=localhost</b>) or it can also be a shortened &quot;nickname&quot;, which is then looked up in the file pointed at by the environment variable <b>DBSTAG_DBIMAP_FILE</b></dd> 
<dt>-u|user USER</dt> 
<dd>database user identity</dd> 
<dt>-p|password PASS</dt> 
<dd>database password</dd> 
<dt>-f|file SQLFILE</dt> 
<dd>this is a path to a file containing SQL that will be executed, as an alternative to writing the SQL on the command line</dd> 
<dt>-n|nesting NESTING-EXPRESSIONS</dt> 
<dd>a bracketed expression indicating how to the resulting objects/XML should be nested. See DBIx::DBStag for details.</dd> 
<dt>-t|template TEMPLATE-NAME</dt> 
<dd>the name of a template; see above</dd> 
<dt>-wh|where WHERE-CLAUSE</dt> 
<dd>used to override the WHERE clause of the query; useful for combining with templates <p>You can append to an existing where clause by using the prefix <b>+</b></p> </dd> 
<dt>-s|select SELECT-COLS</dt> 
<dd>used to override the SELECT clause of the query; useful for combining with templates</dd> 
<dt>-rows</dt> 
<dd>sometimes it is preferable to return the results as a table rather than xml or a similar nested structure. specifying -rows will fetch a table, one line per row, and columns separated by tabs</dd> 
<dt>-pre SQL</dt> 
<dd>a piece of SQL is that is executed immediately before the main query; e.g.:  <pre>  -pre &quot;SET search_path=myschema,public&quot;
    </pre> </dd> 
<dt>-o|out FILE</dt> 
<dd>a file to output the results to</dd> 
<dt>-w|writer WRITER</dt> 
<dd>writer class; can be any perl class, or one of these</dd>
</dl> <dl> 
<dt>xml [default]</dt> 
 
<dt>sxpr</dt> 
<dd>lisp S-Expressions</dd> 
<dt>itext</dt> 
<dd>indented text</dd>
</dl> 
<dl> 
<dt>-color</dt> 
<dd>shows results in color (sxpr and itext only)</dd> 
<dt>-show</dt> 
<dd>will show the parse of the SQL statement</dd>
</dl>
