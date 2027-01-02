---
title: "RDF::Trine::Serializer::Notation3(3)"
name: "rdf-trine-serializer-notation3"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-serializer-notation3/"
description: "RDF::Trine::Serializer::Notation3 – Notation 3 Serializer"
---

<p>RDF::Trine::Serializer::Notation3 – Notation 3 Serializer</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Serializer::Notation3;
 my $serializer = RDF::Trine::Serializer::Notation3-&gt;new();</code></pre><h2>DESCRIPTION</h2>
<p>The RDF::Trine::Serializer::Notation3 class provides an API for serializing RDF graphs to the Notation 3 syntax.</p>
<p>The output of this class is not optimised for human-readability; it's a data dump. The only minor concession it makes to human readers is that it will nicely indent formulae. I do have plans to port cwm's Notation 3 output to Perl, but this is likely to be distributed separately due to licensing concerns.</p>
<p><i>Caveat scriptor:</i> while RDF::Trine::Node::Formula understands quantification (@forAll, @forSome), RDF::Trine::Model does not. This means that @forAll and @forSome defined in the top-level graph are not-round-tripped between the Notation 3 parser and serialiser (the parser will give you warnings about this). @forAll and @forSome within formulae will work fine.</p> <h3>Constructor</h3>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Returns a new Notation 3 serializer object.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;serialize_model_to_file ( $fh, $model )&quot;</dt> 
<dd>Serializes the $model to Notation 3, printing the results to the supplied filehandle &quot;&lt;$fh&quot;&gt;.</dd> 
<dt>&quot;serialize_model_to_string ( $model )&quot;</dt> 
<dd>Serializes the $model to Notation 3, returning the result as a string.</dd> 
<dt>&quot;serialize_iterator_to_file ( $file, $iter )&quot;</dt> 
<dd>Serializes the iterator to Notation 3, printing the results to the supplied filehandle &quot;&lt;$fh&quot;&gt;.</dd> 
<dt>&quot;serialize_iterator_to_string ( $iter )&quot;</dt> 
<dd>Serializes the iterator to Notation 3, returning the result as a string.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=RDF-TriN3&gt;.</p> <h2>SEE ALSO</h2>
<p>RDF::Trine::Serializer::NTriples, RDF::Trine::Serializer::Turtle.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &quot;&lt;tobyink@cpan.org&gt;&quot;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (c) 2010-2012 Toby Inkster.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
