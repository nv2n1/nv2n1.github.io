---
title: "pfstmo_drago03(1)"
name: "pfstmo_drago03"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfstmo_drago03/"
description: "pfstmo_drago03 – Adaptive logarithmic tone mapping operator"
---

<p>pfstmo_drago03 – Adaptive logarithmic tone mapping operator</p> <h2>SYNOPSIS</h2>
<pre><code>pfstmo_drago03 [--bias &lt;val&gt;] [--verbose] [--help]</code></pre><h2>DESCRIPTION</h2>
<p>This command implements adaptive logarithmic tone mapping operator as described in:</p>
<p>Adaptive logarithmic mapping for displaying high contrast scenes. F. Drago, K. Myszkowski, T. Annen, and N. Chiba. In Eurographics 2003.</p>
<p>According to the paper, results of this TMO require gamma correction.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--bias &lt;val&gt;, -b &lt;val&gt;</dt> 
<dd> <p>Bias value within the range 0..1. Default value: 0.85</p> </dd> 
<dt>--verbose</dt> 
<dd> <p>Print additional information during program execution.</p> </dd> 
<dt>--help</dt> 
<dd> <p>Print list of commandline options.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin memorial.hdr | pfstmo_drago03 -b 0.8 | pfsgamma -g 1.7 | pfsout memorial.png</dt> 
<dd> <p>Tone map image, apply gamma correction, and save it in png format.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsgamma</b>(1) <b>pfsin</b>(1) <b>pfsout</b>(1) <b>pfsview</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments on implementation to Grzegorz Krawczyk &lt;krawczyk@mpi-sb.mpg.de&gt;.</p>
