---
title: "Devel::REPL::Plugin::DumpHistory(3)"
name: "devel-repl-plugin-dumphistory"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-repl-plugin-dumphistory/"
description: "Devel::REPL::Plugin::DumpHistory – Plugin for Devel::REPL to save or print the history"
---

<p>Devel::REPL::Plugin::DumpHistory – Plugin for Devel::REPL to save or print the history</p> <h2>VERSION</h2>
<p>version 1.003029</p> <h2>SYNOPSIS</h2>
<pre><code>    use Devel::REPL;
    my $repl = Devel::REPL-&gt;new;
    $repl-&gt;load_plugin('LexEnv');
    $repl-&gt;load_plugin('History');
    $repl-&gt;load_plugin('DumpHistory');
    $repl-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Plugin that adds the &quot;:dump&quot; and &quot;:dump file_name&quot; commands to the repl which will print the history to STDOUT or append the history to the file given.</p> <h2>SEE ALSO</h2>
<p>&quot;Devel::REPL&quot;</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Devel-REPL&gt; (or bug-Devel-REPL@rt.cpan.org &lt;mailto:bug-Devel-REPL@rt.cpan.org&gt;).</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#devel&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#devel-repl&gt;.</p> <h2>AUTHOR</h2>
<p>mgrimes, &lt;mgrimes at cpan dot org&lt;gt&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2007 by mgrimes</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.2 or, at your option, any later version of Perl 5 you may have available.</p>
