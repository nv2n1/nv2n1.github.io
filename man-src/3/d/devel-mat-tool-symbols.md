---
title: "Devel::MAT::Tool::Symbols(3)"
name: "devel-mat-tool-symbols"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-tool-symbols/"
description: "\"Devel::MAT::Tool::Symbols\" – display a list of the symbol table"
---

<p>&quot;Devel::MAT::Tool::Symbols&quot; – display a list of the symbol table</p> <h2>DESCRIPTION</h2>
<p>This &quot;Devel::MAT&quot; tool displays a list names from the symbol table.</p> <h2>COMMANDS</h2> <h3>symbols</h3>
<pre>   pmat&gt; symbols strict
   $strict::VERSION
   &amp;strict::all_bits
   &amp;strict::all_explicit_bits
   &amp;strict::bits
   &amp;strict::import
   &amp;strict::unimport
</pre>
<p>Prints a list of every name inside a symbol table hash (&quot;stash&quot;), starting from the one given by name, or the toplevel default stash if none is provided.</p>
<p>Takes the following named options:</p>
<dl> 
<dt>--recurse, -R</dt> 
<dd>Recursively show the inner symbols inside stashes.</dd>
</dl> <h3>packages</h3>
<p>Prints a list of every package name in the symbol table.</p>

<pre>   pmat&gt; packages
   package CORE at STASH(1) at 0x55cde0f74240
   package CORE::GLOBAL at STASH(0) at 0x55cde0f74270
   package Carp at STASH(4) at 0x55cde0fa1508
   ...
</pre>
<p>Takes the following named options:</p>
<dl> 
<dt>--versions, -V</dt> 
<dd>Include the value of the <i>$VERSION</i><i></i> of each package, if relevant.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
