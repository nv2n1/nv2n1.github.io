---
title: "gmx-make_ndx(1)"
name: "gmx-make_ndx"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-make_ndx/"
description: "gmx-make_ndx – Make index files"
---

<p>gmx-make_ndx – Make index files</p> <h2>SYNOPSIS</h2>
<pre><code>gmx make_ndx [-f [&lt;.gro/.g96/...&gt;]] [-n [&lt;.ndx&gt; [...]]] [-o [&lt;.ndx&gt;]]
             [-natoms &lt;int&gt;] [-[no]twin]</code></pre><h2>DESCRIPTION</h2>
<p>Index groups are necessary for almost every GROMACS program. All these programs can generate default index groups. You ONLY have to use <b>gmx make_ndx</b> when you need SPECIAL index groups. There is a default index group for the whole system, 9 default index groups for proteins, and a default index group is generated for every other residue name.</p>
<p>When no index file is supplied, also <b>gmx make_ndx</b> will generate the default groups. With the index editor you can select on atom, residue and chain names and numbers. When a run input file is supplied you can also select on atom type. You can use boolean operations, you can split groups into chains, residues or atoms. You can delete and rename groups. Type 'h' in the editor for more details.</p>
<p>The atom numbering in the editor and the index file starts at 1.</p>
<p>The <b>-twin</b> switch duplicates all index groups with an offset of <b>-natoms</b>, which is useful for Computational Electrophysiology double-layer membrane setups.</p>
<p>See also <i>gmx select</i> <b>-on</b>, which provides an alternative way for constructing index groups. It covers nearly all of <b>gmx make_ndx</b> functionality, and in many cases much more.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.gro/.g96/...&gt;] (conf.gro) (Optional)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp <i>tpr</i></dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt; [...]] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.ndx&gt;] (index.ndx)</b></dt> 
<dd>Index file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-natoms</b> &lt;int&gt; (0)</b></dt> 
<dd>set number of atoms (default: read from coordinate or index file)</dd> 
<dt><b><b>-[no]twin</b> (no)</b></dt> 
<dd>Duplicate all index groups with an offset of -natoms</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>
