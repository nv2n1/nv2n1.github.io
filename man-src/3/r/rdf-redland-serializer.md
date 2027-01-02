---
title: "RDF::Redland::Serializer(3)"
name: "rdf-redland-serializer"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-redland-serializer/"
description: "RDF::Redland::Serializer – Redland RDF Serializing to Syntax Class"
---

<p>RDF::Redland::Serializer – Redland RDF Serializing to Syntax Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Redland;
  ...
  my $serializer=new RDF::Redland::Serializer("ntriples");
  $serializer-&gt;serialize_model_to_file("foo.rdf", $base_uri, $model);</code></pre><h2>DESCRIPTION</h2>
<p>This class represents serializers that turn RDF graphs into various syntaxes. from an RDF::Redland::Model object.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>new [NAME [MIME_TYPE [URI]]]</dt> 
<dd>Create a new RDF::Redland::Serializer object for a syntax serializer named <i>NAME</i>, with MIME Type <i>MIME_TYPE</i> and/or URI <i>URI</i>. Any field can be undef or omitted; if all are omitted, the default serializer is used, currently 'ntriples'.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>serialize_model_to_file FILENAME BASE_URI MODEL</dt> 
<dd>Serialize the RDF Graph <i>MODEL</i> as syntax with the base RDF::Redland::URI <i>BASE_URI</i> to file <i>FILENAME</i>.</dd> 
<dt>serialize_model_to_string BASE-URI MODEL</dt> 
<dd>Serialize the RDF Graph <i>MODEL</i> to a syntax. If no serializer name is given, the default serializer RDF/XML is used.</dd> 
<dt>set_namespace PREFIX URI</dt> 
<dd>Define a namespace <i>URI</i> with the supplied <i>PREFIX</i> for use in serializing an RDF Graph.</dd> 
<dt>feature URI [VALUE]</dt> 
<dd>Get/set a serializer feature. The feature is named via RDF::Redland::URI <i>URI</i> and the value is a string. If <i>VALUE</i> is given, the feature is set to that value, otherwise the current value is returned.</dd>
</dl> <h2>SEE ALSO</h2>
<p>RDF::Redland::Parser, RDF::Redland::URI</p> <h2>AUTHOR</h2>
<p>Dave Beckett - http://www.dajobe.org/</p>
