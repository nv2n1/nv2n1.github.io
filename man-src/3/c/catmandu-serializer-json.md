---
title: "Catmandu::Serializer::json(3)"
name: "catmandu-serializer-json"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-serializer-json/"
description: "Catmandu::Serializer – A (de)serializer from and to json"
---

<p>Catmandu::Serializer – A (de)serializer from and to json</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyPackage;
    use Moo;
    with 'Catmandu::Serializer';
    
    # You have now  serialize and deserialize methods available
    package main;
    my $obj = MyPackage-&gt;new;
    my $obj = MyPackage-&gt;new(serializer =&gt; 'json');
    $obj-&gt;serialize( { foo =&gt; 'bar' } );  # JSON 
    $obj-&gt;deserialize( "{'foo':'bar'}" );  # Perl</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Serializer</p>
