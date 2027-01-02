---
title: "llexec(1)"
name: "llexec"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llexec/"
description: "llexec"
---

<p>llexec</p> <h2>SYNOPSIS</h2>
<pre><code>llexec [OPTION]...
llexec [OPTIONS]... -x report Database</code></pre><h2>DESCRIPTION</h2>
<p>Invokes the LifeLines genealogy program, execute one report (with the -x switch), then exit.</p>
<p>For up to date documentation, please see the LifeLines reference manual, or visit the project site online at: http://lifelines.sourceforge.net</p>
<p>llexec is a rustic version of the Lifelines software, basically without curses interface. It is mainly designed for CGI use. For interactive use, please use the llines(1) program.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-x report</b></dt> 
<dd>execute the report program from the file named &quot;report&quot;</dd> 
<dt><b>-F</b></dt> 
<dd>Finnish option (only available if compiled with Finnish flag)</dd> 
<dt><b>-d</b></dt> 
<dd>developmental/debug mode (signals are not caught)</dd> 
<dt><b>-f</b></dt> 
<dd>force open a database (only for use if reader/writer count is wrong)</dd> 
<dt><b>-i</b></dt> 
<dd>open database with immutable access (no protection against other access -- for use on read-only media)</dd> 
<dt><b>-k</b></dt> 
<dd>always show key values (normally key is not shown if a REFN is shown)</dd> 
<dt><b>-r</b></dt> 
<dd>open database with read-only access (protect against other writer access)</dd> 
<dt><b>-u <i>COLS</i>,<i>ROWS</i></b></dt> 
<dd>specify window size (eg, -u120,34 specifies 120 columns by 34 rows)</dd> 
<dt><b>-w</b></dt> 
<dd>open database with writeable access (protecte against other reader or writer access)</dd> 
<dt><b>-?</b></dt> 
<dd>display options summary</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>llines</b>(1), <b>btedit</b>(1), <b>dbverify</b>(1)</p> <h2>DOCUMENTATION</h2>
<p>The LifeLines documentation is generated as part of the installation, and may also be viewed at the project site: http://lifelines.sourceforge.net.</p>
