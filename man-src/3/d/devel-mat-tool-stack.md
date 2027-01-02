---
title: "Devel::MAT::Tool::Stack(3)"
name: "devel-mat-tool-stack"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-tool-stack/"
description: "\"Devel::MAT::Tool::Stack\" – display the value stack"
---

<p>&quot;Devel::MAT::Tool::Stack&quot; – display the value stack</p> <h2>DESCRIPTION</h2>
<p>This &quot;Devel::MAT&quot; tool displays the captured state of the value stack, showing the SVs in place there.</p> <h2>COMMANDS</h2> <h3>stack</h3>
<pre>   pmat&gt; stack
   [1]: SCALAR(PV) at 0x55cde0fa0830 = &quot;tiny.pmat&quot;
   [0]: UNDEF at 0x55cde0f71398
</pre>
<p>Prints SVs on the value stack.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
