---
title: "DBI::Gofer::Serializer::DataDumper(3)"
name: "dbi-gofer-serializer-datadumper"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbi-gofer-serializer-datadumper/"
description: "DBI::Gofer::Serializer::DataDumper – Gofer serialization using DataDumper"
---

<p>DBI::Gofer::Serializer::DataDumper – Gofer serialization using DataDumper</p> <h2>SYNOPSIS</h2>
<pre><code>    $serializer = DBI::Gofer::Serializer::DataDumper-&gt;new();
    $string = $serializer-&gt;serialize( $data );</code></pre><h2>DESCRIPTION</h2>
<p>Uses DataDumper to serialize. Deserialization is not supported. The output of this class is only meant for human consumption.</p>
<p>See also DBI::Gofer::Serializer::Base.</p>
