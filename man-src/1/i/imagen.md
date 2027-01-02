---
title: "imagen(1)"
name: "imagen"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imagen/"
description: "image – Translate LaTeX documents to GIF images."
---

<p>image – Translate LaTeX documents to GIF images.</p> <h2>SYNOPSIS</h2>
<pre><code>imagen &lt;base&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>imagen</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p><b>imagen</b> is a simple shell script that translates a LaTeX document into many images. Please consult the hevea manual for explanation how to use <i>imagen</i> in conjunction with hevea.</p>
 <h2>OPTIONS</h2>
<p>A summary of options are included below.</p>
<dl> 
<dt><b>-png</b></dt> 
<dd>Produce images in the png format. This is the default.</dd> 
<dt><b>-gif</b></dt> 
<dd>Produce images in gif format instead of png.</dd> 
<dt><b>-pnm</b></dt> 
<dd>Produce images in pnm format instead of png.</dd> 
<dt><b>-mag nnnn,</b></dt> 
<dd>Change the enlarging ratio that is applied while translating DVI into Postscript. More precisely, dvips is run with <i>-xnnnn</i> option. Default value for this ration is 1414, this means that, by default, imagen magnifies LaTeX output by a factor of 1.414.</dd> 
<dt><b>-t arg</b></dt> 
<dd>Pass option <i>-t arg</i> to dvips. For instance, using <i>-t</i> <i>a3</i> may help when images are truncated on the right.</dd> 
<dt><b>-pdf</b></dt> 
<dd>Have imagen call pdflatex instead of latex</dd> 
<dt><b>-extra command,</b></dt> 
<dd>Insert <i>command</i> as an additional stage in imagen ppm to png/gif production chain. <i>command</i> is a Unix filter that expects a ppm image in its standard input and outputs a ppm image on its standard output. A sensible choice for command is one command from the netpbm package or several such commands piped together.</dd> 
<dt><b>-quant number</b></dt> 
<dd>Add an extra color quantization step in imagen ppm image production chain, where <i>number</i> is the maximal number of colors in the produced images. This option may be needed in response of a failure in the image production chain. It can also help in limiting image files size.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>hevea</b>(1), <b><a href="/docs/linux/man/1-latex/">latex</a></b>(1), <b><a href="/docs/linux/man/1-gs/">gs</a></b>(1), <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1), <b>ppmtopng</b>(1), <b><a href="/docs/linux/man/1-ppmtogif/">ppmtogif</a></b>(1)</p>
<p>The HeVeA documentation can be found on the HeVeA home page <i> http://hevea.inria.fr</i>. On a Debian system it can also be accessed at <i>/usr/share/doc/hevea-doc/html</i>, provided the package <i>hevea-doc</i> (from the non-free section) is installed.</p>
 <h2>AUTHOR</h2>
<p><b>Imagen</b> is part of HeVeA, written by Luc Maranget &lt;Luc.Maranget@inria.fr&gt;.</p>
<p>This manual page was compiled by Ralf Treinen &lt;treinen@debian.org&gt; from the HeVeA documentation for the Debian GNU/Linux system (but may be used by others).</p>
