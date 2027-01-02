---
title: "Path::Dispatcher::Rule::Enum(3)"
name: "path-dispatcher-rule-enum"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-dispatcher-rule-enum/"
description: "Path::Dispatcher::Rule::Enum – one of a list of strings must match"
---

<p>Path::Dispatcher::Rule::Enum – one of a list of strings must match</p> <h2>VERSION</h2>
<p>version 1.08</p> <h2>SYNOPSIS</h2>
<pre><code>    my $rule = Path::Dispatcher::Rule::Enum-&gt;new(
        enum  =&gt; [qw(perl ruby python php)],
        block =&gt; sub { warn "I love " . shift-&gt;pos(1) },
    );</code></pre><h2>DESCRIPTION</h2>
<p>Rules of this class check whether the path matches any of its &quot;enum&quot; strings.</p> <h2>ATTRIBUTES</h2> <h3>enum</h3> <h3>case_sensitive</h3> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Path-Dispatcher&gt; (or bug-Path-Dispatcher@rt.cpan.org &lt;mailto:bug-Path-Dispatcher@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &quot;&lt;sartak at bestpractical.com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
