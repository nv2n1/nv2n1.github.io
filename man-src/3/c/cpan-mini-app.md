---
title: "CPAN::Mini::App(3)"
name: "cpan-mini-app"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-mini-app/"
description: "CPAN::Mini::App – the guts of the minicpan command"
---

<p>CPAN::Mini::App – the guts of the minicpan command</p> <h2>VERSION</h2>
<p>version 1.111017</p> <h2>SYNOPSIS</h2>
<pre><code>  #!/usr/bin/perl
  use CPAN::Mini::App;
  CPAN::Mini::App-&gt;run;</code></pre><h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>run</h3>
<p>This method is called by <i>minicpan</i> to do all the work. Don't rely on what it does just yet.</p> <h2>SEE ALSO</h2>
<p>Randal Schwartz's original article, which can be found here:</p>

<pre>  http://www.stonehenge.com/merlyn/LinuxMag/col42.html
</pre> <h2>AUTHORS</h2>
<ul> <li>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</li> <li>Randal Schwartz &lt;merlyn@stonehenge.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
