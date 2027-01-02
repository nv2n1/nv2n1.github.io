---
title: "RDF::TrineX::Serializer::MockTurtleSoup(3)"
name: "rdf-trinex-serializer-mockturtlesoup"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trinex-serializer-mockturtlesoup/"
description: "RDF::TrineX::Serializer::MockTurtleSoup – he's a bit slow, but he's sure good lookin'"
---

<p>RDF::TrineX::Serializer::MockTurtleSoup – he's a bit slow, but he's sure good lookin'</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::TrineX::Serializer::MockTurtleSoup;
 
 my $ser = "RDF::TrineX::Serializer::MockTurtleSoup"-&gt;new(%opts);
 $ser-&gt;serialize_model_to_file($fh, $model);</code></pre><h2>DESCRIPTION</h2>
<p>Like RDF::Trine::Serializer::Turtle but real pretty.</p>
<p>And slower.</p>
<p>And probably breaks with some complex graphs.</p> <h3>What's so pretty?</h3>
<ul> <li>Output interesting data first. Output URIs before bnodes. Output rdf:type and rdfs:label before other predicates. Allow the user to define criteria for what nodes are &quot;interesting&quot;.</li> <li>Use QNames for predicates, classes and datatypes, use full URIs elsewhere. But also allow the user to supply a list of additional URIs that will be abbreviated to QNames:  <pre> &quot;RDF::TrineX::Serializer::MockTurtleSoup&quot;-&gt;new(
    abbreviate =&gt; [
       qr{^http://ontologi\.es/},
       qr{^http://purl\.org/},
       &quot;http://www.google.com/&quot;,
    ],
 );
    </pre> </li> <li>Generate those QNames using RDF::Prefixes because it generates awesome prefixes. (Better than &quot;ns1&quot;, &quot;ns2&quot;, etc.)</li> <li>When data is equally interesting, sort alphabetically by subject, predicate and object. When sorting by predicate, sort by the predicate's QName, not its full URI.</li> <li>Compact Turtle list syntax (mostly stolen from Greg's RDF::Trine::Serializer::Turtle)</li> <li>Inline simple bnodes.</li> <li>Indent nicely.</li>
</ul> <h3>Options</h3>
<p>The constructor supports the following options:</p>
<dl> 
<dt>&quot;abbreviate&quot;</dt> 
<dd>This option will be used as the right-hand side of a smart match to test URIs to see if they should be abbreviated to QNames. <p>URIs used as predicates or as the object of rdf:type triples are always abbreviated anyway. URIs which cannot be abbreviated to a legal QName will just be output as URIs.</p> </dd> 
<dt>&quot;apostrophe&quot;</dt> 
<dd>Boolean; if true, then the serializer will sometimes quote literals with an apostrophe instead of double-quote marks. This is allowed by recent versions of the Turtle spec, but was disallowed by earlier specifications, and not widely supported yet. Defaults to false.</dd> 
<dt>&quot;colspace&quot;</dt> 
<dd>This allows your predicate-object pairs to line up as nice columns. The smaller the number, the closer they get. Default is 20.</dd> 
<dt>&quot;encoding&quot;</dt> 
<dd>Either &quot;ascii&quot; or &quot;utf8&quot;. Default is &quot;utf8&quot;.</dd> 
<dt>&quot;indent&quot;</dt> 
<dd>A whitespace string to indent by. The default is one tab character. (God's chosen indentation.)</dd> 
<dt>&quot;labelling&quot;</dt> 
<dd>This option will be used as the right-hand side of a smart match to determine which URIs are considered to be equivalent to &quot;rdfs:label&quot;. The default is just &quot;http://www.w3.org/2000/01/rdf-schema#label&quot;.</dd> 
<dt>&quot;namespaces&quot;</dt> 
<dd>A hashref of prefix =&gt; URI pairs to define preferred QName prefixes. There is no guarantee that these will be honoured, but they usually will. RDF::Prefixes does a damn good job without any help, so this is generally pretty unnecessary.</dd> 
<dt>&quot;priorities&quot;</dt> 
<dd>If defined, must be a coderef. The coderef will be called with arguments: the serializer object itself, a node and the RDF::Trine::Model being serialized. <p>The coderef can use data within the model to determine how &quot;interesting&quot; the node is. High numbers are very interesting. Negitive numbers are very boring.</p> <p>Interesting nodes are more likely to appear earlier on in the output.</p> <p>Default is undef.</p> </dd> 
<dt>&quot;repeats&quot;</dt> 
<dd>Boolean. If false (the default), will output data like:  <pre> &lt;http://example.com/&gt;
    dc:title &quot;Cat&quot;@en, &quot;Chat&quot;@fr.
    </pre> <p>If true, will output data like:</p>  <pre> &lt;http://example.com/&gt;
    dc:title &quot;Cat&quot;@en;
    dc:title &quot;Chat&quot;@fr.
    </pre> </dd>
</dl> <h3>Methods</h3>
<p>This module provides the same API as RDF::Trine::Serializer.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=RDF-TrineX-Serializer-MockTurtleSoup&gt;.</p> <h2>SEE ALSO</h2>
<p>RDF::Trine::Serializer::Turtle.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
