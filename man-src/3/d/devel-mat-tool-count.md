---
title: "Devel::MAT::Tool::Count(3)"
name: "devel-mat-tool-count"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-tool-count/"
description: "\"Devel::MAT::Tool::Count\" – count the various kinds of SV"
---

<p>&quot;Devel::MAT::Tool::Count&quot; – count the various kinds of SV</p> <h2>DESCRIPTION</h2>
<p>This &quot;Devel::MAT&quot; tool counts the different kinds of SV in the heap.</p> <h2>COMMANDS</h2> <h3>count</h3>
<pre>   pmat&gt; count
     Kind       Count (blessed)        Bytes (blessed)
     ARRAY        170         0     15.1 KiB          
     CODE         166         0     20.8 KiB
</pre>
<p>Prints a summary of the count of each type of object.</p>
<p>Takes the following named options:</p>
<dl> 
<dt>--blessed, -b</dt> 
<dd>Additionally classify blessed references per package</dd> 
<dt>--scalars, -S</dt> 
<dd>Additionally classify SCALAR SVs according to which fields they have present</dd> 
<dt>--struct</dt> 
<dd>Use the structural size to sum byte counts</dd> 
<dt>--owned</dt> 
<dd>Use the owned size to sum byte counts</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
