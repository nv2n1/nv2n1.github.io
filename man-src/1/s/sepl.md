---
title: "sepl(1)"
name: "sepl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sepl/"
description: "\"sepl\" – a Term::ReadLine-based Sepia interactive shell."
---

<p>&quot;sepl&quot; -- a Term::ReadLine-based Sepia interactive shell.</p> <h2>SYNOPSIS</h2>
<pre><code>    $ sepl
    Type ",h" for help, or ",q" to quit.
    main @&gt; substr "hello, japh", 7
    'japh'
    main @&gt;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;sepl&quot; uses Sepia::ReadLine to provide an interactive Perl shell with many of the Sepia features available in Emacs, including completion and all shortcuts. It is not well-tested or frequently used, and should be considered experimental.</p> <h2>SEE ALSO</h2>
<p>Sepia, Term::ReadLine.</p>
<p>Most of &quot;Sepia&quot;'s documentation is installed in Emacs' &quot;info&quot; format. On most systems it can be read from the command-line by typing &quot;&quot;info sepia&quot;&quot;.</p> <h2>AUTHOR</h2>
<p>Sean O'Rourke, &lt;seano@cpan.org&gt;</p>
<p>Bug reports welcome, patches even more welcome.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2011 Sean O'Rourke. All rights reserved, some wrongs reversed. This module is distributed under the same terms as Perl itself.</p>
