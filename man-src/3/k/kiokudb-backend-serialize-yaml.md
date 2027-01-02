---
title: "KiokuDB::Backend::Serialize::YAML(3)"
name: "kiokudb-backend-serialize-yaml"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend-serialize-yaml/"
description: "KiokuDB::Backend::Serialize::YAML – YAML::XS based serialization of KiokuDB::Entry objects."
---

<p>KiokuDB::Backend::Serialize::YAML – YAML::XS based serialization of KiokuDB::Entry objects.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyBackend;
    use Moose;
    with qw(KiokuDB::Backend::Serialize::YAML);</code></pre><h2>DESCRIPTION</h2>
<p>KiokuDB::Backend::Serialize::Delegate is preferred to using this directly.</p> <h2>METHODS</h2>
<dl> 
<dt>serialize $entry</dt> 
<dd>Calls YAML::XS::Dump</dd> 
<dt>deserialize $str</dt> 
<dd>Calls YAML::XS::Load</dd> 
<dt>serialize_to_stream $fh, $entry</dt> 
<dd>Serializes the entry and prints to the file handle.</dd> 
<dt>deserialize_from_stream $fh</dt> 
<dd>Reads until a YAML document boundary is reached, and then deserializes the current buffer.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
