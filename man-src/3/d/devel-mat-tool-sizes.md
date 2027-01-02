---
title: "Devel::MAT::Tool::Sizes(3)"
name: "devel-mat-tool-sizes"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-tool-sizes/"
description: "\"Devel::MAT::Tool::Sizes\" – calculate sizes of SV structures"
---

<p>&quot;Devel::MAT::Tool::Sizes&quot; – calculate sizes of SV structures</p> <h2>DESCRIPTION</h2>
<p>This &quot;Devel::MAT&quot; tool calculates the sizes of the structures around SVs. The individual size of each individual SV is given by the &quot;size&quot; method, though in several cases SVs can be considered to be part of larger structures of a combined aggregate size. This tool calculates those sizes and adds them to the UI.</p>
<p>The structural size is calculated from the basic size of the SV, added to which for various types is:</p>
<dl> 
<dt>ARRAY</dt> 
<dd>Arrays add the basic size of every non-mortal element SV.</dd> 
<dt>HASH</dt> 
<dd>Hashes add the basic size of every non-mortal value SV.</dd> 
<dt>CODE</dt> 
<dd>Codes add the basic size of their padlist and constant value, and all their padnames, pads, constants and globrefs.</dd>
</dl>
<p>The owned size is calculated by starting at the given SV and accumulating the set of every strong outref whose refcount is 1. This is the set of all SVs the original directly owns.</p> <h2>SV METHODS</h2>
<p>This tool adds the following SV methods.</p> <h3>structure_set</h3>
<pre>   @svs = $sv-&gt;structure_set;
</pre>
<p>Returns the total set of the SV's structure.</p> <h3>structure_size</h3>
<pre>   $size = $sv-&gt;structure_size;
</pre>
<p>Returns the size, in bytes, of the structure that the SV contains.</p> <h3>owned_set</h3>
<pre>   @svs = $sv-&gt;owned_set;
</pre>
<p>Returns the set of every SV owned by the given one.</p> <h3>owned_size</h3>
<pre>   $size = $sv-&gt;owned_size;
</pre>
<p>Returns the total size, in bytes, of the SVs owned by the given one.</p> <h2>COMMANDS</h2> <h3>size</h3>
<p>Prints the sizes of a given SV</p>

<pre>   pmat&gt; size defstash
   STASH(61) at 0x556e47243e10=defstash consumes:
     2.1 KiB directly
     11.2 KiB structurally
     54.2 KiB including owned referrants
</pre> <h3>largest</h3>
<pre>   pmat&gt; largest -owned
   STASH(61) at 0x55e4317dfe10: 54.2 KiB: of which
    |   GLOB(%*) at 0x55e43180be60: 16.9 KiB: of which
    |    |   STASH(40) at 0x55e43180bdd0: 16.7 KiB
    |    |   GLOB(&amp;*) at 0x55e4318ad330: 2.8 KiB
    |    |   others: 15.0 KiB
    |   GLOB(%*) at 0x55e4317fdf28: 4.1 KiB: of which
    |    |   STASH(34) at 0x55e4317fdf40: 4.0 KiB bytes
   ...
</pre>
<p>Finds and prints the largest SVs by size. The 5 largest SVs are shown.</p>
<p>If counting sizes in a way that includes referred SVs, a tree is printed showing the 3 largest SVs within these, and of those the 2 largest referred SVs again. This should help identify large memory occupiers.</p>
<p>Takes the following named options:</p>
<dl> 
<dt>--struct</dt> 
<dd>Count SVs using the structural size.</dd> 
<dt>--owned</dt> 
<dd>Count SVs using the owned size.</dd>
</dl>
<p>By default, only the individual SV size is counted.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
