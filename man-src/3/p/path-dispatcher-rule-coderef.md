---
title: "Path::Dispatcher::Rule::CodeRef(3)"
name: "path-dispatcher-rule-coderef"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-dispatcher-rule-coderef/"
description: "Path::Dispatcher::Rule::CodeRef – predicate is any subroutine"
---

<p>Path::Dispatcher::Rule::CodeRef – predicate is any subroutine</p> <h2>VERSION</h2>
<p>version 1.08</p> <h2>SYNOPSIS</h2>
<pre><code>    my $rule = Path::Dispatcher::Rule::CodeRef-&gt;new(
        matcher =&gt; sub { time % 2 },
        block =&gt; sub { warn "Odd time!" },
    );
    my $undef = $rule-&gt;match("foo"); # even time; no match :)
    my $match = $rule-&gt;match("foo"); # odd time; creates a Path::Dispatcher::Match
    $rule-&gt;run; # warns "Odd time!"</code></pre><h2>DESCRIPTION</h2>
<p>Rules of this class can match arbitrarily complex values. This should be used only when there is no other recourse, because there's no way we can inspect how things match.</p>
<p>You're much better off creating a custom subclass of Path::Dispatcher::Rule if at all possible.</p> <h2>ATTRIBUTES</h2> <h3>matcher</h3>
<p>A coderef that returns &quot;undef&quot; if there's no match, otherwise a list of strings (the results).</p>
<p>The coderef receives the path object as its argument, and the path string as $_.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Path-Dispatcher&gt; (or bug-Path-Dispatcher@rt.cpan.org &lt;mailto:bug-Path-Dispatcher@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &quot;&lt;sartak at bestpractical.com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
