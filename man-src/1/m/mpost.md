---

title: "mpost(1)"
name: "mpost"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpost/"
description: "mpost, pmpost, upmpost – MetaPost, a system for creating graphics r-mpost, r-pmpost, r-upmpost – restricted MetaPost"
---

<p>mpost, pmpost, upmpost – MetaPost, a system for creating graphics r-mpost, r-pmpost, r-upmpost - restricted MetaPost</p> <h2>SYNOPSIS</h2>
<p>mpost [options] [commands]</p><p>mpost --dvitomp dvifile[.dvi] [mpxfile[.mpx]]</p><h2>DESCRIPTION</h2>
<p>MetaPost interprets the MetaPost language and produces PostScript (EPS) or Scalable Vector Graphics (SVG) pictures. The MetaPost language is similar to Knuth's Metafont with additional features for including <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) or <b><a href="/docs/linux/man/1-troff/">troff</a></b>(1) commands and accessing features of PostScript not found in Metafont.</p>
<p>MetaPost is normally used with a set of basic macros, and it will use its executable name as the name of the preload file to use. For example, when called as <b>mpost</b> the <i>mpost.mp</i> file is used, which simply reads <i>plain.mp</i>. When the <b>--ini</b> option is given, preloading does not happen.</p>
<p>The <i>commands</i> given on the command line to the MetaPost program are passed to it as the first input line. (But it is often easier to type extended arguments as the first input line, since UNIX shells tend to gobble up or misinterpret MetaPost's favorite symbols, like semicolons, unless you quote them.) The normal usage is to say <i>mpost figs</i> to process the file <i>figs.mp</i>. The basename of <i>figs</i> becomes the ``jobname'', and is used in forming output file names. If no file is named, the jobname becomes <i>mpout</i>. The default extension, <i>.mp</i>, can be overridden by specifying an extension explicitly.</p>
<p>When the <b>--dvitomp</b> option is given, MetaPost acts as DVI-to-MPX converter only. See dvitomp (1) for details.</p>
<p>The <b>pmpost</b> program is a variant with Japanese support, and <b>upmpost</b> has Unicode-enabled Japanese support, analogous to ptex and uptex.</p>
<p>All three variants are also installed with an `r-' prefix, that is, <b>r-mpost</b>, <b>r-pmpost</b>, <b>r-upmpost</b>, which implicitly specify the <b>--restricted</b> option to make MetaPost safe to run on unknown input; the tex, makempx, and editor commands are disabled.</p>
<p>This manual page is a mere skeleton. For a list of all command line options, run <b>--help</b>.</p>
<p>The main documentation for this version of MetaPost can be found in the User Manual that should have been installed along with the program and is also available from https://tug.org/metapost.</p>
<p>The MetaPost language is similar to Metafont, but the manual assumes no knowledge of Metafont. MetaPost does not have bitmap output commands or Metafont's online display mechanism.</p> <h2>FILES</h2>
<dl> 
<dt><i>plain.mp</i></dt> 
<dd>The standard preload file.</dd> 
<dt><i>mfplain.mp</i></dt> 
<dd>The Metafont-compatible preload file.</dd> 
<dt><i>$TEXMFMAIN/metapost/base/*.mp</i></dt> 
<dd>The standard MetaPost macros included in the original distribution.</dd> 
<dt><i>$TEXMFMAIN/metapost/support/*</i></dt> 
<dd>Various tables for handling included <i>tex</i> and <i>troff</i>.</dd> 
<dt><i>$TEXMFMAIN/metapost/support/trfonts.map</i></dt> 
<dd>Table of corresponding font names for <i>troff</i> and PostScript.</dd> 
<dt><i>psfonts.map</i></dt> 
<dd>Table of corresponding font names for <i>tex</i> and PostScript.</dd> 
<dt><i>$TEXMFMAIN/doc/metapost/*</i></dt> 
<dd>The MetaPost manual and tutorial source, also including sample figures</dd>
</dl> <h2>SUGGESTED READING</h2>
<p>Donald E. Knuth, <i>The Metafontbook</i> (Volume C of <i>Computers &amp; Typesetting</i>). <br/> <i>TUGboat</i> (the journal of the TeX Users Group).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dvitomp/">dvitomp</a></b>(1), <b><a href="/docs/linux/man/1-epstopdf/">epstopdf</a></b>(1), <b><a href="/docs/linux/man/1-mf/">mf</a></b>(1), <b><a href="/docs/linux/man/1-mptopdf/">mptopdf</a></b>(1), <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1), <br/> MetaPost home page ⟨URL: https://tug.org/metapost/ ⟩.</p> <h2>AUTHORS</h2>
<p>MetaPost was created by John D. Hobby, incorporating algorithms from the Metafont program by Donald E. Knuth.</p>
<p>Ulrik Vieth adapted MetaPost to take advantage of the advanced path searching features in more recent versions of Web2C and worked towards fully integrating MetaPost into the canonical Unix TeX distribution.</p>
<p>The primary author of the current MetaPost was Taco Hoekwater, with assistance from Hans Hagen and many others. It is currently maintained by Luigi Scarso.</p> <h2>BUGS</h2>
<p>The MetaPost home page is https://tug.org/metapost.</p>
