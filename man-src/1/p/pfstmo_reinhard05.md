---
title: "pfstmo_reinhard05(1)"
name: "pfstmo_reinhard05"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfstmo_reinhard05/"
description: "pfstmo_reinhard05 – Photoreceptor based dynamic range reduction"
---

<p>pfstmo_reinhard05 – Photoreceptor based dynamic range reduction</p> <h2>SYNOPSIS</h2>
<pre><code>pfstmo_reinhard05 [--brightness &lt;val&gt;] [--chromatic &lt;val&gt;] [--light &lt;val&gt;] [--verbose] [--help]</code></pre><h2>DESCRIPTION</h2>
<p>This command implements a tone mapping operator as described in:</p>
<p>Dynamic Range Reduction Inspired by Photoreceptor Physiology. E. Reinhard and K. Devlin. In IEEE Transactions on Visualization and Computer Graphics, 2005.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--brightness &lt;val&gt;, -b &lt;val&gt;</dt> 
<dd> <p>Brightness correction (-8..8), parameter 'f' in paper. Default value: 0.0</p> </dd> 
<dt>--chromatic &lt;val&gt;, -c &lt;val&gt;</dt> 
<dd> <p>Amount of chromatic adaptation (von Kries model) (0..1), parameter 'c' in paper. Default value: 0.0</p> </dd> 
<dt>--light &lt;val&gt;, -l &lt;val&gt;</dt> 
<dd> <p>Amount of light adaptation adaptation (0..1), parameter 'l' in paper. Default value: 1.0</p> </dd> 
<dt>--verbose</dt> 
<dd> <p>Print additional information during program execution.</p> </dd> 
<dt>--help</dt> 
<dd> <p>Print list of commandline options.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin memorial.hdr | pfstmo_reinhard05 -s 0.5 | pfsgamma -g 2.2 | pfsout memorial.png</dt> 
<dd> <p>Tone map image and save it in png format.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsgamma</b>(1) <b>pfsin</b>(1) <b>pfsout</b>(1) <b>pfsview</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments on implementation to Grzegorz Krawczyk &lt;krawczyk@mpi-sb.mpg.de&gt;.</p>
