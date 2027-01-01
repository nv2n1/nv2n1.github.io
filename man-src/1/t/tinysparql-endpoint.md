---
title: "tinysparql-endpoint(1)"
name: "tinysparql-endpoint"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tinysparql-endpoint/"
description: "tinysparql-endpoint – Create a SPARQL endpoint"
---

<p>tinysparql-endpoint – Create a SPARQL endpoint</p> <h2>SYNOPSIS</h2>
<pre><code>tinysparql endpoint [--dbus-service | -b] &lt;service_name&gt;
                  [--database-path | -d] &lt;database_path&gt;
                  [[--ontology | -o] &lt;ontology_name&gt; |
                   [--ontology-path | -p] &lt;ontology_path&gt;]
                  [--http-port] &lt;port&gt;
                  [--loopback]
                  [[--system | --session]]</code></pre><h2>DESCRIPTION</h2>
<p>This command allows creating SPARQL endpoints. The endpoint will be able to handle SPARQL select and update queries, and notify about changes in it.</p>
<p>The endpoint is exported via DBus, accessible through the given <i>service_name</i>, either using it in a <b>SERVICE</b> clause, or by creating a dedicated bus-based SPARQL connection.</p>
<p>When creating a database, the <i>ontology_name</i> (or alternatively, a <i>ontology_path</i>) must be provided in order to generate the database. If <i>ontology_name</i> is used, the ontology must exist in <i>$datadir/tracker/ontologies</i></p>
<p>Users should be careful about the --http-port option, consider using it only combined with the --loopback option.</p>
<p>The database itself will be stored according to <i>database_path</i>.</p> <h2>OPTIONS</h2>
<p><b>-b, --dbus-service=&lt;</b><b></b><i>service_name</i><b>&gt;</b></p>
<p>Service name to use on the endpoint.</p>
<p><b>-d, --database-path=&lt;</b><b></b><i>database_path</i><b>&gt;</b></p>
<p>The path where the database will be stored.</p>
<p><b>-o, --ontology</b></p>
<p>The name of an ontology in <i>$datadir/tracker/ontologies</i> to use on the constructed database.</p>
<p><b>-p, --ontology-path</b></p>
<p>Full path to an ontology to use on the constructed database.</p>
<p><b>--session</b></p>
<p>Use the session bus. This is the default.</p>
<p><b>--system</b></p>
<p>Use the system bus.</p>
<p><b>-l, --list</b></p>
<p>List all SPARQL endpoints available in DBus</p>
<p><b>-L, --list-http</b></p>
<p>List network-local HTTP SPARQL endpoints</p>
<p><b>--http-port</b></p>
<p>Creates a HTTP endpoint that listens in the specified port</p>
<p><b>--loopback</b></p>
<p>Allows only HTTP connections in the loopback device. Only effective with HTTP endpoints.</p> <h2>EXAMPLES</h2>
<p>Export a Nepomuk endpoint with the <i>org.example.Example1</i> bus name.</p>
 <pre>$ tinysparql endpoint -b org.example.Example1 -o nepomuk -d /tmp/example1</pre> <p>Access this endpoint with the <b>tinysparql-sparql(1)</b> subcommand.</p>
 <pre>$ tinysparql sparql --dbus-service org.example.Example1 -q &quot;
  SELECT ?s ?o
  WHERE {
    ?u a ?o
  }&quot;</pre> <p>Export a Nepomuk endpoint via HTTP.</p>
 <pre>$ tinysparql endpoint --http-port 8080 -o nepomuk --loopback</pre> <p>Access this endpoint via HTTP.</p>
 <pre>$ tinysparql sparql --remote-service http://127.0.0.1:8080/sparql -q &quot;
  SELECT ?u {
    ?u a rdfs:Resource
  }&quot;</pre> <h2>SEE ALSO</h2>
<p><b>tinysparql-sparql</b>(1),</p>
<p>https://www.w3.org/TR/sparql11-query/</p>
