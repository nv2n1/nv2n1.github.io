---
title: "KiokuDB::Role::UUIDs::SerialIDs(3)"
name: "kiokudb-role-uuids-serialids"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-role-uuids-serialids/"
description: "KiokuDB::Role::UUIDs::SerialIDs – Serial ID assignment based on a global counter."
---

<p>KiokuDB::Role::UUIDs::SerialIDs – Serial ID assignment based on a global counter.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    # set before loading:
    BEGIN { $KiokuDB::SERIAL_IDS = 1 }
    use KiokuDB;</code></pre><h2>DESCRIPTION</h2>
<p>This role provides an alternate, development only ID generation role.</p>
<p>The purpose of this role is to ease testing when the database is created from scratch on each run. Objects will typically be assigned the same IDs between runs, making things easier to follow.</p>
<p>Do <b>NOT</b> use this role for storage of actual data, because ID clashes are almost guaranteed to cause data loss.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
