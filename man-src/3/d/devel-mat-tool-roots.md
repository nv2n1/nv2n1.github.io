---
title: "Devel::MAT::Tool::Roots(3)"
name: "devel-mat-tool-roots"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-tool-roots/"
description: "\"Devel::MAT::Tool::Roots\" – display a list of the root SVs"
---

<p>&quot;Devel::MAT::Tool::Roots&quot; – display a list of the root SVs</p> <h2>DESCRIPTION</h2>
<p>This &quot;Devel::MAT&quot; tool displays a list of all the root SVs.</p> <h2>COMMANDS</h2> <h3>roots</h3>
<pre>   pmat&gt; roots
   the *@ GV                           : GLOB($*) at 0x1381ed0/errgv
   the ARGV GV                         : GLOB(@*I) at 0x139f618/argvgv
   ...
</pre>
<p>Prints a list of every root SV in the heap.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
