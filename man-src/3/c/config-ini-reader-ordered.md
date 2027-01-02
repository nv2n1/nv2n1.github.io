---
title: "Config::INI::Reader::Ordered(3)"
name: "config-ini-reader-ordered"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-ini-reader-ordered/"
description: "Config::INI::Reader::Ordered – .ini-file parser that returns sections in order"
---

<p>Config::INI::Reader::Ordered – .ini-file parser that returns sections in order</p> <h2>VERSION</h2>
<p>version 0.022</p> <h2>SYNOPSIS</h2>
<p>If family.ini contains:</p><pre><code>  admin = rjbs
  [rjbs]
  awesome = yes
  height = 5' 10"
  [mj]
  awesome = totally
  height = 23"</code></pre><p>Then when your program contains:</p><pre><code>  my $array = Config::INI::Reader-&gt;read_file('family.ini');</code></pre><p>$array will contain:</p><pre><code>  [
    [ '_'  =&gt; { admin =&gt; 'rjbs' } ],
    [
      rjbs =&gt; {
        awesome =&gt; 'yes',
        height  =&gt; q{5' 10"},
      }
    ],
    [ 
      mj   =&gt; {
        awesome =&gt; 'totally',
        height  =&gt; '23"',
      }
    ],
  ]</code></pre><h2>DESCRIPTION</h2>
<p>Config::INI::Reader::Ordered is a subclass of Config::INI::Reader which preserves section order. See Config::INI::Reader for all documentation; the only difference is as presented in the &quot;SYNOPSIS&quot;.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Hans Dieter Pearcey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
