---
title: "pfstmo_ferradans11(1)"
name: "pfstmo_ferradans11"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfstmo_ferradans11/"
description: "pfstmo_ferradans11 – Tone mapping operator with visual adaptation and local contrast enhancement"
---

<p>pfstmo_ferradans11 – Tone mapping operator with visual adaptation and local contrast enhancement</p> <h2>SYNOPSIS</h2>
<pre><code>pfstmo_ferradans11 [--rho-r &lt;val&gt;] [--inv_alpha-a &lt;val&gt;] [--help]</code></pre><h2>DESCRIPTION</h2>
<p>This command implements a tone mapping operator as described in:</p>
<dl> 
 
<dd>S. Ferradans, M. Bertalmio, E. Provenzi and V. Caselles</dd> 
 
<dd>An analysis of visual adaptation and contrast perception for tone mapping.</dd> 
 
<dd>In: Trans. on Pattern Analysis and Machine Intelligence, 2011.</dd>
</dl>
<p>Note that this operator does NOT require gamma correction. See the example below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--rho-r</b> &lt;val&gt;, <b>-r</b> &lt;val&gt;</dt> 
<dd>Controls over all lightness(related to the adaptation level), the greater the value the brighter the final image. Default value: -4</dd> 
<dt><b>--inv_alpha-a</b> &lt;val&gt;, <b>-a</b>&lt;val&gt;</dt> 
<dd>Controls the level of detail, the higher the value the bigger the level of detail enhancement. Default value: 0.1</dd> 
<dt><b>--verbose</b></dt> 
<dd>Print additional information during program execution.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Print list of commandline options.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin Tree.pfm | pfstmo_ferradans11 --rho -3 --inv_alpha 10 | pfsout tree.png</dt> 
<dd>Tone map image and save it in png format.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsgamma</b>(1) <b>pfsin</b>(1) <b>pfsout</b>(1) <b>pfsview</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments to the pfstools discussion group (http://groups.google.com/group/pfstools).</p>
