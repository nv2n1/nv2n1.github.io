---
title: "Devel::REPL::Plugin::Peek(3)"
name: "devel-repl-plugin-peek"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-repl-plugin-peek/"
description: "Devel::REPL::Plugin::Peek – Devel::Peek plugin for Devel::REPL."
---

<p>Devel::REPL::Plugin::Peek – Devel::Peek plugin for Devel::REPL.</p> <h2>VERSION</h2>
<p>version 1.003029</p> <h2>SYNOPSIS</h2>
<pre><code>  repl&gt; #peek "foo"
  SV = PV(0xb3dba0) at 0xb4abc0
    REFCNT = 1
    FLAGS = (POK,READONLY,pPOK)
    PV = 0x12bcf70 "foo"\0
    CUR = 3
    LEN = 4</code></pre><h2>DESCRIPTION</h2>
<p>This Devel::REPL::Plugin adds a &quot;peek&quot; command that calls &quot;Dump&quot; in Devel::Peek instead of the normal printing.</p> <h2>SEE ALSO</h2>
<p>Devel::REPL, Devel::Peek</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Devel-REPL&gt; (or bug-Devel-REPL@rt.cpan.org &lt;mailto:bug-Devel-REPL@rt.cpan.org&gt;).</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#devel&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#devel-repl&gt;.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Matt S Trout - mst (at) shadowcatsystems.co.uk (&lt;http://www.shadowcatsystems.co.uk/&gt;).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
