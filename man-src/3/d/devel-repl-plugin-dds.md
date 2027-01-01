---
title: "Devel::REPL::Plugin::DDS(3)"
name: "devel-repl-plugin-dds"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-repl-plugin-dds/"
description: "Devel::REPL::Plugin::DDS – Format results with Data::Dump::Streamer"
---

<p>Devel::REPL::Plugin::DDS – Format results with Data::Dump::Streamer</p> <h2>VERSION</h2>
<p>version 1.003029</p> <h2>SYNOPSIS</h2>
<pre><code> # in your re.pl file:
 use Devel::REPL;
 my $repl = Devel::REPL-&gt;new;
 $repl-&gt;load_plugin('DDS');
 $repl-&gt;run;
 # after you run re.pl:
 $ map $_*2, ( 1,2,3 )
 $ARRAY1 = [
             2,
             4,
             6
           ];
 $</code></pre><h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Devel-REPL&gt; (or bug-Devel-REPL@rt.cpan.org &lt;mailto:bug-Devel-REPL@rt.cpan.org&gt;).</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#devel&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#devel-repl&gt;.</p> <h2>AUTHOR</h2>
<p>Matt S Trout - mst (at) shadowcatsystems.co.uk (&lt;http://www.shadowcatsystems.co.uk/&gt;)</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Matt S Trout - mst (at) shadowcatsystems.co.uk (&lt;http://www.shadowcatsystems.co.uk/&gt;).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
