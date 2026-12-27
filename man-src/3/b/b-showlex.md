---
title: "B::Showlex(3)"
name: "b-showlex"
section: "3"
letter: "b"
url: "/docs/linux/man/3-b-showlex/"
description: "B::Showlex – Show lexical variables used in functions or files"
---

<p>B::Showlex – Show lexical variables used in functions or files</p> <h2>SYNOPSIS</h2>
<pre><code>        perl -MO=Showlex[,-OPTIONS][,SUBROUTINE] foo.pl</code></pre><h2>DESCRIPTION</h2>
<p>When a comma-separated list of subroutine names is given as options, Showlex prints the lexical variables used in those subroutines. Otherwise, it prints the file-scope lexicals in the file.</p> <h2>EXAMPLES</h2>
<p>Traditional form:</p>

<pre> $ perl -MO=Showlex -e 'my ($i,$j,$k)=(1,&quot;foo&quot;)'
 Pad of lexical names for comppadlist has 4 entries
 0: (0x8caea4) undef
 1: (0x9db0fb0) $i
 2: (0x9db0f38) $j
 3: (0x9db0f50) $k
 Pad of lexical values for comppadlist has 5 entries
 0: SPECIAL #1 &amp;PL_sv_undef
 1: NULL (0x9da4234)
 2: NULL (0x9db0f2c)
 3: NULL (0x9db0f44)
 4: NULL (0x9da4264)
 -e syntax OK
</pre>
<p>New-style form:</p>

<pre> $ perl -MO=Showlex,-newlex -e 'my ($i,$j,$k)=(1,&quot;foo&quot;)'
 main Pad has 4 entries
 0: (0x8caea4) undef
 1: (0xa0c4fb8) &quot;$i&quot; = NULL (0xa0b8234)
 2: (0xa0c4f40) &quot;$j&quot; = NULL (0xa0c4f34)
 3: (0xa0c4f58) &quot;$k&quot; = NULL (0xa0c4f4c)
 -e syntax OK
</pre>
<p>New form, no specials, outside O framework:</p>

<pre> $ perl -MB::Showlex -e \
    'my ($i,$j,$k)=(1,&quot;foo&quot;); B::Showlex::compile(-newlex,-nosp)-&gt;()'
 main Pad has 4 entries
 1: (0x998ffb0) &quot;$i&quot; = IV (0x9983234) 1
 2: (0x998ff68) &quot;$j&quot; = PV (0x998ff5c) &quot;foo&quot;
 3: (0x998ff80) &quot;$k&quot; = NULL (0x998ff74)
</pre>
<p>Note that this example shows the values of the lexicals, whereas the other examples did not (as they're compile-time only).</p> <h3>OPTIONS</h3>
<p>The &quot;-newlex&quot; option produces a more readable &quot;name =&gt; value&quot; format, and is shown in the second example above.</p>
<p>The &quot;-nosp&quot; option eliminates reporting of SPECIALs, such as &quot;0: SPECIAL #1 &amp;PL_sv_undef&quot; above. Reporting of SPECIALs can sometimes overwhelm your declared lexicals.</p> <h2>SEE ALSO</h2>
<p>B::Showlex can also be used outside of the O framework, as in the third example. See B::Concise for a fuller explanation of reasons.</p> <h2>TODO</h2>
<p>Some of the reported info, such as hex addresses, is not particularly valuable. Other information would be more useful for the typical programmer, such as line-numbers, pad-slot reuses, etc.. Given this, -newlex is not a particularly good flag-name.</p> <h2>AUTHOR</h2>
<p>Malcolm Beattie, &quot;mbeattie@sable.ox.ac.uk&quot;</p>
