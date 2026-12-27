---
title: "DBI::Gofer::Serializer::Base(3)"
name: "dbi-gofer-serializer-base"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbi-gofer-serializer-base/"
description: "DBI::Gofer::Serializer::Base – base class for Gofer serialization"
---

<p>DBI::Gofer::Serializer::Base – base class for Gofer serialization</p> <h2>SYNOPSIS</h2>
<pre><code>    $serializer = $serializer_class-&gt;new();
    $string = $serializer-&gt;serialize( $data );
    ($string, $deserializer_class) = $serializer-&gt;serialize( $data );
    $data = $serializer-&gt;deserialize( $string );</code></pre><h2>DESCRIPTION</h2>
<p>DBI::Gofer::Serializer::* classes implement a very minimal subset of the Data::Serializer API.</p>
<p>Gofer serializers are expected to be very fast and are not required to deal with anything other than non-blessed references to arrays and hashes, and plain scalars.</p>
