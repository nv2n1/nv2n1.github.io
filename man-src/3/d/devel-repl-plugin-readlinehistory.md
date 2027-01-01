---
title: "Devel::REPL::Plugin::ReadLineHistory(3)"
name: "devel-repl-plugin-readlinehistory"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-repl-plugin-readlinehistory/"
description: "Devel::REPL::Plugin::ReadLineHistory – Integrate history with the facilities provided by Term::ReadLine"
---

<p>Devel::REPL::Plugin::ReadLineHistory – Integrate history with the facilities provided by Term::ReadLine</p> <h2>VERSION</h2>
<p>version 1.003029</p> <h2>DESCRIPTION</h2>
<p>This plugin enables loading and saving command line history from a file as well has history expansion of previous commands using the !-syntax a la bash.</p>
<p>By default, history expansion is enabled with this plugin when using Term::ReadLine::Gnu. That means that &quot;loose&quot; '!' characters will be treated as history events which may not be what you wish.</p>
<p>To avoid this, you need to quote the '!' with '\':</p>

<pre>  my $var = &quot;foo\!&quot;;
</pre>
<p>or place the arguments in single quotes---but enable the &quot;Term::ReadLine&quot; attribute &quot;history_quotes_inhibit_expansion&quot;:</p>

<pre>  $_REPL-&gt;term-&gt;Attribs-&gt;{history_quotes_inhibit_expansion} = 1;
  my $var = 'foo!';
</pre>
<p>and to disable history expansion from GNU readline/history do</p>

<pre>  $_REPL-&gt;term-&gt;Attribs-&gt;{do_expand} = 0;
</pre> <h2>CONFLICTS</h2>
<p>Note that Term::ReadLine::Perl does not support a history expansion method. In that case, you may wish to use the Devel::REPL History plugin which provides similar functions. Work is underway to make use of either History or ReadLineHistory&gt; consistent for expansion with either the Term::ReadLine::Gnu support or Term::ReadLine::Perl.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Devel-REPL&gt; (or bug-Devel-REPL@rt.cpan.org &lt;mailto:bug-Devel-REPL@rt.cpan.org&gt;).</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#devel&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#devel-repl&gt;.</p> <h2>AUTHOR</h2>
<p>Matt S Trout - mst (at) shadowcatsystems.co.uk (&lt;http://www.shadowcatsystems.co.uk/&gt;)</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Matt S Trout - mst (at) shadowcatsystems.co.uk (&lt;http://www.shadowcatsystems.co.uk/&gt;).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
