---
title: "ExtUtils::MM_AIX(3)"
name: "extutils-mm_aix"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-mm_aix/"
description: "ExtUtils::MM_AIX – AIX specific subclass of ExtUtils::MM_Unix"
---

<p>ExtUtils::MM_AIX – AIX specific subclass of ExtUtils::MM_Unix</p> <h2>SYNOPSIS</h2>
<pre><code>  Don't use this module directly.
  Use ExtUtils::MM and let it choose.</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of ExtUtils::MM_Unix which contains functionality for AIX.</p>
<p>Unless otherwise stated it works just like ExtUtils::MM_Unix.</p> <h3>Overridden methods</h3>
<p><i>dlsyms</i></p>
<p>Define DL_FUNCS and DL_VARS and write the *.exp files.</p>
<p><i>xs_dlsyms_ext</i></p>
<p>On AIX, is &quot;.exp&quot;.</p> <h2>AUTHOR</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt; with code from ExtUtils::MM_Unix</p> <h2>SEE ALSO</h2>
<p>ExtUtils::MakeMaker</p>
