---
title: "Devel::REPL::Plugin::LexEnv(3)"
name: "devel-repl-plugin-lexenv"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-repl-plugin-lexenv/"
description: "Devel::REPL::Plugin::LexEnv – Provide a lexical environment for the REPL"
---

<p>Devel::REPL::Plugin::LexEnv – Provide a lexical environment for the REPL</p> <h2>VERSION</h2>
<p>version 1.003029</p> <h2>SYNOPSIS</h2>
<pre><code> # in your re.pl file:
 use Devel::REPL;
 my $repl = Devel::REPL-&gt;new;
 $repl-&gt;load_plugin('LexEnv');
 $repl-&gt;lexical_environment-&gt;do(&lt;&lt;'CODEZ');
 use FindBin;
 use lib "$FindBin::Bin/../lib";
 use MyApp::Schema;
 my $s = MyApp::Schema-&gt;connect('dbi:Pg:dbname=foo','broseph','elided');
 CODEZ
 $repl-&gt;run;
 # after you run re.pl:
 $ warn $s-&gt;resultset('User')-&gt;first-&gt;first_name # &lt;-- note that $s works</code></pre><h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Devel-REPL&gt; (or bug-Devel-REPL@rt.cpan.org &lt;mailto:bug-Devel-REPL@rt.cpan.org&gt;).</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#devel&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#devel-repl&gt;.</p> <h2>AUTHOR</h2>
<p>Matt S Trout - mst (at) shadowcatsystems.co.uk (&lt;http://www.shadowcatsystems.co.uk/&gt;)</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Matt S Trout - mst (at) shadowcatsystems.co.uk (&lt;http://www.shadowcatsystems.co.uk/&gt;).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
