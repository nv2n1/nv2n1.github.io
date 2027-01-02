---
title: "App::Whiff(3)"
name: "app-whiff"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-whiff/"
description: "App::Whiff – find the first executable of a series of alternatives"
---

<p>App::Whiff – find the first executable of a series of alternatives</p> <h2>VERSION</h2>
<p>version 0.008</p> <h2>DESCRIPTION</h2>
<p>This module implements logic used by the <i>whiff</i> command, which takes a number of command names and returns the first one that exists and is executable.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>find_first</h3>
<pre>  my $filename = App::Whiff-&gt;find_first(\@names);
</pre>
<p>Given an arrayref of command names (which should <i>not</i> be anything other than base filename), this method either returns an absolute path to the first of the alternatives found in the path (using File::Which) or false.</p> <h3>run</h3>
<p>This method is called by the <i>whiff</i> program to ... well, run.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Florian Schlichting &lt;fsfs@debian.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Ricardo Signes &lt;rjbs@users.noreply.github.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
