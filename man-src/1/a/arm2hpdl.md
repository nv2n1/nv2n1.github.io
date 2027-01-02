---
title: "arm2hpdl(1)"
name: "arm2hpdl"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arm2hpdl/"
description: "arm2hpdl – Add HP download header/trailer to an ARM ELF binary."
---

<p>arm2hpdl – Add HP download header/trailer to an ARM ELF binary.</p> <h2>SYNOPSIS</h2>
<pre><code>arm2hpdl [options] arm-binary.img &gt; hpdl.dl</code></pre><h2>DESCRIPTION</h2>
<p><b>arm2hpdl</b> adds an HP download header/trailer to an ARM ELF binary. If the file already has an HP header, just copy it to stdout.</p> <h2>COMMAND LINE OPTIONS</h2>
<p>These are the options that can appear on the command line.</p>
<dl> 
<dt><b>-D </b><i>level</i></dt> 
<dd>Set Debug level [0].  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Add an HPDL header to a HP LaserJet 1005.</p>

<pre>$ arm2hpdl sihp1005.img &gt; sihp1005.dl
</pre>
 <h2>FILES</h2>
<p><b>/usr/bin/arm2hpdl,</b> <b>/var/lib/foo2zjs/firmware/*</b></p> <h2>SEE ALSO</h2>
<p><b>foo2zjs</b>(1)</p> <h2>AUTHOR</h2>
<p>Rick Richardson &lt;rick.richardson@comcast.net&gt; <br/> http://foo2zjs.rkkda.com/</p>
