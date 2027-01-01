---
title: "Devel::REPL::Plugin::Colors(3)"
name: "devel-repl-plugin-colors"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-repl-plugin-colors/"
description: "Devel::REPL::Plugin::Colors – Add color to return values, warnings, and errors"
---

<p>Devel::REPL::Plugin::Colors – Add color to return values, warnings, and errors</p> <h2>VERSION</h2>
<p>version 1.003029</p> <h2>SYNOPSIS</h2>
<pre><code>    use Devel::REPL;
    my $repl = Devel::REPL-&gt;new;
    $repl-&gt;load_plugin('LexEnv');
    $repl-&gt;load_plugin('History');
    $repl-&gt;load_plugin('Colors');
    $repl-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Colors are very pretty.</p>
<p>This plugin causes certain prints, warns, and errors to be colored. Generally the return value(s) of each line will be colored green (you can override this by setting &quot;$_REPL-&gt;normal_color&quot; in your rcfile). Warnings and compile/runtime errors will be colored with &quot;$_REPL-&gt;error_color&quot;. This plugin uses Term::ANSIColor, so consult that module for valid colors. The defaults are actually 'green' and 'bold red'.</p> <h2>SEE ALSO</h2>
<p>&quot;Devel::REPL&quot;</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Devel-REPL&gt; (or bug-Devel-REPL@rt.cpan.org &lt;mailto:bug-Devel-REPL@rt.cpan.org&gt;).</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#devel&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#devel-repl&gt;.</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &quot;&lt;sartak at gmail dot com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2007 by Shawn M Moore</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
