---
title: "WebService::Solr::Field(3)"
name: "webservice-solr-field"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-solr-field/"
description: "WebService::Solr::Field – A field object"
---

<p>WebService::Solr::Field – A field object</p> <h2>SYNOPSIS</h2>
<pre><code>    my $field = WebService::Solr::Field-&gt;new( foo =&gt; 'bar' );</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a field from a document, which is basically a name-value pair.</p> <h2>ACCESSORS</h2>
<ul> <li>name - the field's name</li> <li>value - the field's value</li> <li>boost - a floating-point boost value</li>
</ul> <h2>METHODS</h2> <h3>new( $name =&gt; $value, \%options )</h3>
<p>Creates a new field object. Currently, the only option available is a &quot;boost&quot; value.</p> <h3>BUILDARGS( @args )</h3>
<p>A Moo override to allow our custom constructor.</p> <h3>to_element( )</h3>
<p>Serializes the object to an XML::Easy::Element object.</p> <h3>to_xml( )</h3>
<p>Serializes the object to xml.</p> <h2>AUTHORS</h2>
<p>Andy Lester &quot;andy@petdance.com&quot;</p>
<p>Brian Cassidy &lt;bricas@cpan.org&gt;</p>
<p>Kirk Beers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2014 National Adult Literacy Database Copyright 2015-2020 Andy Lester</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
