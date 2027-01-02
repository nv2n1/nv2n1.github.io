---
title: "plotoffsets(1)"
name: "plotoffsets"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plotoffsets/"
description: "plotoffsets – program to plot offset vectors from Doris"
---

<p>plotoffsets – program to plot offset vectors from Doris</p> <h2>SYNOPSIS</h2>
<pre><code>plotoffsets ifile [ linelo hi pixlo hi [ threshold [ slcfile ] ] ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>plotoffsets</b> command.</p>
<p><b>plotoffsets</b> is a program that plots offset vectors from Doris. <br/> Position, correlation, and background image can be plotted.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>ifile</b></dt> 
<dd>Resultfile from Doris (mandatory arg)</dd> 
<dt><b>linelo</b></dt> 
<dd>First azimuth line (default: 1).</dd> 
<dt><b>linehi</b></dt> 
<dd>Last azimuth line (default: 25000).</dd> 
<dt><b>pixlo</b></dt> 
<dd>First range pixel (default: 1).</dd> 
<dt><b>pixhi</b></dt> 
<dd>Last range pixel (default: 4900).</dd> 
<dt><b>threshold</b></dt> 
<dd>Only plot estimated with correlation above threshold (default: 0.4).</dd> 
<dt><b>slcfile</b></dt> 
<dd>Complex raw file. Magnitude is used as background image (format can be complex real4 or short int).</dd>
</dl> <h2>EXAMPLE</h2>
<p>plotoffsets interferogram.out 1 25000 1 4900 0.4 slcfile.raw</p> <h2>SEE ALSO</h2>
<p><b>doris</b>(1), <b>run</b>(1), <b>plotcpm</b>(1). <br/> The <i>DORIS User Manual</i>, available in /usr/share/doc/doris-doc.</p> <h2>KNOWN BUGS</h2>
<p>plotoffsets may depend on gawk or nawk and not work with std awk.</p> <h2>AUTHOR</h2>
<p>plotoffsets was written by Bert Kampes, (c) 1999-2001.</p>
<p>This manual page was written by Antonio Valentino &lt;antonio.valentino@tiscali.it&gt;, for the Debian project (and may be used by others).</p>
