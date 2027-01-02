---
title: "RDF::Redland::URI(3)"
name: "rdf-redland-uri"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-redland-uri/"
description: "RDF::Redland::URI – Redland RDF URI Class"
---

<p>RDF::Redland::URI – Redland RDF URI Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Redland;
  my $uri=new RDF::Redland::URI("http://example.com/");
  my $uri2=RDF::Redland::URI-&gt;new_from_uri($uri);
  print $uri2-&gt;as_string,"\n";</code></pre><h2>DESCRIPTION</h2>
<p>Represents a URI as a mostly-opaque object for identifying things in the RDF world. The URIs are also used for identifying features for the RDF::Redland::Parser and RDF::Redland::Serializer classes.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>new STRING</dt> 
<dd>Create a new RDF::Redland::URI object from a URI string.</dd> 
<dt>clone URI</dt> 
<dd>Copy a RDF::Redland::URI</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>as_string</dt> 
<dd>Return the statement formatted as a string (UTF-8 encoded).</dd> 
<dt>equals URI</dt> 
<dd>Return non zero if this uri is equal to URI</dd>
</dl> <h2>OLD METHODS</h2>
<dl> 
<dt>new_from_uri URI</dt> 
<dd>Create a new RDF::Redland::URI object from RDF::Redland::URI <i>URI</i> (copy constructor). Instead use:  <pre>  $u=$uri-&gt;clone
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>RDF::Redland::Parser</p> <h2>AUTHOR</h2>
<p>Dave Beckett - http://www.dajobe.org/</p>
