---

title: "dvihp(1)"
name: "dvihp"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvihp/"
description: "dvihp – convert a TeX DVI file to Hewlett-Packard PCL"
---

<p>dvihp – convert a TeX DVI file to Hewlett-Packard PCL</p> <h2>SYNOPSIS</h2>
<pre><code>dvihp [options] dvifile[.dvi]</code></pre><h2>DESCRIPTION</h2>
<p><b>dvihp</b> translates the given <i>dvifile</i> to Hewlett-Packard PCL using <b><a href="/docs/linux/man/1-dvicopy/">dvicopy</a></b>(1) then $DVILJ (dvilj4 by default).</p>
<p>In the absence of other options, pipe the PCL to $SPOOL (lpr by default).</p> <h2>OPTIONS</h2>
<p>Options are recognized from dvips where possible:</p>
<dl> 
<dt><b>-A</b></dt> 
<dd>print odd pages</dd> 
<dt><b>-B</b></dt> 
<dd>print even pages</dd> 
<dt><b>-d</b> <i>n</i></dt> 
<dd>set debug bits to <i>n</i> (see documentation)</dd> 
<dt><b>-D</b> <i>n</i></dt> 
<dd>set resolution to <i>n</i></dd> 
<dt><b>-f</b></dt> 
<dd>run as filter</dd> 
<dt><b>-l</b> <i>n</i></dt> 
<dd>don't print pages after <i>n</i></dd> 
<dt><b>-m</b></dt> 
<dd>manual feed</dd> 
<dt><b>-n</b> <i>n</i></dt> 
<dd>print <i>n</i> pages</dd> 
<dt><b>-O</b> <i>a</i>,<i>b</i></dt> 
<dd>set/change paper offset to <i>a</i>,<i>b</i> mm.</dd> 
<dt><b>-o</b> <i>s</i></dt> 
<dd>output to <i>s</i> instead of spooling</dd> 
<dt><b>-p</b> <i>n</i></dt> 
<dd>don't print pages before <i>n</i>.</dd> 
<dt><b>-Ps</b></dt> 
<dd>pass directly to lpr.</dd> 
<dt><b>-v</b></dt> 
<dd>verbose operation.</dd> 
<dt><b>-x</b> <i>n</i></dt> 
<dd>set magnification to <i>n</i>.</dd> 
<dt><b>--help</b></dt> 
<dd>write usage summary.</dd>
</dl>
<p>Other options are passed to the dvilj program.</p> <h2>BUGS</h2>
<p>Email bug reports to tex-k@tug.org.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dvicopy/">dvicopy</a></b>(1), <b><a href="/docs/linux/man/1-dvilj4/">dvilj4</a></b>(1).</p>
