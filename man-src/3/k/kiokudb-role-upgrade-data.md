---
title: "KiokuDB::Role::Upgrade::Data(3)"
name: "kiokudb-role-upgrade-data"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-role-upgrade-data/"
description: "KiokuDB::Role::Upgrade::Data – Classes that provide their own upgrade routine."
---

<p>KiokuDB::Role::Upgrade::Data – Classes that provide their own upgrade routine.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    with qw(KiokuDB::Role::Upgrade::Data);
    sub kiokudb_upgrade_data {
        my ( $class, %args ) = @_;
        # convert the data from the old version of the class to the new version
        # as necessary
        $args{entry}-&gt;derive(
            class_version =&gt; our $VERSION,
            ...
        );
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class allows you to take control the data conversion process completely (there is only one handler per class, not one handler per version with this approach).</p>
<p>See KiokuDB::Role::Upgrade::Handlers::Table for a more DWIM approach, and KiokuDB::TypeMap::Entry::MOP for more details.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
