---
title: "Attean::API::AbbreviatingSerializer(3)"
name: "attean-api-abbreviatingserializer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-abbreviatingserializer/"
description: "Attean::API::AbbreviatingSerializer – Role for serializers that can abbreviate IRIs as prefixed names or relative IRIs"
---

<p>Attean::API::AbbreviatingSerializer – Role for serializers that can abbreviate IRIs as prefixed names or relative IRIs</p> <h2>VERSION</h2>
<p>This document describes Attean::API::AbbreviatingSerializer version 0.035</p> <h2>DESCRIPTION</h2>
<p>The Attean::API::AbbreviatingSerializer role defines an API for serializers of RDF and SPARQL result data that can abbreviate IRI values as prefixed names or relative IRIs.</p> <h2>ROLES</h2>
<p>This role consumes the Attean::API::Serializer roles which provide the following methods:</p>
<dl> 
<dt>&quot;serialize_list_to_io( $fh, @elements )&quot;</dt> 
 
<dt>serialize_list_to_bytes( @elements )</dt> 

</dl> <h2>ATTRIBUTES</h2>
<p>The following attributes exist:</p>
<dl> 
<dt>&quot;base&quot;</dt> 
<dd>An Attean::API::IRI object representing the base against which relative IRIs in the serialized data should be resolved.</dd> 
<dt>&quot;namespaces&quot;</dt> 
<dd>A URI::NamespaceMap object representing prefix and namespace URI pairs that can be used to create abbreviations.</dd> 
<dt>&quot;omit_base&quot;</dt> 
<dd>A boolean attribute that can be set to true if the serializer should not include the base URI in the serialized output. This is useful for making relative URIs that can be resolved by other systems.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
