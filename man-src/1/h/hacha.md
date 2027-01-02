---
title: "hacha(1)"
name: "hacha"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hacha/"
description: "hacha – Chop hevea output files"
---

<p>hacha – Chop hevea output files</p> <h2>SYNOPSIS</h2>
<pre><code>hacha [options] &lt;htmlfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>hacha</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p><b>Hacha</b> is a program that cuts an html file produced with <b>hevea</b> into several html files.</p>
 <h2>OPTIONS</h2> <h3>General Options</h3>
<dl> 
<dt><b>-help</b>,<b>--help</b></dt> 
<dd> <p>Print a summary of the usage of hacha.</p> </dd> 
<dt><b>-version</b></dt> 
<dd>Show the current version of hacha and exit.</dd> 
<dt><b>-v,</b></dt> 
<dd>Verbose flag</dd> 
<dt><b>-rsz</b></dt> 
<dd>Size of leaves in rope implementation. The default is 1024. Ropes are a datastructure internally used by hevea to represent large pieces of text.  </dd>
</dl> <h3>Options directing the flow of output</h3>
<dl> 
<dt><b>-o filename</b></dt> 
<dd>make hacha output go into file <i>filename</i> (defaults to index.html)</dd> 
<dt><b>-hrf</b></dt> 
<dd>Output a base.hrf file, showing in which output files are the anchors from the input file gone. The format of this summary is one ``<i>anchor</i>\t<i>file</i>'' line per anchor. This information may be needed by other tools.  </dd>
</dl> <h3>Options controlling aspects of the HTML code</h3>
<dl> 
<dt><b>-tocbis</b></dt> 
<dd>Duplicate table of contents at the beginning of files.</dd> 
<dt><b>-tocter</b></dt> 
<dd>Insert most of table of contents at the beginning of files.</dd> 
<dt><b>-nolinks</b></dt> 
<dd>Do not insert Previous/Up/Next links in generated pages.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>hevea</b>(1)</p>
<p>The HeVeA documentation can be found on the HeVeA home page <i> http://hevea.inria.fr</i>. On a Debian system it can also be accessed at <i>/usr/share/doc/hevea-doc/html</i> or through the Debian help system, provided the package <i>hevea-doc</i> is installed.</p>
 <h2>AUTHOR</h2>
<p><b>Hacha</b> is part of HeVeA, written by Luc Maranget &lt;Luc.Maranget@inria.fr&gt;.</p>
<p>This manual page was compiled by Ralf Treinen &lt;treinen@debian.org&gt; and Georges Mariano &lt;Georges.Mariano@inrets.fr&gt; from the HeVeA documentation for the Debian GNU/Linux system (but may be used by others).</p>
