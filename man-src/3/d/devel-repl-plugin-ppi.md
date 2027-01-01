---
title: "Devel::REPL::Plugin::PPI(3)"
name: "devel-repl-plugin-ppi"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-repl-plugin-ppi/"
description: "Devel::REPL::Plugin::PPI – PPI dumping of Perl code"
---

<p>Devel::REPL::Plugin::PPI – PPI dumping of Perl code</p> <h2>VERSION</h2>
<p>version 1.003029</p> <h2>SYNOPSIS</h2>
<pre><code>  repl&gt; #ppi Devel::REPL
  PPI::Document
    PPI::Statement
      PPI::Token::Word    'Devel::REPL'
  repl&gt; #ppi {
  &gt; warn $];
  &gt; }
  PPI::Document
    PPI::Statement::Compound
      PPI::Structure::Block       { ... }
        PPI::Token::Whitespace    '\n'
        PPI::Statement
          PPI::Token::Word        'warn'
          PPI::Token::Whitespace          ' '
          PPI::Token::Magic       '$]'
          PPI::Token::Structure   ';'
        PPI::Token::Whitespace    '\n'</code></pre><h2>DESCRIPTION</h2>
<p>This plugin provides a &quot;ppi&quot; command that uses PPI::Dumper to dump PPI-parsed Perl documents.</p>
<p>The code is not actually executed, which means that when used with Deve::REPL::Plugin::OutputCache there is no new value in &quot;_&quot;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Devel-REPL&gt; (or bug-Devel-REPL@rt.cpan.org &lt;mailto:bug-Devel-REPL@rt.cpan.org&gt;).</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#devel&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#devel-repl&gt;.</p> <h2>AUTHOR</h2>
<p>Shawn M Moore &lt;sartak@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Matt S Trout - mst (at) shadowcatsystems.co.uk (&lt;http://www.shadowcatsystems.co.uk/&gt;).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
