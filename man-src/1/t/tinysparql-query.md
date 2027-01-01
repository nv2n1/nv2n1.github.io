---
title: "tinysparql-query(1)"
name: "tinysparql-query"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tinysparql-query/"
description: "tinysparql-query – Query to SPARQL endpoints."
---

<p>tinysparql-query – Query to SPARQL endpoints.</p> <h2>SYNOPSIS</h2>
<pre><code>tinysparql query [(-d |--database) &lt;file&gt; | (-b | --dbus-service) &lt;busname&gt; | (-r | --remote-service) &lt;url&gt;]
    (-f | --file) &lt;file&gt;] [(-u | --update)] [-a &lt;parameter&gt;:&lt;value&gt;]... [SPARQL]</code></pre><h2>DESCRIPTION</h2>
<p>This command allows running queries or updates on a SPARQL endpoint.</p>
<p>When the caller runs a query, the query is in the SPARQL language. This can be done two ways. Either by providing a <i>file</i> with the query or by providing a string with the <i>sparql</i> query.</p>
<p>The <i>file</i> argument can be either a local path or a URI. It also does not have to be an absolute path.</p> <h2>OPTIONS</h2>
<p><b>-b, --dbus-service=&lt;</b><b></b><i>service_name</i><b>&gt;</b></p>
<p>Connects to a SPARQL endpoint at a D-Bus name.</p>
<p><b>-d, --database-path=&lt;</b><b></b><i>database_path</i><b>&gt;</b></p>
<p>Connects to a database by location in the filesystem.</p>
<p><b>-r, --remote-service=&lt;</b><b></b><i>url</i><b>&gt;</b></p>
<p>Connects to a HTTP SPARQL endpoint.</p>
<p><b>-f, --file=&lt;</b><b></b><i>file</i><b>&gt;</b></p>
<p>Use a <i>file</i> with SPARQL content to query or update.</p>
<p><b>-u, --update</b></p>
<p>This has to be used with <b>--query</b>. This tells &quot;tinysparql query&quot; to use the SPARQL update extensions so it knows it isn’t a regular data lookup request. So if your query is intended to change data in the database, this option is needed.</p>
<p><b>-a, --arg=&lt;</b><b></b><i>parameter</i><b>&gt;:&lt;</b><b></b><i>value</i><b>&gt;</b></p>
<p>Provides an argument for a parameter declared in the SPARQL query string. This may be used with <b>--file</b>, <b>--query</b> or <b>--update</b>. Multiple arguments may be provided for multiple parameters. Argument values are provided as a colon separated string containing 3 values: name, type and value. The name is the same as used in the query string, the value is the desired value, and the type is a single-character string defining the type:</p>
<p>•<b>i</b>: The value will describe an integer</p>

<p>•<b>d</b>: The value will describe a floating point number</p>

<p>•<b>b</b>: The value will describe a boolean</p>

<p>•<b>s</b>: The value will describe a plain string</p> <h2>EXAMPLES</h2>
<p>Querying a D-Bus endpoint</p>  <pre>$ tinysparql query --dbus-service org.example.Endpoint &quot;SELECT ('Hello World' AS ?str) {}&quot;</pre> <p>Updating a database directly from a query in a file</p>  <pre>$ tinysparql query --database /tmp/db/ --update --file ./update.rq</pre> <p>Using <b>--arg</b> to provide a arguments to query parameters</p>  <pre>$ tinysparql query -b org.example.Endpoint \
    -a name:s:&quot;John&quot; -a age:i:42 -a available:b:true \
    &quot;SELECT (~name AS ?name) (~age AS ?age) (~available AS ?avail) { }&quot;</pre> <h2>SEE ALSO</h2>
<p><b>tinysparql-endpoint</b>(1).</p>
<p>https://gnome.pages.gitlab.gnome.org/tinysparql/tutorial.html.</p>
