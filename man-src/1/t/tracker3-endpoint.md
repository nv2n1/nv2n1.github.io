---

title: "tracker3-endpoint(1)"
name: "tracker3-endpoint"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tracker3-endpoint/"
description: "tracker3-endpoint – Create a SPARQL endpoint"
---

<p> tracker3-endpoint &#8211; Create a SPARQL endpoint </p>
<h2>SYNOPSIS</h2>
<pre><code>
tracker3 endpoint[--dbus - service | -b]&lt;service_name&gt;[--database - path | -d]&lt;database_path&gt;[[--ontology | -o]&lt;ontology_name&gt; |
                                                                                              [--ontology - path | -p]&lt;ontology_path&gt;]
                                                                                             [--http - port]&lt;port&gt;[--loopback]
                                                                                                                  [[--system | --session]]
</code></pre>
<h2>DESCRIPTION</h2>
<p> This command allows creating SPARQL endpoints. The endpoint will be able to handle SPARQL select and update queries, and notify about changes in it. </p>
<p> The endpoint is exported via DBus, accessible through the given <i>service_name</i>, either using it in a <code>SERVICE</code> clause, or by creating a dedicated bus-based SPARQL connection. </p>
<p> When creating a database, the <i>ontology_name</i> (or alternatively, a <i>ontology_path</i>) must be provided in order to generate the database. If <i>ontology_name</i> is used, the ontology must exist in <i>$datadir/tracker/ontologies</i> </p>
<p> The database itself will be stored according to <i>database_path</i>.</p>
<h2>OPTIONS</h2>
<p> <code>-b, --dbus-service=&lt;</code><i>service_name</i><code>&gt;</code></p>
<dl>
<dd> Service name to use on the endpoint.</dd></dl>
<p> <code>-d, --database-path=&lt;</code><i>database_path</i><code>&gt;</code></p>
<dl>
<dd> The path where the database will be stored.</dd></dl>
<p> <code>-o, --ontology</code></p>
<dl>
<dd> The name of an ontology in <i>$datadir/tracker/ontologies</i> to use on the constructed database.</dd></dl>
<p> <code>-p, --ontology-path</code></p>
<dl>
<dd> Full path to an ontology to use on the constructed database.</dd></dl>
<p> <code>--session</code></p>
<dl>
<dd> Use the session bus. This is the default.</dd></dl>
<p> <code>--system</code></p>
<dl>
<dd> Use the system bus.</dd></dl>
<p> <code>-l, --list</code></p>
<dl>
<dd> List all SPARQL endpoints available in DBus</dd></dl>
<p> <code>--http-port</code></p>
<dl>
<dd> Creates a HTTP endpoint that listens in the specified port</dd></dl>
<p> <code>--loopback</code></p>
<dl>
<dd> Allows only HTTP connections in the loopback device. Only effective with HTTP endpoints.</dd></dl>
<h2>EXAMPLES</h2>
<p> Export a Nepomuk endpoint with the <i>org.example.Example1</i> bus name. </p>
<dl>
<dd>
<pre>
$ tracker3 endpoint -b org.example.Example1 -o nepomuk -d /tmp/example1
</pre>
</dd></dl>
<p> Access this endpoint with the <code><a href="/docs/linux/man/1-tracker3-sparql/">tracker3-sparql</a>(1)</code> subcommand. </p>
<dl>
<dd>
<pre>
$ tracker3 sparql --dbus-service org.example.Example1 -q &quot;
  SELECT ?s ?o
  WHERE {
    ?u a ?o
  }&quot;
</pre>
</dd></dl>
<p> Export a Nepomuk endpoint via HTTP. </p>
<dl>
<dd>
<pre>
$ tracker3 endpoint --http-port 8080 -o nepomuk --loopback
</pre>
</dd></dl>
<p> Access this endpoint via HTTP. </p>
<dl>
<dd>
<pre>
$ tracker3 sparql --remote-service <a rel="nofollow" href="http://127.0.0.1:8080/sparql">http://127.0.0.1:8080/sparql</a> -q &quot;
  SELECT ?u {
    ?u a rdfs:Resource
  }&quot;
</pre>
</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-tracker3-sparql/">tracker3-sparql</a></code>(1), </p>
<p> <a rel="nofollow" href="https://www.w3.org/TR/sparql11-query/">https://www.w3.org/TR/sparql11-query/</a> </p>
