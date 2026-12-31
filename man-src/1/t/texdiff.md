---

title: "texdiff(1)"
name: "texdiff"
section: "1"
letter: "t"
url: "/docs/linux/man/1-texdiff/"
description: "texdiff – Compares two (La)TeX documents to create a merged version showing changes, similar to that of 'Change Tracking' in some word processors."
---

<p><b>texdiff</b> - Compares two (La)TeX documents to create a merged version showing changes, similar to that of 'Change Tracking' in some word processors.</p> <h2>SYNOPSIS</h2>
<pre><code>texdiff [--nofloats⎪-n] old.tex new.tex [diff.tex]</code></pre><h2>DESCRIPTION</h2>
<p>The first two files are compared and a new TeX file is output. When the output file is processed with (La)TeX it marks new changes with blue and old text with red with a strike-through line. Furthermore, passages with changes are marked at the margin with grey bars by the LaTeX &quot;changebar&quot; package (although only after running &quot;dvips&quot;, in &quot;xdvi&quot; the bars are one inch too far left to compensate the one inch offset inserted by TeX printer drivers).</p>
<p>&quot;texdiff&quot; uses and therefore requires the &quot;wdiff&quot; command to insert these marks. If LaTeX macros are included in those striked out or underlined passages, the latex run will most likely fail. The source of most problems lies in &quot;wdiff&quot; tearing apart pairs of braces. Therefore &quot;texdiff&quot; is a perl script that calls &quot;wdiff&quot; internally and fixes &quot;wdiff&quot;'s output by re-pairing braces again and handling some commonly used LaTeX macros.</p>
<p>For texdiff to work, the following LaTeX code must be inserted in the preamble of the LaTeX document:</p>

<pre> \usepackage{xcolor} \usepackage{ulem} \usepackage{changebar}
 \newcommand\TLSins[1]{\cbstart{}\textcolor{ins}{\uline{#1}}\cbend{}}
 \newcommand\TLSdel[1]{\cbdelete{}\textcolor{del}{\sout{#1}}}
</pre>
<p>Define editing colors &quot;ins&quot; and &quot;del&quot; with existing &quot;xcolor&quot; color names: <br/> \colorlet{ins}{blue} \colorlet{del}{red}</p>
<p>Or from scratch: <br/> \definecolor{ins}{rgb}{0, 0.5, 0}</p>
<p>These macros are NOT automatically interted at \begin{document} like the original scripts did (see the <b>ACKNOWLEDGMENTS</b> section below), because this will not work on files of a multi-file document (those included by \include or \input). Furthermore, if you insert the macros manually, you can tune them as you like, i. e. change text color or position of changebars. Have a look at the documentation of the ulem and changebar packages on how to do this!</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--nofloats</b>, <b>-n</b></dt> 
<dd>If given, skips contents of figure environments, but does show insertions and deletions in the caption commands. This is done to avoid complex messups in subfloat or complex figure environments.</dd> 
<dt><b>--debug</b>, <b>-d</b></dt> 
<dd>Turns on debugging. Temporary files that contain numbered braces are kept and a raw difference file is written as output file name appended with '-wdiff.tex'. In addition, several regular expression diagnostics are printed. <b>Warning: produces a lot of output.</b></dd>
</dl> <h2>AUTHOR</h2>
<p>Mark Doll &lt;markdoll&lt;AT&gt;gmx.net&gt;, Cengiz Gunay &lt;cengique&lt;AT&gt;users.sf.net&gt;.</p> <h2>ACKNOWLEDGMENTS</h2>
<dl> 
<dt><b>*</b></dt> 
<dd>Version 0.4, by CG, 2009/09/15. Added use of GetOpt to take an optional parameter to skip float (e.g., figure or table) contents. Added an optional debug mode. Embedded POD documentation. Fixed problem with insertion and deletions appearing in the middle of sectioning commands by throwing off LaTeX.</dd> 
<dt><b>*</b></dt> 
<dd>Version 0.3, modified by Cengiz Gunay &lt;cengique@users.sf.net&gt;, 2009/06/30. Added some Latex commands that should be excluded and fixed handling of '\%' characters.</dd> 
<dt><b>*</b></dt> 
<dd>Version 0.2, is a perl implementation of TeXdiff by Mark Doll &lt;markdoll@gmx.net&gt;, 2006/08/09. It was derived from the original bash and perl scripts created by Robert Maron &lt;robmar@mimuw.edu.pl&gt;, available at http://www.robmar.net/TexDiff/. This version of texdiff is available at http://mark.doll.name/texdiff/.</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyleft 2006-2009, Mark Doll and Cengiz Gunay</p>
<p>This library is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
