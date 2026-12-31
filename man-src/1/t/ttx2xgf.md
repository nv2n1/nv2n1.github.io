---

title: "ttx2xgf(1)"
name: "ttx2xgf"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ttx2xgf/"
description: "ttx2xgf – extracts instructions from a TTX file and creates an Xgridfit program."
---

<p><b>ttx2xgf</b> - extracts instructions from a TTX file and creates an Xgridfit program.</p> <h2>SYNOPSIS</h2>
<pre><code>ttx2xgf [options] infile[.ttx] [outfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>ttx2xgf</b> is a utility that extracts instructions (hints) and other information relating to instructions from a TTX file (an XML representation of a TrueType font) and creates a new Xgridfit program.</p>
<p>If <i>infile</i> lacks the <i>.ttx</i> extension, it is assumed. If <i>outfile</i> is not given, output is written to <i>infile.xgf.</i></p> <h2>OPTIONS</h2>
<dl> 
<dt>--config</dt> 
<dd>Path to a configuration file (relative paths are permitted). If this is not given, ttx2xgf will look first for a file <i>config.xml</i> in the current directory, next in the user's Xgridfit configuration directory, and finally in the Xgridfit base directory.</dd> 
<dt>-e</dt> 
<dd>Display diagnostic messages (for debugging).</dd> 
<dt>-E, --elapsed-time</dt> 
<dd>Time the running of this program and display the result.</dd> 
<dt>--processor=libxslt|lxml|xsltproc|saxon-6|saxon-9|xalan-j|xalan-c|4xslt</dt> 
<dd>Select a preferred XSLT processsor; ttx2xgf will use this one if possible.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/xml/xgridfit/util/convert-ttx.xsl</i></dt> 
<dd>An XSLT script that performs the initial conversion.</dd> 
<dt><i>/usr/share/xml/xgridfit/util/convert-asm.sed</i></dt> 
<dd>A Sed script that completes the conversion.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xgridfit/">xgridfit</a></b>(1), <b><a href="/docs/linux/man/1-xgfconfig/">xgfconfig</a></b>(1), <b><a href="/docs/linux/man/1-ttx/">ttx</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>ttx2xgf</b> was written by Peter Baker &lt;psb6m@virginia.edu&gt;.</p>
<p>This manual page was written by Peter Baker</p>
