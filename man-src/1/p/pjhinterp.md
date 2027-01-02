---
title: "pjHinterp(1)"
name: "pjhinterp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pjhinterp/"
description: "pjHinterp – interpolate helical data in projection space."
---

<p>pjHinterp – interpolate helical data in projection space.</p> <h2>SYNOPSIS</h2>
<pre><code>pjHinterp projfile interpfile [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><i>pjHinterp</i> interpolates the helical data in projfile and writes the results in interpfile.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--field-of-view</b></dt> 
<dd>Field of view (ratio to diameter of phantom square) (default = 1)</dd> 
<dt><b>--trace</b></dt> 
<dd>Trace level to use, one of:</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>No tracing (default)</dd> 
<dt><b>console</b></dt> 
<dd>Trace text level</dd>
</dl> <dl> 
<dt><b>--verbose</b></dt> 
<dd>Verbose mode</dd> 
<dt><b>--debug</b></dt> 
<dd>Debug mode</dd> 
<dt><b>--version</b></dt> 
<dd>Print version</dd> 
<dt><b>--help</b></dt> 
<dd>Print a terse help message  </dd>
</dl> <h2>AUTHORS</h2>
<p>Ian Kay, Ph.D. Kevin Rosenberg, M.D. &lt;kevin@ctsim.org&gt;</p> <h2>HISTORY</h2>
<p>CTSim was begun in 1983 using MS-DOS and an EGA display adapter. In 1999 it was ported to GNU/Linux and later ported to Microsoft Windows.</p> <h2>SEE ALSO</h2>
<p><b>ctsim</b>(1) <b>ctsimtext</b>(1) <b>if1</b>(1) <b>if2</b>(1) <b>ifinfo</b>(1) <b>linogram</b>(1) <b>phm2helix</b>(1) <b>phm2if</b>(1) <b>phm2pj</b>(1) <b>pj2if</b>(1) <b>pjinfo</b>(1) <b>pjrec</b>(1)</p>
