---
title: "Catmandu::Serializer(3)"
name: "catmandu-serializer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-serializer/"
description: "Catmandu::Serializer – Base class for all Catmandu Serializers"
---

<p>Catmandu::Serializer – Base class for all Catmandu Serializers</p> <h2>SYNOPSIS</h2>
<pre><code>    package Catmandu::Serializer::Foo;
    use Moo;
    sub serialize {
        my ($self,$data) = @_;
        .. transform the data to a string and return it...
    }
    sub deserialize {
        my ($self,$string) = @_;
        ... transform the string into a perl hash ...
    }
    package MyPackage;
    use Moo;
    with 'Catmandu::Serializer';
    package main;
    my $pkg = MyPackage-&gt;new;
    my $string = $pkg-&gt;serialize({ foo =&gt; 'bar' });
    my $perl   = $pkg-&gt;deserialize($string);
    # Using Catmandu::Serializer::Foo 
    my $pkg = MyPackage-&gt;new( serialization_format =&gt; 'Foo' );
    my $string = $pkg-&gt;serialize({ foo =&gt; 'bar' });
    my $perl   = $pkg-&gt;deserialize($string);</code></pre><h2>DESCRIPTION</h2>
<p>This is a convience class to send Perl hashes easily over the wire without having to instantiate a Catmandu::Importer and Catmandu::Exporter which are more suited for processing IO streams.</p>  <h2>serialization_format</h2>
<p>The name of the package that serializes data.</p> <h2>serializer</h2>
<p>An instance of the package that serializes.</p> <h2>METHODS</h2> <h3>serialize($perl)</h3>
<p>Serialize a perl data structure into a string.</p> <h3>deserialize($bytes)</h3>
<p>Deserialize bytes into a perl data structure.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Store::DBI, Catmandu::Serializer::json, Catmandu::Serializer::storabe, Catmandu::Serializer::messagepack</p>
