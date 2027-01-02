---
title: "KiokuDB::Role::UUIDs(3)"
name: "kiokudb-role-uuids"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-role-uuids/"
description: "KiokuDB::Role::UUIDs – UUID generation role."
---

<p>KiokuDB::Role::UUIDs – UUID generation role.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    with qw(KiokuDB::Role::UUIDs);</code></pre><h2>DESCRIPTION</h2>
<p>This role provides UUID assignment.</p>
<p>Depending on the $SERIAL_IDS variable being true at compile time, and availability of UUID generation module (Data::UUID::LibUUID falling back to Data::UUID) an implementation role is selected.</p> <h2>METHODS</h2>
<dl> 
<dt>generate_uuid</dt> 
<dd>Create a new UUID</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
