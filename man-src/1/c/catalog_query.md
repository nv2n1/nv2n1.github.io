---
title: "catalog_query(1)"
name: "catalog_query"
section: "1"
letter: "c"
url: "/docs/linux/man/1-catalog_query/"
description: "catalog_query – query records from the catalog server"
---

<p><b>catalog_query</b> - query records from the catalog server</p>
 <h2>SYNOPSIS</h2>
<pre><code>catalog_query [--where [expr]] [--catalog [host]] [-d [flag]] [-o [file]] [-O [size]] [-t [timeout]] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>catalog_query</b> is a tool that queries the catalog server for running services. The output can be filtered by an arbitrary expression, and displayed in raw JSON form, or in tabular form. This tool is handy for querying custom record types not handled by other tools.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><b> --where=<i>&lt;expr&gt;</i></b></dt> 
<dd>Only records matching this expression will be displayed.</dd> 
<dt><b> --output=<i>&lt;expr&gt;</i></b></dt> 
<dd>Display this expression for each record.</dd> 
<dt><b> --catalog=<i>&lt;host&gt;</i></b></dt> 
<dd>Query this catalog host.</dd> 
<dt><b> --debug=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable debugging for this subsystem.</dd> 
<dt><b> --debug-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Send debug output to this file.</dd> 
<dt><b> --debug-rotate-max=<i>&lt;bytes&gt;</i></b></dt> 
<dd>Rotate debug file once it reaches this size.</dd> 
<dt><b> --timeout=<i>&lt;seconds&gt;</i></b></dt> 
<dd>Abandon the query after this many seconds.</dd> 
<dt><b> --help</b></dt> 
<dd>Show command options.   </dd>
</dl> <h2>EXAMPLES</h2>
<p>To show all records in the catalog server:</p>

<dl> 
 
<dd> <pre>% catalog_query</pre> </dd>
</dl>
<p>To show all records of other catalog servers:</p>

<dl> 
 
<dd> <pre>% catalog_query --where ´type==&quot;catalog&quot;´</pre> </dd>
</dl>
<p>To show all records of Chirp servers with more than 4 cpus:</p>

<dl> 
 
<dd> <pre>% catalog_query --where ´type==&quot;chirp&quot; &amp;&amp; cpus &gt; 4´</pre> </dd>
</dl>
<p>To show all records of WQ applications with name, port, and owner in tabular form:</p>

<dl> 
 
<dd> <pre>% catalog_query --where ´type==&quot;wq_master</pre> </dd>
</dl>
<p>To show all records of WQ applications with name, port, and owner as JSON records:</p>

<dl> 
 
<dd> <pre>% catalog_query --where ´type==&quot;wq_master</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>
<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>catalog_server(1)</b> <b>catalog_update(1)</b> <b>catalog_query(1)</b> <b>chirp_status(1)</b> <b>work_queue_status(1)</b> <b>deltadb_query(1)</b>    </li>
</ul>
