---
title: "suggested(3)"
name: "suggested"
section: "3"
letter: "s"
url: "/docs/linux/man/3-suggested/"
description: "suggested – Load suggested modules on demand when available"
---

<p>suggested – Load suggested modules on demand when available</p> <h2>VERSION</h2>
<p>version 0.003</p> <h2>SYNOPSIS</h2>
<pre><code>    use suggested 'Foo::Bar', {
        'Bar::Baz' =&gt; '1.23',
        'Wibble'   =&gt; '0.14',
    };
    if ( suggested-&gt;has( 'Foo::Bar' ) ) {
        # do something with Foo::Bar
    }</code></pre><h2>DESCRIPTION</h2>
<p>This works just like recommended, but a suggestion is less strong than a recommendation. This is provided for self-documentation purposes.</p> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
