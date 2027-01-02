---
title: "Test::File::ShareDir::Module(3)"
name: "test-file-sharedir-module"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-file-sharedir-module/"
description: "Test::File::ShareDir::Module – Simplified module oriented ShareDir tester"
---

<p>Test::File::ShareDir::Module – Simplified module oriented ShareDir tester</p> <h2>VERSION</h2>
<p>version 1.001002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::File::ShareDir::Module {
        '-root' =&gt; "some/root/path",
        'Module::Foo' =&gt; "share/ModuleFoo",
    };</code></pre><p>"-root" is optional, and defaults to "cwd"</p><p>NOTE: There's a bug prior to 5.18 with "use Foo { -key =&gt; }", so for backwards compatibility, make sure you either quote the key: "use Foo { '-key' =&gt; }", or make it the non-first key.</p><h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentnl@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
