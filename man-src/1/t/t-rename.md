---
title: "t.rename(1)"
name: "t-rename"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-rename/"
description: "t.rename – Renames a space time dataset"
---

<p><i></i><b>t.rename</b> - Renames a space time dataset</p> <h2>KEYWORDS</h2>
<p>temporal, map management, rename, time</p> <h2>SYNOPSIS</h2>
<p>t.rename t.rename --help t.rename input=name output=name [type=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the input space time dataset</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the output space time dataset</dd> 
<dt><b>type</b>=<i>name</i></dt> 
<dd>Type of the input space time dataset <br/> Options: <i>strds, stvds, str3ds</i> <br/> Default: <i>strds</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>t.rename</i> module renames space time datasets of different types (STRDS, STVDS, STR3DS) and updates the space time dataset register entries of the registered maps.</p> <h2>NOTES</h2>
<p>Renaming of space time datasets works only for SQLite based temporal databases.</p> <h2>EXAMPLE</h2>
<p>A new vector space time dataset will be created, renamed and in the end removed <br/>
</p>
<pre># Create new and empty STVDS
t.create type=stvds output=toberenamed semantictype=mean \
  title=&quot;Example to rename&quot; \
  description=&quot;This is an example just to show how rename&quot;
t.rename input=toberenamed output=newname type=stvds
t.remove input=newname type=stvds
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>t.create,</i> <i>t.support,</i> <i>t.register</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.rename source code (history)</p>
<p>Latest change: Thursday Dec 18 07:11:47 2025 in commit: cf870a5e49fd2643a55de543467edf5c2e61d640</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
