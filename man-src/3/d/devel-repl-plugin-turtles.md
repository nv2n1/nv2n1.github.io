---
title: "Devel::REPL::Plugin::Turtles(3)"
name: "devel-repl-plugin-turtles"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-repl-plugin-turtles/"
description: "Devel::REPL::Plugin::Turtles – Generic command creation using a read hook"
---

<p>Devel::REPL::Plugin::Turtles – Generic command creation using a read hook</p> <h2>VERSION</h2>
<p>version 1.003029</p> <h2>DESCRIPTION</h2>
<p>By default, this plugin allows calling commands using a read hook to detect a default_command_prefix followed by the command name, say MYCMD as an example. The actual routine to call for the command is constructed by looking for subs named 'command_MYCMD' or 'expr_MYCMD' and executing them.</p> <h3>NOTE</h3>
<p>The &quot;default_command_prefix&quot; is &quot;qr/\#/&quot; so care must be taken if other uses for that character are needed (e.g., '#' for the shell escape character in the PDL shell.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Devel-REPL&gt; (or bug-Devel-REPL@rt.cpan.org &lt;mailto:bug-Devel-REPL@rt.cpan.org&gt;).</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#devel&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#devel-repl&gt;.</p> <h2>AUTHOR</h2>
<p>Matt S Trout - mst (at) shadowcatsystems.co.uk (&lt;http://www.shadowcatsystems.co.uk/&gt;)</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Matt S Trout - mst (at) shadowcatsystems.co.uk (&lt;http://www.shadowcatsystems.co.uk/&gt;).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
