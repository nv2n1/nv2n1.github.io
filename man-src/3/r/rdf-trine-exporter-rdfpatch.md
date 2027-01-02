---
title: "RDF::Trine::Exporter::RDFPatch(3)"
name: "rdf-trine-exporter-rdfpatch"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-exporter-rdfpatch/"
description: "RDF::Trine::Exporter::RDFPatch – RDF-Patch Export"
---

<p>RDF::Trine::Exporter::RDFPatch – RDF-Patch Export</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Exporter::RDFPatch version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Exporter::RDFPatch;
 my $serializer = RDF::Trine::Exporter::RDFPatch-&gt;new();</code></pre><h2>DESCRIPTION</h2>
<p>The RDF::Trine::Exporter::RDFPatch class provides an API for serializing RDF graphs to the RDF-Patch syntax.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( sink =&gt; $sink )&quot;</dt> 
<dd>Returns a new RDF-Patch exporter object.</dd> 
<dt>&quot;comment ( $c )&quot;</dt> 
<dd>Serializes a comment with the given string.</dd> 
<dt>&quot;emit_operation ( $op, @operands )&quot;</dt> 
<dd>Serializes an operation identified by the character $op, followed by @operands (separated by a single space) and a trailing DOT and newline.</dd> 
<dt>&quot;add ( $st )&quot;</dt> 
<dd>Serializes an add/insert operation for the given statement object.</dd> 
<dt>&quot;delete ( $st )&quot;</dt> 
<dd>Serializes a delete operation for the given statement object.</dd> 
<dt>&quot;statement_as_string ( $st )&quot;</dt> 
<dd>Returns a string with the supplied RDF::Trine::Statement object serialized as an RDF-Patch string.</dd> 
<dt>&quot;terms_as_string_list ( @terms )&quot;</dt> 
<dd>Returns a list with each supplied term serialized as RDF-Patch strings.</dd> 
<dt>&quot;node_as_concise_string&quot;</dt> 
<dd>Returns a string representation using RDF-Patch syntax shortcuts (e.g. PrefixNames).</dd>
</dl> <h2>NOTES</h2>
<p>As described in &quot;as_ntriples&quot; in RDF::Trine::Node::Resource, serialization will decode any punycode &lt;http://www.ietf.org/rfc/rfc3492.txt&gt; that is included in the IRI, and serialize it using unicode codepoint escapes.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>&lt;http://afs.github.io/rdf-patch/&gt;</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
