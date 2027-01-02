---
title: "pirl(1)"
name: "pirl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pirl/"
description: "pirl – A read-eval-print loop in Perl (see Shell::Perl)"
---

<p>pirl – A read-eval-print loop in Perl (see Shell::Perl)</p> <h2>SYNOPSIS</h2>
<pre><code>    pirl
    pirl --noornaments
    pirl --version
    pirl -v
    pirl -I dir
    pirl -Idir1 -Idir2</code></pre><h2>EXAMPLE SESSION</h2>
<pre>    $ pirl
    Welcome to the Perl shell. Type ':help' for more information
    pirl @&gt; 1+1
    2
    pirl @&gt; use YAML qw(Load Dump);
    ()
    pirl @&gt; $data = Load(&quot;--- { a: 1, b: [ 1, 2, 3] }\n&quot;);
    { a =&gt; 1, b =&gt; [1, 2, 3] }
    pirl @&gt; $var = 'a 1 2 3'; $var =~ /(\w+) (\d+) (\d+)/
    (&quot;a&quot;, 1, 2)
    pirl @&gt; :q
</pre> <h2>DESCRIPTION</h2>
<p>This script is the command-line interface to &quot;Shell::Perl&quot; which does it all.</p>
<p>By now, read the fine details at &quot;Shell::Perl&quot; documentation.</p> <h2>OPTIONS</h2>
<pre>    -I dir - add the given directory to @INC
    --ornaments - turn on terminal ornaments (default)
    --noornaments - turn off terminal organments
    --version, -v - prints version info and exits with 0
</pre> <h2>SEE ALSO</h2>
<p>See Shell::Perl for more documentation.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2007–2011 by Adriano R. Ferreira</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
