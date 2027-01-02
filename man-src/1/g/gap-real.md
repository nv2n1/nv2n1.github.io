---
title: "gap.real(1)"
name: "gap-real"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gap-real/"
description: "GAP – Groups, Algorithms and Programming"
---

<p>GAP – Groups, Algorithms and Programming</p> <h2>SYNOPSIS</h2>
<pre><code>gap [OPTIONS] [FILES]</code></pre><h2>DESCRIPTION</h2>
<p>GAP is a system for computational discrete algebra, with particular emphasis on Computational Group Theory. GAP provides a programming language, a library of thousands of functions implementing algebraic algorithms written in the GAP language as well as large data libraries of algebraic objects. GAP is used in research and teaching for studying groups and their representations, rings, vector spaces, algebras, combinatorial structures, and more.</p> <h3>Startup:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>print the GAP version and exit</dd> 
<dt><b>--print-gaproot</b></dt> 
<dd>print the primary GAP root and exit</dd> 
<dt><b>-b</b>, <b>--banner</b></dt> 
<dd>disable/enable the banner</dd> 
<dt><b>-c</b></dt> 
<dd>&lt;expr&gt; execute the expression &lt;expr&gt;</dd> 
<dt><b>--systemfile</b></dt> 
<dd>&lt;file&gt; read this file after 'lib/system.g'</dd>
</dl> <h3>Input/output:</h3>
<dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>enable/disable quiet mode</dd> 
<dt><b>-e</b></dt> 
<dd>disable/enable quitting on &lt;ctrl&gt;-D</dd> 
<dt><b>-f</b></dt> 
<dd>force line editing</dd> 
<dt><b>-n</b></dt> 
<dd>prevent line editing</dd> 
<dt><b>-E</b>, <b>--readline</b></dt> 
<dd>disable/enable use of readline library (if possible)</dd> 
<dt><b>-x</b>, <b>--width</b></dt> 
<dd>&lt;num&gt; set line width</dd> 
<dt><b>-y</b>, <b>--lines</b></dt> 
<dd>&lt;num&gt; set number of lines</dd> 
<dt><b>-p</b></dt> 
<dd>enable/disable package output mode (for use by XGAP and similar interfaces)</dd>
</dl> <h3>Memory:</h3>
<dl> 
 
<dd>(may use postfix 'k' = *1024, 'm' = *1024*1024,</dd> 
 
<dd>'g' = *1024*1024*1024):</dd>
</dl>
<dl> 
<dt><b>-g</b>, <b>--gasinfo</b></dt> 
<dd>show GASMAN messages (full/all/no garbage collections) (only available if GAP uses GASMAN)</dd> 
<dt><b>-m</b>, <b>--minworkspace</b></dt> 
<dd>&lt;mem&gt; set the initial workspace size</dd> 
<dt><b>-o</b>, <b>--maxworkspace</b></dt> 
<dd>&lt;mem&gt; set workspace size where GAP will warn about excessive memory usage (GAP may allocate more) (only available if GAP uses GASMAN)</dd> 
<dt><b>-K</b>, <b>--limitworkspace</b> &lt;mem&gt;</dt> 
<dd>set maximal workspace size (GAP never allocates more)</dd> 
<dt><b>-s</b></dt> 
<dd>&lt;mem&gt; set the initially mapped virtual memory (only available if GAP uses GASMAN)</dd>
</dl> <h3>Roots:</h3>
<dl> 
<dt><b>-l</b>, <b>--roots</b></dt> 
<dd>&lt;paths&gt; set or modify the GAP root paths Directories are separated using ';'. Putting ';' on the start/end of list appends directories to the end/start of existing list of root paths</dd> 
<dt><b>-r</b></dt> 
<dd>disable/enable user GAP root dir GAPInfo.UserGapRoot</dd> 
<dt><b>--packagedirs</b></dt> 
<dd>&lt;paths&gt; add additional GAP directory paths Directories are separated using ';'.</dd>
</dl> <h3>Loading:</h3>
<dl> 
<dt><b>-A</b></dt> 
<dd>disable/enable autoloading of suggested GAP packages</dd> 
<dt><b>-D</b></dt> 
<dd>enable/disable debugging the loading of files</dd> 
<dt><b>-M</b></dt> 
<dd>disable/enable loading of compiled modules</dd>
</dl> <h3>Error handling, REPL:</h3>
<dl> 
<dt><b>-T</b>, <b>--nobreakloop</b></dt> 
<dd>disable/enable break loop and error traceback</dd> 
<dt><b>--alwaystrace</b></dt> 
<dd>always print error traceback (overrides behaviour of <b>-T</b>)</dd> 
<dt><b>--quitonbreak</b></dt> 
<dd>quit GAP with non-zero return value instead of entering break loop</dd> 
<dt><b>--norepl</b></dt> 
<dd>Disable the GAP read-evaluate-print loop (REPL)</dd> 
<dt><b>--nointeract</b></dt> 
<dd>Start GAP in non-interactive mode (disable REPL and break loop)</dd>
</dl> <h3>Workspaces:</h3>
<dl> 
 
<dd>(only available if GAP uses GASMAN):</dd>
</dl>
<dl> 
<dt><b>-L</b></dt> 
<dd>&lt;file&gt; restore a saved workspace</dd> 
<dt><b>-R</b></dt> 
<dd>prevent restoring of workspace (ignoring <b>-L</b>)</dd>
</dl> <h3>Profiling:</h3>
<dl> 
<dt><b>--prof</b></dt> 
<dd>&lt;file&gt; Run ProfileLineByLine(&lt;file&gt;) on GAP start</dd> 
<dt><b>--memprof</b></dt> 
<dd>&lt;file&gt; Run ProfileLineByLine(&lt;file&gt;) on GAP start with recordMem := true</dd> 
<dt><b>--cover</b></dt> 
<dd>&lt;file&gt; Run CoverageLineByLine(&lt;file&gt;) on GAP start</dd>
</dl>
<p>Internal developer tools</p>
<dl> 
<dt><b>-N</b></dt> 
<dd>do not use hidden implications</dd> 
<dt><b>-O</b></dt> 
<dd>disable/enable loading of obsolete files</dd> 
<dt><b>--bare</b></dt> 
<dd>Attempt to start GAP without even needed packages</dd>
<dd>Short boolean options toggle the current value each time they are called. Default actions are indicated first.</dd></dl> <h2>AUTHORS</h2>
<p>The GAP Group &lt;http://www.gap-system.org&gt;</p> <h2>COPYRIGHT</h2><p> Copyright (1988--2025) by its authors.</p>
<p> <br/> GAP is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><i>gac(1)</i> <i>update-gap-workspace(1)</i></p>
<p>You can read the complete manual in /usr/share/gap/doc or you can use the online help system. Type ?help inside GAP to access it. Type</p>
<p>?Reference: options!under UNIX</p>
<p>to access the full documentation of options.</p>
