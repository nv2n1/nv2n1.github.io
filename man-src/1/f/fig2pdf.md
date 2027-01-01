---
title: "fig2pdf(1)"
name: "fig2pdf"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fig2pdf/"
description: "fig2ps, fig2eps,fig2pdf – Convert xfig files in ps|pdf, processing all the text marked as special with LaTeX."
---

<p>fig2ps, fig2eps,fig2pdf – Convert xfig files in ps|pdf, processing all the text marked as special with LaTeX.</p>
 <h2>SYNOPSIS</h2>
<p>fig2ps [-h|--help]</p><p>fig2ps [ options ] file1.fig [file2.fig ...]</p><p>fig2pdf [ options ] file1.fig [file2.fig ...]</p><h2>DESCRIPTION</h2>
<p><b>fig2ps</b> converts figures produced by XFig into postscript or PDF, processing the text with LaTeX. It takes advantage of the <i>pstex</i> and <i>pstext_t</i> export formats of <b>fig2dev</b>.</p>
<p><b>fig2ps</b> converts successively all the files given as arguments. It's behaviour is governed by quite a few options. In all the options, the <b>=</b> sign is optional, so that</p>
<p><i>fig2ps --bbox=dvips file.fig</i></p>
<p>and</p>
<p><i>fig2ps --bbox dvips file.fig</i></p>
<p>are equivalent.</p>
 <h2>EXAMPLES</h2>
<p>To convert <i>file.fig</i> to PS:</p>
<p><i>fig2ps file.fig</i></p>
<p>To convert it to PDF:</p>
<p><i>fig2pdf file.fig</i></p>
<p>or</p>
<p><i>fig2ps --pdf file.fig</i></p>

<p>If the XFig file you want to convert to PDF contains included images, you might want to try:</p>
<p><i>fig2pdf --manual-ps2pdf file.fig</i></p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--gv, --nogv</b></dt> 
<dd>If on, <b>fig2ps</b> runs <b>gv</b> on every file just after they are produced. On by default if <b>fig2ps</b> thinks it is talking to a terminal (ie not from a pipe). You might want to switch that off when processing lots of files.  </dd> 
<dt><b>--xpdf</b></dt> 
<dd>Views produced files with <b>xpdf</b> rather than <b>gv.</b> Obviously, that won't be really useful if you are producing PS files, you've been warned.  </dd> 
<dt><b>--viewer<i>=command</i></b></dt> 
<dd>Runs <i>command</i> rather than <b>gv</b> on the produced files.  </dd> 
<dt><b>--keep</b></dt> 
<dd>Tells <b>fig2ps</b> to keep the temporary directory in which temporary files are created. Useful for debugging. If this option is on, <b>fig2ps</b> prints the name of the directory when it has finished its job, so you know where to look.  </dd> 
<dt><b>--packages<i>=pack1,pack2,...</i></b></dt> 
<dd>Sets the package list to be used to <i>pack1,pack2,....</i> Resets any package given by the <b>--add</b> command-line option. For more information about packages, see the section <b>PREAMBLE</b> below.   </dd> 
<dt><b>--add<i>=pack1,pack2,...</i></b></dt> 
<dd>Adds <i>pack1,pack2,...</i> to the existing list of packages. See the section <b>PREAMBLE</b> below. This option is cumulative.  </dd> 
<dt><b>--bbox<i>=dvips|gs|a,b,c,d</i></b></dt> 
<dd>Chooses the method to determine the bounding box of the files. See the section <b>BOUNDING BOX</b> below for more information.  </dd> 
<dt><b>--input<i>=file</i></b></dt> 
<dd>Uses file as a template for the LaTeX file. More information about that can be found in the section <b>PREAMBLE</b> below. This option was written for a private use, though you can of course profit from it. However, most of the times, what you really want is <i>--add=file</i>. <i>file</i> will be looked for using <b>kpsewhich</b>.  </dd> 
<dt><b>--pdf, --nopdf</b></dt> 
<dd>Whether the final output of <b>fig2ps</b> will be PDF or postscript. This option is automatically when called as <b>fig2pdf</b>. Note that in any case, <b>fig2ps</b> has to go through Postscript output to produce a PDF file.  </dd> 
<dt><b>--eps</b></dt> 
<dd>Change the output default extension from <i>.ps</i> to <i>.eps</i>. This is on by default when the program is called as <b>fig2eps</b>. It has no other effects.  </dd> 
<dt><b>--manual-ps2pdf</b></dt> 
<dd>When producing PDF files, <b>fig2ps</b> uses <b>epstopdf</b> to perform the conversion. This may lead to bad quality output with embedded pictures. The use of this option disables PDF production by <b>epstopdf</b> and lets <b>ps2pdf</b> produce the final output PDF (but after tweaking the PS file using <b>epstopdf).</b> In general, this produces much better results.  </dd> 
<dt><b>--ps2pdf-options</b></dt> 
<dd>When <i>--manual-ps2pdf</i> does not produce output of decent quality, you can use this option to manually feed options to <b>ps2pdf.</b> The use of this option implies <i>--manual-ps2pdf.</i>    </dd> 
<dt><b>--keepps</b></dt> 
<dd>When producing a PDF file, asks <b>fig2ps</b> to keep the intermediary Postscript file.  </dd> 
<dt><b>--forcespecial, --noforcespecial</b></dt> 
<dd><b>fig2ps</b> only processes with LaTeX text which is marked as <i>special</i> in the Fig file. When this option is on, all text is treated as if it was marked with the <i>special</i> flag.  </dd> 
<dt><b>--dvips<i>=string</i></b></dt> 
<dd>Passes <i>string</i> as options for <b>dvips</b>.  </dd> 
<dt><b>--fig2dev<i>=string</i></b></dt> 
<dd>Passes <i>string</i> as options for <b>fig2dev</b>.  </dd> 
<dt><b>--preamble<i>=string</i></b></dt> 
<dd>Adds <i>string</i> in the preamble of the LaTeX file generated, just before the <i>\begin{document}</i> stanza. Effects are cumulative.  </dd> 
<dt><b>-V, <b> --version</b></b></dt> 
<dd>Prints the version of <b>fig2ps</b> and exits.   </dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p>Many of the command-line options can be set in either the system-wide (in <i>/etc)</i> or the user configuration file (in the user's home directory). Some more details can be configured in the configuration files. Global configuration is overridden by users' configuration which in turn is overridden by the command line options. Here is a list of the variables you can define:</p>

<dl> 
<dt><b>PACKAGES<i>=pack1,pack2...</i></b></dt> 
<dd>Defines the basic list of packages. See the <b>PREAMBLE</b> section.  </dd> 
<dt><b>ADD<i>=pack1,pack2</i></b></dt> 
<dd>Has the same effect as the <b>--add</b> command-line option. Does not make too much sense in the global configuration file, but you might want to use it in a personal one.  </dd> 
<dt><b>DOC_CLASS<i>=class</i></b></dt> 
<dd>Sets the document class used by LaTeX.  </dd> 
<dt><b>DOC_OPTIONS<i>=Ioptions</i></b></dt> 
<dd>Sets the options for the document class.  </dd> 
<dt><b>FORCE_SPECIAL<i>=0</i>|<i>1</i></b></dt> 
<dd>Sets the default for option <b>--forcespecial.</b>  </dd> 
<dt><b>GV<i>=0</i>|<i>1</i></b></dt> 
<dd>Sets the default for option <b>--gv.</b>  </dd> 
<dt><b>GV<i>=file</i></b></dt> 
<dd>Has the same effect as the <b>--input</b> command-line option.  </dd> 
<dt><b>PREAMBLE<i>=string</i></b></dt> 
<dd>Identical to the <b>--preamble</b> option, with the slight difference that the in configuration files, it is not cumulative: the last assignment seen is the only taken into account.  </dd> 
<dt><b>KEEP_PS<i>=0</i>|<i>1</i></b></dt> 
<dd>Sets the default for option <b>--keepps.</b>   </dd>
</dl> <h2>PREAMBLE</h2>
<p>The preamble of the LaTeX file is built as such:</p>

<dl> 
<dt><b>*</b></dt> 
<dd>if a <b>--input</b> file is specified, it will be used directly with a <i>\input</i> statement. A <i>\documentclass</i> statement will be added if the input file does not contain any.</dd> 
<dt><b>*</b></dt> 
<dd>else, a preamble is made based on the values of <b>DOC_CLASS,</b> <b>DOC_OPTIONS,</b> and <b>PACKAGES</b> (the latter is overridden by the <b>--packages</b> command-line option). See below for the format of the package variables.  </dd>
</dl>
<p>Then, the packages specified using the <b>ADD</b> variable and the <b>--add</b> command-line options are added to the preamble, followed by the <i>geometry</i> package that deals with setting the size of the output (tweaked for <b>fig2ps's</b> purposes) and finally the contents of the <b>PREAMBLE</b> variable and the <b>--preamble</b> command-line options.</p>

<p>The <b>--packages</b> and <b>--add</b> options, and the corresponding variables, take a comma separated list of packages. Options for the packages can be specified in two ways:</p>

<dl> 
<dt><i>[option]package</i></dt> 
<dd>in which you can only specify one option;</dd> 
<dt><i>option1:option2:...:package</i></dt> 
<dd>in which you can specify an arbitrary number of options, as long as you don't need a comma inside an option. Should the need arise, use <b>--preamble.</b>   </dd>
</dl> <h2>BOUNDING BOX</h2>
<p>One of the delicate jobs of <b>fig2ps</b> is to set the bounding box of the produced file, that is the rectangle that holds the figure. There are basically three ways for <b>fig2ps</b> to get them:</p>

<dl> 
<dt><i>dvips</i></dt> 
<dd>In this mode, <b>fig2ps</b> runs <b>dvips</b> with the <i>-E</i> option. It works reasonably fine most of the time, but it will produce incorrect results if you have rotated text near the edge of the graph.  </dd> 
<dt><i>gs</i></dt> 
<dd>Asks <b>gs</b> to tell the bounding box of the figure. It used to produce systematically perfect results, but the quality has degraded somehow recently. It still works in most of the cases, and that is why it is the default. It fails on very large pictures.  </dd> 
<dt><i>a,b,c,d</i></dt> 
<dd>Specify your bounding box by hand.  </dd>
</dl>
<p>The benefits of using the last two methods is that <b>fig2ps</b> tells you how big the picture is (in centimeters).</p>

 <h2>FILES</h2>
<p><i>/etc/fig2ps/fig2ps.rc,</i> <i>$HOME/.fig2ps.rc</i></p>
<p>The <i>examples/</i> directory in the source tarball contains some examples. Check <b>fig2ps</b> on them to see if it works fine, but keep in mind that <b>fig2ps</b> will choke on <i>examples/Large-example.fig</i> !</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xfig/">xfig</a>(1),</b> <b><a href="/docs/linux/man/1-fig2dev/">fig2dev</a>(1),</b> <b><a href="/docs/linux/man/1-latex/">latex</a>(1),</b> <b><a href="/docs/linux/man/1-gv/">gv</a>(1),</b> <b><a href="/docs/linux/man/1-gs/">gs</a>(1),</b> <b><a href="/docs/linux/man/1-kpsewhich/">kpsewhich</a>(1)</b></p>
<p>The Sourceforge project page at:</p>
<p><i>http://sourceforce.net/projects/fig2ps</i></p>
 <h2>AUTHOR</h2>
<p>This script was written by Vincent Fourmond, from an original idea of Seb Desreux (the first script is for private use, and used the eepic export of xfig, which is severely limitated), improved by a few others...</p>
 <h2>BUG REPORT AND FEATURE REQUESTS</h2>
<p>Please use the tracker from the Sourceforge project page:</p>
<p><i>https://sourceforge.net/tracker/?group_id=125824</i></p>
