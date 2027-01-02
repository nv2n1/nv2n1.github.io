---
title: "GO::Handlers::owl(3)"
name: "go-handlers-owl"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-handlers-owl/"
description: "GO::Handlers::owl – Consumes an OBO-XML event stream and generates OWL XML"
---

<pre>  GO::Handlers::owl     - writes OWL
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use GO::Parser;
  my $p = GO::Parser-&gt;new({handler=&gt;'owl'});
  $p-&gt;parse("function.ontology");</code></pre><h2>DESCRIPTION</h2>
<p>Consumes an OBO-XML event stream and generates OWL XML</p>
<p>See the file</p>

<pre>  go-dev/doc/mapping-obo-to-owl.txt
</pre>
<p>For more details</p> <h2>COMMAND LINE</h2>
<p>go2fmt.pl -w owl function.obo</p>
