---
title: "sdml-deps(1)"
name: "sdml-deps"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdml-deps/"
description: "sdml deps – Show a module's imported dependencies."
---

<p>sdml deps – Show a module's imported dependencies.</p> <h2>SYNOPSIS</h2>
<pre><code>sdml deps [OPTIONS] [MODULE]</code></pre><h2>DESCRIPTION</h2>
<p>Show a module's imported dependencies.</p>
<p>This command generates a representation of the transitive closure of dependencies for a given module.</p>
<p>- Tree (default) :: Show dependencies as a text tree with the original as the root.</p>
<p>```text ??? sdml deps sdml sdml ????????? owl ??? ????????? rdf ??? ??? ????????? rdfs ??? ??? ????????? rdf ??? ????????? rdfs ??? ????????? xsd ??? ????????? rdf ??? ????????? rdfs ????????? rdf ????????? rdfs ????????? skos ??? ????????? rdf ??? ????????? rdfs ????????? xsd ```</p>
<p>- Graph :: Create an SVG representation of the dependency graph using GraphViz.</p>
<p>```text ??? sdml deps <b>--output-format</b> graph <b>-o</b> sdml-deps.svg sdml ??? open <b>-a</b> Safari sdml-deps.svg ```</p>
<p>- RDF :: Create a set of RDF statements,as N-Triples, that represent the individual OWL import relationships.</p>
<p>```text ??? sdml deps <b>--depth</b> 1 <b>--output-format</b> rdf sdml &lt;http://sdml.io/sdml-owl.ttl#&gt; &lt;http://www.w3.org/2002/07/owl#imports&gt; &lt;http://www.w3.org/2002/07/owl#&gt; . &lt;http://sdml.io/sdml-owl.ttl#&gt; &lt;http://www.w3.org/2002/07/owl#imports&gt; &lt;http://www.w3.org/1999/02/22-rdf-syntax-ns#&gt; . &lt;http://sdml.io/sdml-owl.ttl#&gt; &lt;http://www.w3.org/2002/07/owl#imports&gt; &lt;http://www.w3.org/2000/01/rdf-schema#&gt; . &lt;http://sdml.io/sdml-owl.ttl#&gt; &lt;http://www.w3.org/2002/07/owl#imports&gt; &lt;http://www.w3.org/2004/02/skos/core#&gt; . &lt;http://sdml.io/sdml-owl.ttl#&gt; &lt;http://www.w3.org/2002/07/owl#imports&gt; &lt;http://www.w3.org/2001/XMLSchema#&gt; . ```</p>
<p>In some cases the entire set of dependencies is not necessary and the `--depth` argument can be added to only show a number of levels of import from the root. The depth argument instructs to command to stop after that many dependencies away from the original module. Setting depth to 1 will only show the direct dependencies of the original.</p>
<p>```text ??? sdml deps <b>--depth</b> 1 sdml sdml ????????? owl ????????? rdf ????????? rdfs ????????? skos ????????? xsd ```</p> <h3>Arguments:</h3>
<dl> 
 
<dd>[MODULE]</dd> 
 
<dd>SDML module, loaded using the standard resolver</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--output-format</b> &lt;OUTPUT_FORMAT&gt;</p>
<dl> 
 
<dd>Possible values: - graph: GraphViz DOT format - rdf: As RDF/OWL import triples - tree: A hierarchical tree format[default: tree]</dd>
</dl>
<p><b>-d</b>, <b>--depth</b> &lt;DEPTH&gt;</p>
<dl> 
 
<dd>Depth to traverse imports, 0 implies all</dd> 
 
<dd>[default: 0]</dd>
</dl>
<p><b>-o</b>, <b>--output</b> &lt;OUTPUT&gt;</p>
<dl> 
 
<dd>File name to write to, or '-' to write to stdout</dd> 
 
<dd>[default: <b>-]</b></dd>
</dl>
<p><b>-i</b>, <b>--input</b> &lt;INPUT&gt;</p>
<dl> 
 
<dd>Input SDML file name to read from, or '-' to read from stdin</dd> 
 
<dd>[default: <b>-]</b></dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Print help (see a summary with '-h')</dd>
</dl>
<p><b>-V</b>, <b>--version</b></p>
<dl> 
 
<dd>Print version</dd>
</dl>
