---

title: "guilt-select(1)"
name: "guilt-select"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guilt-select/"
description: "guilt-select – Select guards to apply when pushing patches"
---

<p>guilt-select – Select guards to apply when pushing patches</p> <h2>SYNOPSIS</h2>
<pre><code>guilt select [ -n | --none | -s | --series | [--pop|--reapply] &lt;guards...&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p>Select guards to apply when pushing patches.</p>
<p>Guards are selected without the + or - prefix. Patches are applied in the following way:</p>

<p>•An unguarded patch is always applied.</p>

<p>•A patch with a positive guard is applied <b>only</b> if the guard is selected with &quot;guilt select&quot;.</p>

<p>•A patch with a negative guard is applied <b>unless</b> the guard is selected with &quot;guilt select&quot;.</p> <h2>OPTIONS</h2>
<p>-n|--none</p>
<p>Remove all selected guards</p>
<p>--pop</p>
<p>Pop back to the first guarded patch</p>
<p>--reapply</p>
<p>Pop back to first guarded patch, select a new guard, and push</p>
<p>-s|--series</p>
<p>List all guards listed in the series file</p> <h2>AUTHOR</h2>
<p>Written by Eric Lesh &lt;<b>eclesh@ucla.edu</b>[1]&gt;</p> <h2>DOCUMENTATION</h2>
<p>Documentation by Eric Lesh &lt;<b>eclesh@ucla.edu</b>[1]&gt;</p> <h2>GUILT</h2>
<p>Part of the <b><a href="/docs/linux/man/7-guilt/">guilt</a></b>(7) suite (Generated for Guilt v0.36)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>eclesh@ucla.edu</dd>
</dl>
<p>mailto:eclesh@ucla.edu</p>
