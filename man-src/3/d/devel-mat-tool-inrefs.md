---
title: "Devel::MAT::Tool::Inrefs(3)"
name: "devel-mat-tool-inrefs"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-tool-inrefs/"
description: "\"Devel::MAT::Tool::Inrefs\" – annotate which SVs are referred to by others"
---

<p>&quot;Devel::MAT::Tool::Inrefs&quot; – annotate which SVs are referred to by others</p> <h2>DESCRIPTION</h2>
<p>This &quot;Devel::MAT&quot; tool annotates each SV with back-references from other SVs that refer to it. It follows the &quot;outrefs&quot; method of every heap SV and annotates the referred SVs with back-references pointing back to the SVs that refer to them.</p> <h2>SV METHODS</h2>
<p>This tool adds the following SV methods.</p> <h3>inrefs</h3>
<pre>   @refs = $sv-&gt;inrefs;
</pre>
<p>Returns a list of Reference objects for each of the SVs that refer to this one. This is formed by the inverse mapping along the SV graph from &quot;outrefs&quot;.</p> <h3>inrefs_strong</h3> <h3>inrefs_weak</h3> <h3>inrefs_direct</h3> <h3>inrefs_indirect</h3> <h3>inrefs_inferred</h3>
<pre>   @refs = $sv-&gt;inrefs_strong;
   @refs = $sv-&gt;inrefs_weak;
   @refs = $sv-&gt;inrefs_direct;
   @refs = $sv-&gt;inrefs_indirect;
   @refs = $sv-&gt;inrefs_inferred;
</pre>
<p>Returns lists of Reference objects filtered by type, analogous to the various &quot;outrefs_*&quot; methods.</p> <h2>COMANDS</h2> <h3>inrefs</h3>
<pre>   pmat&gt; inrefs defstash
   s  the hash  GLOB(%*) at 0x556e47243e40
</pre>
<p>Shows the incoming references that refer to a given SV.</p>
<p>Takes the following named options:</p>
<dl> 
<dt>--weak</dt> 
<dd>Include weak direct references in the output (by default only strong direct ones will be included).</dd> 
<dt>--all</dt> 
<dd>Include both weak and indirect references in the output.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
