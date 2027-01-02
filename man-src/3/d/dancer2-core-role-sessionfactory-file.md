---
title: "Dancer2::Core::Role::SessionFactory::File(3)"
name: "dancer2-core-role-sessionfactory-file"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-role-sessionfactory-file/"
description: "Dancer2::Core::Role::SessionFactory::File – Role for file-based session factories"
---

<p>Dancer2::Core::Role::SessionFactory::File – Role for file-based session factories</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>This is a specialized SessionFactory role for storing session data in files.</p>
<p>This role manages the files. Classes consuming it only need to handle serialization and deserialization.</p>
<p>Classes consuming this must satisfy three requirements: &quot;_suffix&quot;, &quot;_freeze_to_handle&quot; and &quot;_thaw_from_handle&quot;.</p>

<pre>    package Dancer2::Session::XYX;
    use Dancer2::Core::Types;
    use Moo;
    has _suffix =&gt; (
        is      =&gt; 'ro',
        isa     =&gt; Str,
        default =&gt; sub { '.xyz' },
    );
    with 'Dancer2::Core::Role::SessionFactory::File';
    sub _freeze_to_handle {
        my ($self, $fh, $data) = @_;
        # ... do whatever to get data into $fh
        return;
    }
    sub _thaw_from_handle {
        my ($self, $fh) = @_;
        my $data;
        # ... do whatever to get data from $fh
        return $data;
    }
    1;
</pre> <h2>ATTRIBUTES</h2> <h3>session_dir</h3>
<p>Where to store the session files. Defaults to &quot;./sessions&quot;.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
