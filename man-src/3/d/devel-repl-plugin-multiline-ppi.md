---
title: "Devel::REPL::Plugin::MultiLine::PPI(3)"
name: "devel-repl-plugin-multiline-ppi"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-repl-plugin-multiline-ppi/"
description: "Devel::REPL::Plugin::MultiLine::PPI – Read lines until all blocks are closed"
---

<p>Devel::REPL::Plugin::MultiLine::PPI – Read lines until all blocks are closed</p> <h2>VERSION</h2>
<p>version 1.003029</p> <h2>SYNOPSIS</h2>
<pre><code>    use Devel::REPL;
    my $repl = Devel::REPL-&gt;new;
    $repl-&gt;load_plugin('LexEnv');
    $repl-&gt;load_plugin('History');
    $repl-&gt;load_plugin('MultiLine::PPI');
    $repl-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Plugin that will collect lines until you have no unfinished structures. This lets you write subroutines, &quot;if&quot; statements, loops, etc. more naturally.</p>
<p>For example, without a MultiLine plugin,</p>

<pre>    $ my $x = 3;
    3
    $ if ($x == 3) {
</pre>
<p>will throw a compile error, because that &quot;if&quot; statement is incomplete. With a MultiLine plugin,</p>

<pre>    $ my $x = 3;
    3
    $ if ($x == 3) {
    &gt; print &quot;OH NOES!&quot;
    &gt; }
    OH NOES
    1
</pre>
<p>you may write the code across multiple lines, such as in &quot;irb&quot; and &quot;python&quot;.</p>
<p>This module uses PPI. This plugin is named &quot;MultiLine::PPI&quot; because someone else may conceivably implement similar behavior some other less dependency-heavy way.</p> <h2>SEE ALSO</h2>
<p>&quot;Devel::REPL&quot;</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Devel-REPL&gt; (or bug-Devel-REPL@rt.cpan.org &lt;mailto:bug-Devel-REPL@rt.cpan.org&gt;).</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#devel&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#devel-repl&gt;.</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &quot;&lt;sartak at gmail dot com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2007 by Shawn M Moore</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
