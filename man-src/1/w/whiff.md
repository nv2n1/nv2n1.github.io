---
title: "whiff(1)"
name: "whiff"
section: "1"
letter: "w"
url: "/docs/linux/man/1-whiff/"
description: "whiff – like which, but finds the first of all the given alternatives"
---

<p>whiff – like which, but finds the first of all the given alternatives</p> <h2>VERSION</h2>
<p>version 0.008</p> <h2>DESCRIPTION</h2>
<p><i>which</i> is a useful utility, found on most unix systems. It gives you the absolute path for the first occurrence of a program in your path. Unfortunately, it does two stupid things: first, if it can't find one, it prints an error message to stdout; secondly, if you give it multiple arguments, it assumes you want one line per argument, each like calling which individually.</p>
<p><i>whiff</i> assumes that all the arguments form a best-first list of alternatives, and only prints the path to the first alternative found in the path. If none is found, it prints an error (to stderr!) and exits with an error code.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>USAGE</h2>
<pre> whiff &lt;command ... &gt;
</pre> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
