---
title: "Types::Namespace(3)"
name: "types-namespace"
section: "3"
letter: "t"
url: "/docs/linux/man/3-types-namespace/"
description: "Types::Namespace – type constraints for dealing with namespaces"
---

<p>Types::Namespace – type constraints for dealing with namespaces</p> <h2>SYNOPSIS</h2>
<pre><code>  package Namespace::Counter {
    use Moo;  # or Moose
    use Types::Namespace qw( Namespace );
    has ns =&gt; (
      is =&gt; "ro",
      isa =&gt; Namespace,
      required =&gt; 1,
    );
    sub count_uses_in_document { ... }
  }</code></pre><h2>DESCRIPTION</h2>
<p>Types::Namespace is a type constraint library suitable for use with Moo/Moose attributes, Kavorka sub signatures, and so forth. It builds on Types::URI.</p> <h2>TYPES</h2>
<dl> 
<dt>&quot;Namespace&quot;</dt> 
<dd>A class type for URI::Namespace. <p>Can coerce from URI, IRI, Path::Tiny, Attean::IRI, RDF::Trine::Namespace, RDF::Trine::Node::Resource and strings.</p> </dd> 
<dt>&quot;NamespaceMap&quot;</dt> 
<dd>A class type for URI::NamespaceMap. <p>Can coerce from a hashref of &quot;prefix =&gt; URI&quot; pairs and from RDF::Trine::NamespaceMap.</p> </dd> 
<dt>&quot;Uri&quot;, &quot;Iri&quot;</dt> 
<dd>These namespaces are re-exported from Types::URI, but with an additional coercion from the &quot;Namespace&quot; type.</dd>
</dl> <h2>FURTHER DETAILS</h2>
<p>See URI::NamespaceMap for further details about authors, license, etc.</p>
