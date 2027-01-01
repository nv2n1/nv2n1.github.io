---
title: "Devel::REPL::Plugin::B::Concise(3)"
name: "devel-repl-plugin-b-concise"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-repl-plugin-b-concise/"
description: "Devel::REPL::Plugin::B::Concise – B::Concise dumping of expression optrees"
---

<p>Devel::REPL::Plugin::B::Concise – B::Concise dumping of expression optrees</p> <h2>VERSION</h2>
<p>version 1.003029</p> <h2>SYNOPSIS</h2>
<pre><code>  repl&gt; #concise -exec -terse {
  &gt; foo =&gt; foo(),
  &gt; }
  COP (0x138b1e0) nextstate
  OP (0x13bd280) pushmark
  SVOP (0x138c6a0) const  PV (0xbbab50) "foo"
  OP (0x13bbae0) pushmark
  SVOP (0x13bcee0) gv  GV (0xbbb250) *Devel::REPL::Plugin::B::Concise::foo
  UNOP (0x13890a0) entersub [1]
  LISTOP (0x13ba020) anonhash
  UNOP (0x5983d0) leavesub [1]</code></pre><h2>DESCRIPTION</h2>
<p>This plugin provides a &quot;concise&quot; command that uses B::Concise to dump optrees of expressions.</p>
<p>The code is not actually executed, which means that when used with Deve::REPL::Plugin::OutputCache there is no new value in &quot;_&quot;.</p>
<p>The command takes the same options as &quot;compile&quot; in B::Concise, e.g. &quot;-basic&quot; or &quot;-exec&quot; to determine the dump order, &quot;-debug&quot;, &quot;-concise&quot; and &quot;-terse&quot; to determine the formatting, etc.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Devel-REPL&gt; (or bug-Devel-REPL@rt.cpan.org &lt;mailto:bug-Devel-REPL@rt.cpan.org&gt;).</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#devel&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#devel-repl&gt;.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Matt S Trout - mst (at) shadowcatsystems.co.uk (&lt;http://www.shadowcatsystems.co.uk/&gt;).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
