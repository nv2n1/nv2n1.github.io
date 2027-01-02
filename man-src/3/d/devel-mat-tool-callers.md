---
title: "Devel::MAT::Tool::Callers(3)"
name: "devel-mat-tool-callers"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-tool-callers/"
description: "\"Devel::MAT::Tool::Callers\" – display the caller stack"
---

<p>&quot;Devel::MAT::Tool::Callers&quot; – display the caller stack</p> <h2>DESCRIPTION</h2>
<p>This &quot;Devel::MAT&quot; tool displays the captured state of the caller stack, showing which functions have been called, and what their arguments were.</p> <h2>COMMANDS</h2> <h3>callers</h3>
<pre>   pmat&gt; callers
   caller(0): &amp;main::func =&gt; void
     at program.pl line 4
     $_[0]: SCALAR(PV) at 0x55c2bdce2778 = &quot;arguments&quot;
     $_[1]: SCALAR(PV) at 0x55c2bdce2868 = &quot;go&quot;
     $_[2]: SCALAR(PV) at 0x55c2bdce26e8 = &quot;here&quot;
</pre>
<p>Prints details of the caller stack, including arguments to functions.</p>
<p>Takes the following named options:</p>
<dl> 
<dt>--pad, -P</dt> 
<dd>Additionally show the contents of the active PAD at this depth.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
