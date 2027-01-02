---
title: "WebService::Solr::Document(3)"
name: "webservice-solr-document"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-solr-document/"
description: "WebService::Solr::Document – A document object"
---

<p>WebService::Solr::Document – A document object</p> <h2>SYNOPSIS</h2>
<pre><code>    my $doc = WebService::Solr::Document-&gt;new;
    $doc-&gt;add_fields( @fields );
    $doc-&gt;boost( 2.0 );
    my $id = $doc-&gt;value_for( 'id' );
    my @subjects = $doc-&gt;values_for( 'subject' );</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a basic document object, which is basically a collection of fields.</p> <h2>ACCESSORS</h2>
<ul> <li>fields - an array of fields</li> <li>boost - a floating-point &quot;boost&quot; value</li>
</ul> <h2>METHODS</h2> <h3>new( @fields|\@fields )</h3>
<p>Constructs a new document object given @fields. A field can be a WebService::Solr::Field object, or a structure accepted by &quot;WebService::Solr::Field-&gt;new&quot;.</p> <h3>BUILDARGS( @args )</h3>
<p>A Moose override to allow our custom constructor.</p> <h3>add_fields( @fields|\@fields )</h3>
<p>Adds @fields to the document.</p> <h3>field_names</h3>
<p>Returns a list of field names that are in this document.</p> <h3>value_for( $name )</h3>
<p>Returns the first value for $name.</p> <h3>values_for( $name )</h3>
<p>Returns all values for $name.</p> <h3>to_element( )</h3>
<p>Serializes the object to an XML::Easy::Element object.</p> <h3>to_xml( )</h3>
<p>Serializes the object to xml.</p> <h2>AUTHORS</h2>
<p>Andy Lester &quot;andy@petdance.com&quot;</p>
<p>Brian Cassidy &lt;bricas@cpan.org&gt;</p>
<p>Kirk Beers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2014 National Adult Literacy Database Copyright 2015-2020 Andy Lester</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
