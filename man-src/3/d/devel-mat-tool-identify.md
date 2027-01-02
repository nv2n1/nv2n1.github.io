---
title: "Devel::MAT::Tool::Identify(3)"
name: "devel-mat-tool-identify"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-tool-identify/"
description: "\"Devel::MAT::Tool::Identify\" – identify an SV by its referrers"
---

<p>&quot;Devel::MAT::Tool::Identify&quot; – identify an SV by its referrers</p> <h2>DESCRIPTION</h2>
<p>This &quot;Devel::MAT&quot; tool provides a command to identify an SV by walking up its tree of inrefs, printing useful information that helps to identify what it is by how it can be reached from well-known program roots.</p> <h2>COMMANDS</h2> <h3>identify</h3>
<pre>   pmat&gt; identify 0x1bbf640
   IO() at 0x1bbf640 is:
   └─the io of GLOB(@*I) at 0x1bbf628, which is:
     └─the ARGV GV
</pre>
<p>Prints a tree of the identification of the SV at the given address.</p>
<p>Takes the following named options:</p>
<dl> 
<dt>--depth D, -d D</dt> 
<dd>Limits the output to the given number of steps away from the given initial SV.</dd> 
<dt>--weak</dt> 
<dd>Include weak direct references in the output (by default only strong direct ones will be included).</dd> 
<dt>--all</dt> 
<dd>Include both weak and indirect references in the output.</dd> 
<dt>--no-elide, -n</dt> 
<dd>Don't elide structure in the output. <p>By default, REF()-type SVs will be skipped over, leading to a shorter neater output by removing this usually-unnecessary noise. If this option is not given, elided reference SVs will be notated by adding &quot;(via RV)&quot; to the reference description.</p> <p>Additionally, members of the symbol table will be printed as being root SVs, noting their symbol table name. This avoids additional nesting due to the stashes and globs that make up the symbol table. This can also cause SVs to be recognised as symbol table entries, when without it they might be cut off due to the depth limit.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
