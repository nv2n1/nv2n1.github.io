---
title: "Devel::MAT::Tool::Outrefs(3)"
name: "devel-mat-tool-outrefs"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-tool-outrefs/"
description: "\"Devel::MAT::Tool::Outrefs\" – show SVs referred to by a given SV"
---

<p>&quot;Devel::MAT::Tool::Outrefs&quot; – show SVs referred to by a given SV</p> <h2>DESCRIPTION</h2>
<p>This &quot;Devel::MAT&quot; tool provides a command to list the other SVs that a given SV retains a reference to.</p> <h2>COMANDS</h2> <h3>outrefs</h3>
<pre>   pmat&gt; outrefs defstash
   ...
</pre>
<p>Shows the outgoing references that refer to other SVs.</p>
<p>Takes the following named options:</p>
<dl> 
<dt>--weak</dt> 
<dd>Include weak direct references in the output (by default only strong direct ones will be included).</dd> 
<dt>--all</dt> 
<dd>Include both weak and indirect references in the output.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
