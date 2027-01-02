---
title: "tcm(1)"
name: "tcm"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcm/"
description: "tcm – Toolkit for Conceptual Modeling"
---

<p>tcm – Toolkit for Conceptual Modeling</p> <h2>SYNOPSIS</h2>
<pre><code>tcm [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>tcm</b> is an X11/Motif based startup program for the <i>Toolkit for Conceptual Modeling (TCM)</i>. With <i>tcm</i> you can display and start up all available tools.</p>
 <h2>ARGUMENTS</h2>
<p>In addition to the standard X11 toolkit options (see X11(7)), <i>tcm</i> accepts the options listed below:</p>
<dl> 
<dt><b>-help</b></dt> 
<dd>Write all available options to standard output and quit.</dd> 
<dt><b>-priv_cmap</b></dt> 
<dd>Start tcm (and the tools that are launched from tcm) with a private colormap.</dd> 
<dt><b>-version</b></dt> 
<dd>Write the TCM version to standard output and quit.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The <b>TCM_HOME</b> environment variable should be the directory where the TCM files are installed.</p>
<dl> 
<dt><b>PATH</b></dt> 
<dd>Should include $TCM_HOME/bin</dd> 
<dt><b>MANPATH</b></dt> 
<dd>Should include $TCM_HOME/man</dd> 
<dt><b>PRINTER</b></dt> 
<dd>Name of the default printer that is used by the tools.</dd> 
<dt><b>LD_LIBRARY_PATH</b></dt> 
<dd>Should include $TCM_HOME/lib when the distribution contains shared object libraries (files ending on .so) in $TCM_HOME/lib.  </dd>
</dl> <h2>FILES</h2>
<p>The following relative path names are relative to $TCM_HOME.</p>
<dl> 
<dt><i>lib/help/*</i></dt> 
<dd>The help directory contains a collection of text files for the on-line help.</dd> 
<dt><i>lib/TCM</i></dt> 
<dd>X Resources (the same as the ones that are built-in). You can customize the fonts and colors by setting resources in your X defaults database. Each string of the form ``TCM.resource:definition'' sets a resource.</dd> 
<dt><i>lib/tcm.conf</i></dt> 
<dd>TCM editor configuration file. This file contains values for some of the editor defaults like the page size, the default fonts etc. This file is read by each editor upon startup.</dd> 
<dt><i>$HOME/.tcmrc</i></dt> 
<dd>Each user of TCM can override some of the options of tcm.conf by its own configuration file, installed in $HOME/.tcmrc.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>Frank Dehne, Roel Wieringa and Henk van de Zandschulp -- TCM (Toolkit for Conceptual Modeling), User's Guide and Reference. This document is available as PostScript and HTML in $TCM_HOME/doc or as HTML via the URL http://www.cs.utwente.nl/~tcm.</p>
<p>X11(7), tgd(1), tgt(1), tgtt(1), tesd(1), tstd(1), tefd(1), tfrt(1), tfet(1), ttut(1), tssd(1), tucd(1), tatd(1), tsnd(1), tpsd(1).</p>
 <h2>AUTHOR</h2>
<p>Frank Dehne (frank@cs.vu.nl).</p>
 <h2>BUGS</h2>
<p>Please send bug reports to tcm@cs.utwente.nl.</p>
