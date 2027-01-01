---
title: "tinysparql-sql(1)"
name: "tinysparql-sql"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tinysparql-sql/"
description: "tinysparql-sql – Use SQL to query the TinySPARQL databases."
---

<p>tinysparql-sql – Use SQL to query the TinySPARQL databases.</p> <h2>SYNOPSIS</h2>
<pre><code>tinysparql sql -q &lt;sql&gt; | -f &lt;file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This command allows probing of the current database. When using commands like <b>tinysparql sparql</b>, the SPARQL used is translated into SQL before being run on the database. This allows direct use of the database using SQL avoiding the SPARQL engine entirely.</p>
<p>The caller can run a query two ways, either by providing a <i>file</i> with the query or by providing a string with the <i>sql</i> query.</p>
<p>The <i>file</i> argument can be either a local path or a URI. It also does not have to be an absolute path.</p> <h2>OPTIONS</h2>
<p><b>-f, --file=&lt;</b><b></b><i>file</i><b>&gt;</b></p>
<p>Use a <i>file</i> with SPARQL content to query. Don’t forget to end all queries with a semicolon (;) and also to use quotes around table names. The quotes are important because most tables are named after ontology classes like &quot;nfo:Document&quot; and queries will fail without the quotes.</p>
<p><b>-q, --query=&lt;</b><b></b><i>sql</i><b>&gt;</b></p>
<p>Use a <i>sql</i> string to query the database with.</p> <h2>EXAMPLES</h2>
<p>Show first 10 &quot;nfo:Document&quot; entries where the TOC is not NULL</p>  <pre>$ tinysparql sql -q 'SELECT * FROM &quot;nfo:Document&quot; WHERE &quot;nfo:tableOfContents&quot; NOT NULL LIMIT 10;'</pre> <h2>SEE ALSO</h2>
<p><b>tinysparql-sparql</b>(1), <b>tinysparql-info</b>(1).</p>
<p><b>http://en.wikipedia.org/wiki/SQL</b></p>
