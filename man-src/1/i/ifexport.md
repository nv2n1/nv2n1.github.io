---
title: "ifexport(1)"
name: "ifexport"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ifexport/"
description: "ifexport – IF (Image File) to Image"
---

<p><code>ifexport</code> – IF (Image File) to Image</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ifexport iffile outfile [OPTIONS]</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ifexport</code> converts an 2D IF file to a viewable image file.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>--format</code> <var>format-name</var></dt> 
<dd>Choose output image format</dd> 
<dt><code>--center</code> <var>center-mode</var></dt> 
<dd>Choose center of window (default is mode)</dd> 
<dt><code>--auto</code> <var>auto-mode</var></dt> 
<dd>Set automatic window mode (default is full)</dd> 
<dt><code>--scaling</code> <var>multiple</var></dt> 
<dd>Set scaling factor for output image (default is 1)</dd> 
<dt><code>--min</code> <var>minimum</var></dt> 
<dd>Set minimum intensity of window (overrides --auto)</dd> 
<dt><code>--max</code> <var>maximum</var></dt> 
<dd>Set maximum intensity of window (overrides --auto)</dd> 
<dt><code>--stats</code></dt> 
<dd>Print image statistics</dd> 
<dt><code>--labels</code></dt> 
<dd>Print IF labels</dd> 
<dt><code>--debug</code></dt> 
<dd>Set debug mode</dd> 
<dt><code>--verbose</code></dt> 
<dd>Set verbose mode</dd> 
<dt><code>--version</code></dt> 
<dd>Print version</dd> 
<dt><code>--help</code></dt> 
<dd>Print terse help summary</dd>
</dl> <h2>AUTHORS</h2>
<p>Kevin Rosenberg, M.D. &lt;kevin@ctsim.org&gt;</p> <h2>HISTORY</h2>
<p>CTSim was begun in 1983 using MS-DOS and an EGA display adapter. In 1999 it was ported to GNU/Linux and later ported to Microsoft Windows.</p> <h2>SEE ALSO</h2>
<p>ctsim (1), ctsimtext (1), if1 (1), if2 (1), ifinfo (1), linogram (1), phm2helix (1), phm2if (1), phm2pj (1), pj2if (1), pjHinterp (1), pjinfo (1), pjrec (1)</p>
