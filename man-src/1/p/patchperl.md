---
title: "patchperl(1)"
name: "patchperl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-patchperl/"
description: "patchperl – patch a perl source tree"
---

<p>patchperl – patch a perl source tree</p> <h2>VERSION</h2>
<p>version 2.14</p> <h2>SYNOPSIS</h2>
<pre><code>  patchperl</code></pre><h2>COMMAND LINE SWITCHES</h2>
<dl> 
<dt>&quot;--version&quot;</dt> 
<dd>Prints the version of Devel::PatchPerl to STDOUT and exits</dd> 
<dt>&quot;--patchlevel&quot;</dt> 
<dd>Devel::PatchPerl will normally update the &quot;patchlevel.h&quot; file in the perl source tree to indicate that it has applied local patches. This behaviour is negated if it is detected that it is operating in a git repository. To override this and update &quot;patchlevel.h&quot; when in a Git repository use this switch.</dd>
</dl> <h2>AUTHOR</h2>
<p>Chris Williams &lt;chris@bingosnet.co.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Chris Williams and Marcus Holland-Moritz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
