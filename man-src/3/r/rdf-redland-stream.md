---
title: "RDF::Redland::Stream(3)"
name: "rdf-redland-stream"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-redland-stream/"
description: "RDF::Redland::Stream – Redland RDF Stream of RDF::Redland::Statement objects Class"
---

<p>RDF::Redland::Stream – Redland RDF Stream of RDF::Redland::Statement objects Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Redland;
  ...
  my $stream=$model-&gt;serialise;
  while($stream &amp;&amp; !$stream-&gt;end) {
    my $statement=$stream-&gt;current;
    ...
    $stream-&gt;next;
  }</code></pre><h2>DESCRIPTION</h2>
<p>Represents a sequence of RDF::Redland::Statement objects passed between various Redland objects.</p> <h2>CONSTRUCTORS</h2>
<p>No public constructors - are created and returned from various methods of classes including RDF::Redland::Model and RDF::Redland::Parser</p> <h2>METHODS</h2>
<dl> 
<dt>end</dt> 
<dd>Returns non 0 if the stream is finished.</dd> 
<dt>current</dt> 
<dd>Returns the current RDF::Redland::Statement object in the stream or undef if the stream is finished.</dd> 
<dt>next</dt> 
<dd>Moves to the next RDF::Redland::Statement object in the stream. Returns non-zero if the stream is finished.</dd> 
<dt>context</dt> 
<dd>Returns the context RDF::Redland::Node object in the stream or undef if the stream is finished.</dd>
</dl> <h2>SEE ALSO</h2>
<p>RDF::Redland::Model and RDF::Redland::Parser</p> <h2>AUTHOR</h2>
<p>Dave Beckett - http://www.dajobe.org/</p>
