---
title: "Test::File::ShareDir::TempDirObject(3)"
name: "test-file-sharedir-tempdirobject"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-file-sharedir-tempdirobject/"
description: "Test::File::ShareDir::TempDirObject – Internal Object to make code simpler."
---

<p>Test::File::ShareDir::TempDirObject – Internal Object to make code simpler.</p> <h2>VERSION</h2>
<p>version 1.001002</p> <h2>SYNOPSIS</h2>
<pre><code>    my $object = $class-&gt;new({
        -root =&gt; 'foo', # optional
        -share =&gt; {
            -module =&gt; {
                'baz' =&gt; 'dir',
            },
            -dist =&gt; {
                'Task-baz' =&gt; 'otherdir',
            },
        },
    });
    # installs a sharedir for 'baz' by copying 'foo/dir'
    $object-&gt;_install_module('baz');
    # installs a shardir for distribution 'Task-baz' by copying 'foo/otherdir'
    $object-&gt;_install_dist('Task-baz');
    # add to @INC
    unshift @INC, $object-&gt;_tempdir-&gt;stringify;</code></pre><h2>METHODS</h2> <h3>new</h3>
<p>Creates a new instance of this object.</p> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentnl@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
