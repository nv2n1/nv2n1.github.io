---
title: "KiokuDB::Backend::Role::Scan(3)"
name: "kiokudb-backend-role-scan"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend-role-scan/"
description: "KiokuDB::Backend::Role::Scan – Root set iteration"
---

<p>KiokuDB::Backend::Role::Scan – Root set iteration</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    with qw(KiokuDB::Backend::Role::Scan);
    sub all_entries {
        my $self = shift;
        # return all root set entries
        return Data::Stream::Bulk::Foo-&gt;new(...);
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is a role for iterative scanning of all entries in a backend.</p>
<p>It is used for database backups, and various other tasks.</p> <h2>REQUIRED METHODS</h2>
<dl> 
<dt>all_entries</dt> 
<dd>Should return a Data::Stream::Bulk stream enumerating all entries in the database.</dd>
</dl> <h2>OPTIONAL METHODS</h2>
<p>These method have default implementations defined in terms of &quot;all_entries&quot; but maybe overridden if there is a more optimal solution than just filtering that stream.</p>
<dl> 
<dt>root_entries</dt> 
<dd>Should return a Data::Stream::Bulk of just the root entries.</dd> 
<dt>child_entries</dt> 
<dd>Should return a Data::Stream::Bulk of everything but the root entries.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
