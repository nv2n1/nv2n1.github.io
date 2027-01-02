---
title: "Path::Dispatcher::Rule::Dispatch(3)"
name: "path-dispatcher-rule-dispatch"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-dispatcher-rule-dispatch/"
description: "Path::Dispatcher::Rule::Dispatch – redispatch"
---

<p>Path::Dispatcher::Rule::Dispatch – redispatch</p> <h2>VERSION</h2>
<p>version 1.08</p> <h2>SYNOPSIS</h2>
<pre><code>    my $dispatcher = Path::Dispatcher-&gt;new(
        rules =&gt; [
            Path::Dispatcher::Rule::Tokens-&gt;new(
                tokens =&gt; [ 'help' ],
                block  =&gt; sub { show_help },
            ),
            Path::Dispatcher::Rule::Tokens-&gt;new(
                tokens =&gt; [ 'quit' ],
                block  =&gt; sub { exit },
            ),
        ],
    );
    my $rule = Path::Dispatcher::Rule::Dispatch-&gt;new(
        dispatcher =&gt; $dispatcher,
    );
    $rule-&gt;run("help");</code></pre><h2>DESCRIPTION</h2>
<p>Rules of this class use another dispatcher to match the path.</p> <h2>ATTRIBUTES</h2> <h3>dispatcher</h3>
<p>A Path::Dispatcher object. Its matches will be returned by matching this rule.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Path-Dispatcher&gt; (or bug-Path-Dispatcher@rt.cpan.org &lt;mailto:bug-Path-Dispatcher@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &quot;&lt;sartak at bestpractical.com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
