---
title: "ttdt(1)"
name: "ttdt"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ttdt/"
description: "ttdt – Tool for Transaction Decomposition Tables"
---

<p>ttdt – Tool for Transaction Decomposition Tables</p> <h2>SYNOPSIS</h2>
<pre><code>ttdt [options] [document]</code></pre><h2>DESCRIPTION</h2>
<p><i>ttdt</i> is an X11/Motif based graphical editor for drawing transaction decomposition tables. Documents can be loaded from and stored to a file. It can print documents to a PostScript printer or save as PostScript to a file.</p>
<p><i>ttdt</i> is part of <i>The Toolkit for Conceptual Modeling (TCM)</i>.</p>
 <h2>ARGUMENTS</h2>
<p>You can call <i>ttdt</i> with a single document name as argument. If this argument is an existing file then <i>ttdt</i> tries to load a document from it. If it does not exist, a new document is created with the argument as document name. <i>ttdt</i> files should have suffix '*.tdt'.</p>
<p>Without a document name as argument, <i>ttdt</i> creates a new transaction decomposition table with the name 'untitled.tdt'.</p>
<p>In addition to the standard X11 toolkit options (see X11(7)) <i>ttdt</i> accepts the options listed below:</p>
<dl> 
<dt><b>-cell <i>width</i>x<i>height</i></b></dt> 
<dd>Sets the minimal cell size of the editor to <i>width</i> pixels wide and <i>height</i> pixels high. The cells in the initial table have the minimal size.</dd> 
<dt><b>-drawing <i>width</i>x<i>height</i></b></dt> 
<dd>Create a drawing area of <i>width</i> pixels wide and <i>height</i> pixels high.</dd> 
<dt><b>-help</b></dt> 
<dd>Write all available options to standard output and quit.</dd> 
<dt><b>-maxdrawing <i>width</i>x<i>height</i></b></dt> 
<dd>The drawing area can not be larger than <i>width</i> pixels wide and <i>height</i> pixels high.</dd> 
<dt><b>-priv_cmap</b></dt> 
<dd>Start the editor with a private colormap.</dd> 
<dt><b>-projdir <i>directory</i></b></dt> 
<dd>Set the project directory (current working directory) to <i>directory</i>.</dd> 
<dt><b>-table <i>rows</i>x<i>columns</i></b></dt> 
<dd>The table editor will be initialized with a table having <i>rows</i> rows and <i>columns</i> columns. By default the initial table has 7 rows and 7 columns.</dd> 
<dt><b>-toEPS [<i>file</i>.eps]</b></dt> 
<dd>Generate EPS (to <i>file</i>.eps or stdout when no file name was given) and quit.</dd> 
<dt><b>-toFig [<i>file</i>.fig] [-latex]</b></dt> 
<dd>Generate Fig format (to <i>file</i>.fig or stdout when no file name was given and quit. When the -latex option is given, LaTeX fonts are generated, otherwise normal PostScript fonts are generated. The Fig format can be read by <a href="/docs/linux/man/1-xfig/">xfig</a>(1) and <a href="/docs/linux/man/1-fig2dev/">fig2dev</a>(1).</dd> 
<dt><b>-toPNG <i>file</i>.png</b></dt> 
<dd>Generate PNG format to <i>file</i>.png and quit.</dd> 
<dt><b>-toPS [<i>file</i>.ps]</b></dt> 
<dd>Generate PostScript (to <i>file</i>.ps or stdout when no file name was given) and quit.</dd> 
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
<dd>Name of the default printer that is used by <i>ttdt</i>.</dd> 
<dt><b>LD_LIBRARY_PATH</b></dt> 
<dd>Should include $TCM_HOME/lib when the distribution contains shared object libraries in $TCM_HOME/lib.  </dd>
</dl> <h2>FILES</h2>
<p>The following relative files are relative to $TCM_HOME.</p>
<dl> 
<dt><i>bin/ttdt</i></dt> 
<dd>the transaction decomposition table editor.</dd> 
<dt><i>bin/psf</i></dt> 
<dd>a program to filter PostScript output.</dd> 
<dt><i>lib/banner.ps</i></dt> 
<dd>PostScript banner page that can be used when the printer does not print a banner page.</dd> 
<dt><i>lib/help/*</i></dt> 
<dd>The help directory contains a collection of text files for the on-line help.</dd> 
<dt><i>lib/TCM</i></dt> 
<dd>X Resources (the same as the ones that are built-in). You can customize the fonts and colors by setting resources in your X defaults database. Each string of the form ``TCM.resource:definition'' sets a resource.</dd> 
<dt><i>/tmp/tcmXXXXXX			</i></dt> 
<dd>Pseudo random temporary file, for PostScript output.</dd> 
<dt><i>lib/tcm.conf</i></dt> 
<dd>TCM editor configuration file. This file contains values for some of the editor defaults like the page size, the default fonts etc. This file is read by each editor upon startup.</dd> 
<dt><i>$HOME/.tcmrc</i></dt> 
<dd>Each user of TCM can override some of the options of tcm.conf by its own configuration file, installed in $HOME/.tcmrc.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>Frank Dehne, Roel Wieringa and Henk van de Zandschulp -- TCM (Toolkit for Conceptual Modeling), User's Guide and Reference. This document is available as PostScript and HTML in $TCM_HOME/doc or as HTML via the URL http://www.cs.utwente.nl/~tcm/tcm-usersguide.html.</p>
<p>tcm(1), X11(7), <a href="/docs/linux/man/1-xfig/">xfig</a>(1), <a href="/docs/linux/man/1-fig2dev/">fig2dev</a>(1)</p>
 <h2>AUTHOR</h2>
<p>Frank Dehne (frank@cs.vu.nl).</p>
 <h2>BUGS</h2>
<p>Please send bug reports to tcm@cs.utwente.nl.</p>
