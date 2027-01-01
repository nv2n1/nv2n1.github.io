---
title: "Catmandu::IdGenerator::UUID(3)"
name: "catmandu-idgenerator-uuid"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-idgenerator-uuid/"
description: "Catmandu::IdGenerator::UUID – Generator of UUID identifiers"
---

<p>Catmandu::IdGenerator::UUID – Generator of UUID identifiers</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::IdGenerator::UUID;
    my $x = Catmandu::IdGenerator::UUID-&gt;new;
    for (1..100) {
       printf "id: %s\n" , $x-&gt;generate;
    }</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::IdGenerator generates identifiers based on the Universally Unique Identifier (UUID) v1 standard. A UUID string is a 128 bit number represented by lowercase hexadecimal digits such as &quot;de305d54-75b4-431b-adb2-eb6b9e546014&quot;.</p>
