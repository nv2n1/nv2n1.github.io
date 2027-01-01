---
title: "Devel::REPL::Plugin::Interrupt(3)"
name: "devel-repl-plugin-interrupt"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-repl-plugin-interrupt/"
description: "Devel::REPL::Plugin::Interrupt – Traps SIGINT to kill long-running lines"
---

<p>Devel::REPL::Plugin::Interrupt – Traps SIGINT to kill long-running lines</p> <h2>VERSION</h2>
<p>version 1.003029</p> <h2>DESCRIPTION</h2>
<p>By default Devel::REPL exits on SIGINT (usually Ctrl-C). If you load this module, SIGINT will be trapped and used to kill long-running commands (statements) and also to kill the line being edited (like eg. BASH do). (You can still use Ctrl-D to exit.)</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Devel-REPL&gt; (or bug-Devel-REPL@rt.cpan.org &lt;mailto:bug-Devel-REPL@rt.cpan.org&gt;).</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#devel&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#devel-repl&gt;.</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &quot;&lt;sartak at gmail dot com&gt;&quot;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Matt S Trout - mst (at) shadowcatsystems.co.uk (&lt;http://www.shadowcatsystems.co.uk/&gt;).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
