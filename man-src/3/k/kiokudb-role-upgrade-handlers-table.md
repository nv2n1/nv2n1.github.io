---
title: "KiokuDB::Role::Upgrade::Handlers::Table(3)"
name: "kiokudb-role-upgrade-handlers-table"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-role-upgrade-handlers-table/"
description: "KiokuDB::Role::Upgrade::Handlers::Table – A role for classes"
---

<p>KiokuDB::Role::Upgrade::Handlers::Table – A role for classes</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    with qw(KiokuDB::Role::Upgrade::Handlers::Table);
    use constant kiokudb_upgrade_handlers_table =&gt; {
        # like the individual entries in class_version_table
        "0.01" =&gt; "0.02",
        "0.02" =&gt; sub {
            ...
        },
    };</code></pre><h2>DESCRIPTION</h2>
<p>This class lets you provide the version handling table as part of the class definition, instead of as arguments to the KiokuDB handle constructor.</p>
<p>See KiokuDB::TypeMap::Entry::MOP more details and KiokuDB::Role::Upgrade::Data for a lower level alternative.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
