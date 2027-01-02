---
title: "KiokuDB::Backend::Serialize::JSON(3)"
name: "kiokudb-backend-serialize-json"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend-serialize-json/"
description: "KiokuDB::Backend::Serialize::JSON – Role to serialize entries to JSON strings with KiokuDB::Backend::Serialize::JSPON semantics"
---

<p>KiokuDB::Backend::Serialize::JSON – Role to serialize entries to JSON strings with KiokuDB::Backend::Serialize::JSPON semantics</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    with qw(KiokuDB::Backend::Serialize::JSON);
    sub foo {
        my ( $self, $entry ) = @_;
        my $json_string = $self-&gt;serialize($entry);
    }</code></pre><h2>DESCRIPTION</h2>
<p>This role provides additional convenience attributes and methods for backends that encode entries to JSON strings, on top of KiokuDB::Backend::Serialize::JSPON which only restructures the data.</p>
<p>KiokuDB::Backend::Serialize::Delegate is preferred to using this directly.</p> <h2>METHODS</h2>
<dl> 
<dt>serialize $entry</dt> 
<dd>Returns a JSON string</dd> 
<dt>deserialize $json_str</dt> 
<dd>Returns a KiokuDB::Entry</dd>
</dl> <h2>ATTRIBUTES</h2>
<dl> 
<dt>json</dt> 
<dd>The JSON instance used to encode/decode the JSON.</dd> 
<dt>pretty</dt> 
<dd>Whether or not to pass the &quot;pretty&quot; flag to the JSON object after construction.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
