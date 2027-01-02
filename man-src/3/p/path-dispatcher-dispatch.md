---
title: "Path::Dispatcher::Dispatch(3)"
name: "path-dispatcher-dispatch"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-dispatcher-dispatch/"
description: "Path::Dispatcher::Dispatch – a list of matches"
---

<p>Path::Dispatcher::Dispatch – a list of matches</p> <h2>VERSION</h2>
<p>version 1.08</p> <h2>SYNOPSIS</h2>
<pre><code>    my $dispatcher = Path::Dispatcher-&gt;new(
        rules =&gt; [
            Path::Dispatcher::Rule::Tokens-&gt;new(
                tokens =&gt; [ 'attack', qr/^\w+$/ ],
                block  =&gt; sub { attack(shift-&gt;pos(2)) },
            ),
        ],
    );
    my $dispatch = $dispatcher-&gt;dispatch("attack goblin");
    $dispatch-&gt;matches;     # list of matches (in this case, one)
    $dispatch-&gt;has_matches; # whether there were any matches
    $dispatch-&gt;run; # attacks the goblin</code></pre><h2>DESCRIPTION</h2>
<p>Dispatching creates a &quot;dispatch&quot; which is little more than a (possibly empty!) list of matches.</p> <h2>ATTRIBUTES</h2> <h3>matches</h3>
<p>The list of Path::Dispatcher::Match that correspond to the rules that were matched.</p> <h2>METHODS</h2> <h3>run</h3>
<p>Executes the first match.</p>
<p>Each match's &quot;run&quot; in Path::Dispatcher::Match method is evaluated in scalar context. The return value of this method is a list of these scalars (or the first if called in scalar context).</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Path-Dispatcher&gt; (or bug-Path-Dispatcher@rt.cpan.org &lt;mailto:bug-Path-Dispatcher@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &quot;&lt;sartak at bestpractical.com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
