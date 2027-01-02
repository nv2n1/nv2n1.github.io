---
title: "Dancer2::Template::Tiny(3)"
name: "dancer2-template-tiny"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-template-tiny/"
description: "Dancer2::Template::Tiny – Template::Tiny engine for Dancer2"
---

<p>Dancer2::Template::Tiny – Template::Tiny engine for Dancer2</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>SYNOPSIS</h2>
<p>This template engine allows you to use Template::Tiny in Dancer2.</p><p>Template::Tiny is an implementation of a subset of Template::Toolkit (the major parts) but takes much less memory and is faster. If you're only using the main functions of Template::Toolkit, you could use Template::Tiny. You can also seamlessly move back to Template::Toolkit whenever you want.</p><p>To use this engine, all you need to configure in your Dancer2's "config.yaml":</p><pre><code>    template: "tiny"</code></pre><p>Of course, you can also set this while working using "set":</p><pre><code>    # code code code
    set template =&gt; 'tiny';</code></pre><p>Since Dancer2 has internal support for a wrapper-like option with the "layout" configuration option, you can have a Template::Toolkit-like WRAPPER even though Template::Tiny doesn't really support it.</p><h2>METHODS</h2> <h3>render($template, \%tokens)</h3>
<p>Renders the template. The first arg is a filename for the template file or a reference to a string that contains the template. The second arg is a hashref for the tokens that you wish to pass to Template::Toolkit for rendering.</p> <h2>SEE ALSO</h2>
<p>Dancer2, Dancer2::Core::Role::Template, Template::Tiny.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
