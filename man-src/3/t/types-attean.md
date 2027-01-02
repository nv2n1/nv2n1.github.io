---
title: "Types::Attean(3)"
name: "types-attean"
section: "3"
letter: "t"
url: "/docs/linux/man/3-types-attean/"
description: "Types::Attean – Type constraints for dealing with Attean classes"
---

<p>Types::Attean – Type constraints for dealing with Attean classes</p> <h2>SYNOPSIS</h2>
<p>TODO</p><pre><code>  package IRI::Counter {
    use Moo;  # or Moose
    use Types::Attean qw( AtteanIRI );
    has iri =&gt; (
      is =&gt; "ro",
      isa =&gt; AtteanIRI,
      required =&gt; 1,
    );
    sub count_uses_in_document { ... }
  }</code></pre><h2>DESCRIPTION</h2>
<p>Types::Attean is a type constraint library suitable for use with Moo/Moose attributes, Kavorka sub signatures, and so forth. It builds on Types::URI.</p> <h2>TYPES</h2>
<dl> 
<dt>&quot;AtteanIRI&quot;</dt> 
<dd>A class type for Attean::IRI. <p>Can coerce from URI, IRI, URI::Namespace, RDF::Trine::Node::Resource, RDF::Trine::Namespace, XML::Namespace and strings.</p> <p>Additionally, a &quot;ScalarRef&quot; can be coerced into a &quot;data&quot; URI.</p> </dd> 
<dt>&quot;AtteanBlank&quot;</dt> 
<dd>A role type for Attean::API::Blank.</dd> 
<dt>&quot;AtteanLiteral&quot;</dt> 
<dd>A role type for Attean::API::Literal.</dd> 
<dt>&quot;AtteanSubject&quot;</dt> 
<dd>A role type for a term that can be used as a subject in a triple or quad (i.e., Attean::API::BlankOrIRI).</dd> 
<dt>&quot;AtteanPredicate&quot;</dt> 
<dd>A role type for a term that can be used as a predicate in a triple or quad (i.e., Attean::API::IRI).</dd> 
<dt>&quot;AtteanObject&quot;</dt> 
<dd>A role type for a term that can be used as an object in a triple or quad (i.e., Attean::API::Term).</dd> 
<dt>&quot;AtteanGraph&quot;</dt> 
<dd>A role type for a term that can be used as a graph in a quad (i.e., Attean::API::BlankOrIRI).</dd> 
<dt>&quot;AtteanTriple&quot;</dt> 
<dd>A role type for Attean::API::Triple.</dd> 
<dt>&quot;AtteanQuad&quot;</dt> 
<dd>A role type for Attean::API::Quad.</dd>
</dl> <h2>OTHER COERCIONS</h2>
<p>This library can also coerce from &quot;Attean::IRI&quot; to the &quot;Namespace&quot; type defined in URI::Namespace.</p>
