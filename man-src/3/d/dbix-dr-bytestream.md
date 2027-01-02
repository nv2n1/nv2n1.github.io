---
title: "DBIx::DR::ByteStream(3)"
name: "dbix-dr-bytestream"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-dr-bytestream/"
description: "DBIx::DR::ByteStream – ByteStream"
---

<p>DBIx::DR::ByteStream – ByteStream</p> <h2>SYNOPSIS</h2>
<pre><code>    use DBIx::DR::ByteStream;
    my $str = DBIx::DR::ByteStream-&gt;new('abc');
    print "%s\n", $str-&gt;content;</code></pre><h2>METHODS</h2> <h3>new</h3>
<p>Constructor.</p> <h3>content</h3>
<p>Returns content.</p> <h2>COPYRIGHT</h2>
<pre> Copyright (C) 2011 Dmitry E. Oboukhov &lt;unera@debian.org&gt;
 Copyright (C) 2011 Roman V. Nikolaev &lt;rshadow@rambler.ru&gt;
 This program is free software, you can redistribute it and/or
 modify it under the terms of the Artistic License.
</pre>
