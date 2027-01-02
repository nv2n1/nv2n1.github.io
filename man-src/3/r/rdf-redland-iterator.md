---
title: "RDF::Redland::Iterator(3)"
name: "rdf-redland-iterator"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-redland-iterator/"
description: "RDF::Redland::Iterator – Redland RDF Iterator Class"
---

<p>RDF::Redland::Iterator – Redland RDF Iterator Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Redland;
  ...
  my $iterator=$model-&gt;targets_iterator($source_node, $arc_node);
  while($iterator &amp;&amp; !$iterator-&gt;end) {
    my $node=$iterator-&gt;current;
    ...
    $iterator-&gt;next;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to return lists of RDF::Redland::Node objects from a method that returns an RDF::Redland::Iterator - commonly one of the get_sources_iterator, get_targets_iterator or get_arcs_iterator methods of the RDF::Redland::Model class.</p>
<p>This allows efficient retrieval of long lists of RDF::Redland::Node objects but isn't really very Perl-friendly. The get_sources, get_targets or get_arcs methods of RDF::Redland::Model class return Perl lists and the get_source, get_target and get_arc methods return single arbitrary results.</p> <h2>CONSTRUCTORS</h2>
<p>No public constructors - are created and returned from various methods of classes including RDF::Redland::Model</p> <h2>METHODS</h2>
<dl> 
<dt>end</dt> 
<dd>Return non 0 if the iterator has finished</dd> 
<dt>current</dt> 
<dd>Returns the current RDF::Redland::Node object from the iteration or undef if the iteration is finished.</dd> 
<dt>next</dt> 
<dd>Moves the iterator to the next item, returns undef if the iteration is finished.</dd> 
<dt>context</dt> 
<dd>Returns the context RDF::Redland::Node object from the iteration or undef if the iteration is finished.</dd>
</dl> <h2>SEE ALSO</h2>
<p>RDF::Redland::Model and RDF::Redland::Node</p> <h2>AUTHOR</h2>
<p>Dave Beckett - http://www.dajobe.org/</p>
