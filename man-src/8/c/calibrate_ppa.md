---
title: "calibrate_ppa(8)"
name: "calibrate_ppa"
section: "8"
letter: "c"
url: "/docs/linux/man/8-calibrate_ppa/"
description: "calibrate_ppa – pnm2ppa calibration tool"
---

<p>calibrate_ppa – pnm2ppa calibration tool</p> <h2>SYNOPSIS</h2>
<pre><code>calibrate_ppa [options]</code></pre><h2>DESCRIPTION</h2>
<p>Produces various PixMap (PPM) files used for calibrating pnm2ppa.</p>
<dl> 
<dt>This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</dt> 

</dl> <h2>NOTE</h2>
<p>The size of a full-page PixMap is 100MB!!. These PixMaps should be piped directly to pnm2ppa, except in the case of the -g option, where the PixMap should be viewed or printed by other means.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-g, --gamma</b></dt> 
<dd>produce gamma.ppm (10MB, used in color calibration).</dd> 
<dt><b>-h, --help</b></dt> 
<dd>displays this help text.</dd> 
<dt><b>-o &lt;outfile&gt;</b></dt> 
<dd>output to file &lt;outfile&gt;, &quot;-o -&quot; means stdout (default)</dd> 
<dt><b>-p &lt;n&gt;</b></dt> 
<dd>create test pattern number &lt;n&gt;</dd> 
<dt><b>--align</b></dt> 
<dd>pattern 0: align print heads. (default)</dd> 
<dt><b>--test</b></dt> 
<dd>pattern 1: test alignment.</dd> 
<dt><b>--clean</b></dt> 
<dd>pattern 2: clean print head.</dd> 
<dt><b>--center</b></dt> 
<dd>pattern 3: center paper.</dd> 
<dt><b>-s &lt;paper&gt;</b></dt> 
<dd>default papersize (a4, legal, letter = us (default))</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Chad C. Walstrom &lt;chewie@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-pnm2ppa/">pnm2ppa</a></i>(1), <i>magicfilter</i>(8), <i>apsfilter</i>(8)</p>
