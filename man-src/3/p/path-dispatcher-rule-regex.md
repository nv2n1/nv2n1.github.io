---
title: "Path::Dispatcher::Rule::Regex(3)"
name: "path-dispatcher-rule-regex"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-dispatcher-rule-regex/"
description: "Path::Dispatcher::Rule::Regex – predicate is a regular expression"
---

<p>Path::Dispatcher::Rule::Regex – predicate is a regular expression</p> <h2>VERSION</h2>
<p>version 1.08</p> <h2>SYNOPSIS</h2>
<pre><code>    my $rule = Path::Dispatcher::Rule::Regex-&gt;new(
        regex =&gt; qr{^/comment(s?)/(\d+)$},
        block =&gt; sub { display_comment(shift-&gt;pos(2)) },
    );</code></pre><h2>DESCRIPTION</h2>
<p>Rules of this class use a regular expression to match against the path.</p> <h2>ATTRIBUTES</h2> <h3>regex</h3>
<p>The regular expression to match against the path. It works just as you'd expect!</p>
<p>The capture variables ($1, $2, etc) will be available in the match object as &quot;-&gt;pos(1)&quot; etc. &quot;$`&quot;, $&amp;, and &quot;$'&quot; are not restored.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Path-Dispatcher&gt; (or bug-Path-Dispatcher@rt.cpan.org &lt;mailto:bug-Path-Dispatcher@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &quot;&lt;sartak at bestpractical.com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
