---
title: "DBI::Gofer::Serializer::Storable(3)"
name: "dbi-gofer-serializer-storable"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbi-gofer-serializer-storable/"
description: "DBI::Gofer::Serializer::Storable – Gofer serialization using Storable"
---

<p>DBI::Gofer::Serializer::Storable – Gofer serialization using Storable</p> <h2>SYNOPSIS</h2>
<pre><code>    $serializer = DBI::Gofer::Serializer::Storable-&gt;new();
    $string = $serializer-&gt;serialize( $data );
    ($string, $deserializer_class) = $serializer-&gt;serialize( $data );
    $data = $serializer-&gt;deserialize( $string );</code></pre><h2>DESCRIPTION</h2>
<p>Uses <b>Storable::nfreeze()</b> to serialize and <b>Storable::thaw()</b> to deserialize.</p>
<p>The <b>serialize()</b> method sets local $Storable::forgive_me = 1; so it doesn't croak if it encounters any data types that can't be serialized, such as code refs.</p>
<p>See also DBI::Gofer::Serializer::Base.</p>
