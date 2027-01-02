---
title: "llines(1)"
name: "llines"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llines/"
description: "llines – LifeLines genealogy program"
---

<p>llines – LifeLines genealogy program</p> <h2>SYNOPSIS</h2>
<pre><code>llines [OPTION]...
llines [OPTION]...Database</code></pre><h2>DESCRIPTION</h2>
<p><i>llines</i> invokes the LifeLines genealogy program.</p>
<p>For up to date documentation please refer to the Documentation section of this man page.</p>
<p>LifeLines is a program to manipulate genealogical information in lineage-linked GEDCOM format. It has a curses interface, and a built-in interpreter for its own genealogical report language.</p> <h2>OPTIONS</h2>
<p>The following options are some of the options available for <i>llines</i>.</p>
<dl> 
<dt><b>-C</b></dt> 
<dd>Specify configuration file location.</dd> 
<dt><b>-F</b></dt> 
<dd>Finnish option (only available if compiled with Finnish flag)</dd> 
<dt><b>-I</b></dt> 
<dd>Specify a user property (e.g. -ILLEDITOR=gvim)</dd> 
<dt><b>-a</b></dt> 
<dd>Log dynamic memory operation (for debugging)</dd> 
<dt><b>-c</b></dt> 
<dd>Supply cache values (eg, -ci400,4000f400,4000 sets direct indi &amp; fam caches to 400, and indirect indi &amp; fam caches to 4000)</dd> 
<dt><b>-d</b></dt> 
<dd>Developmental/debug mode (signals are not caught)</dd> 
<dt><b>-f</b></dt> 
<dd>Force open a database (only for use if reader/writer count is wrong)</dd> 
<dt><b>-i</b></dt> 
<dd>Open database with immutable access (no protection against other access -- for use on read-only media)</dd> 
<dt><b>-k</b></dt> 
<dd>Always show key values (normally key is not shown if a REFN is shown)</dd> 
<dt><b>-l</b></dt> 
<dd>Lock (-ly) or unlock (-ln) a database for use with read only media (access to a locked database is treated as immutable)</dd> 
<dt><b>-n</b></dt> 
<dd>Do not use traditional family rules</dd> 
<dt><b>-o</b></dt> 
<dd>Specify program output filename (eg, -o/tmp/mytests)</dd> 
<dt><b>-r</b></dt> 
<dd>Open database with read-only access (protect against other writer access)</dd> 
<dt><b>-u</b><i><i>COLS</i>,<i>ROWS</i></i></dt> 
<dd>Specify window size (eg, -u120,34 specifies 120 columns by 34 rows)</dd> 
<dt><b>-w</b></dt> 
<dd>Open database with writeable access (protecte against other reader or writer access)</dd> 
<dt><b>-x</b></dt> 
<dd>Execute a single lifelines report program directly</dd> 
<dt><b>-z</b></dt> 
<dd>Use normal ASCII characters for drawing lines in user interface rather than the vt100 special characters</dd> 
<dt><b>-?</b></dt> 
<dd>Display options summary, (on UNIX or Linux use the -h option)</dd>
</dl>
<p><i>llexec</i> is a version of <i>llines</i> without the user interface for non-interactive processing of report programs. (Typically used with the -x option.)</p>
<p><i>dbverify</i> is a utility program to verify Lifelines databases. For information about options, run <i>dbverify</i> with the -h option.</p> <h2>FILES</h2>
<p><i>/etc/lifelines.conf</i> <br/> <i>~/.linesrc</i> <br/> <i>~/lines.cfg</i> <br/> <i>./linesrc</i> <br/> <i>./lines.cfg</i></p>
<p>Possible locations for Lifelines configuration file Lifelines looks for a configuration file for various settings. See section <i>System And User Properties</i> in the userguide for details.</p> <h2>DOCUMENTATION</h2>
<p>The LifeLines documentation should be installed as part of the installation, and may also be viewed at the project site: http://lifelines.sourceforge.net. Look for ll-userguide and ll-reportmanual (with appropriate extensions for text, html and pdf formats). The normal installation process includes a large number of sample report programs that you can customize to suit your needs. In the directory containing these reports you should find a file named index.html which gives a very brief summary of each report.</p> <h2>SEE ALSO</h2>
<p><b>llexec</b>(1), <b>dbverify</b>(1), <b>btedit</b>(1)</p>
