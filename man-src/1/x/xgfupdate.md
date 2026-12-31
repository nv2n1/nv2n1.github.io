---

title: "xgfupdate(1)"
name: "xgfupdate"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xgfupdate/"
description: "xgfupdate – updates an Xgridfit program file to the latest version."
---

<p><b>xgfupdate</b> - updates an Xgridfit program file to the latest version.</p> <h2>SYNOPSIS</h2>
<pre><code>xgfupdate file</code></pre><h2>DESCRIPTION</h2>
<p><b>Xgfupdate</b> is a utility that updates an Xgridfit program file so that it validates against the current xgridfit.rnc schema. <b>Xgfupdate</b> outputs the updated file to stdout. To capture the output in a file, use this syntax:</p>
<p> <br/> $xgfupdate [options] infile &gt; outfile</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Display a help message and exit.</dd> 
<dt>-v 1|2</dt> 
<dd>Choose a mode in which to run Xgfupdate. &quot;1&quot; updates an Xgridfit program so that it will validate against the 2.0 schema. &quot;2&quot; updates an Xgridfit program from version 1.x or 2.0 to version 2.1 by adding the Xgridfit namespace; it also revises XInclude elements to be aware of the Xgridfit namespace.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/xml/xgridfit/util/xgf-update.xsl</i></dt> 
<dd><i>/usr/share/xml/xgridfit/util/xgf-add-namespace.xsl</i> XSLT scripts that do the updating.</dd> 
<dt><i>/usr/share/xml/xgridfit/util/add-blanks.sed</i></dt> 
<dd>A Sed script that does some formatting of the output.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xgridfit/">xgridfit</a></b>(1).</p> <h2>AUTHOR</h2>
<p><b>Xgfupdate</b> was written by Peter Baker &lt;psb6m@virginia.edu&gt;.</p>
<p>This manual page was written by Peter Baker</p>
