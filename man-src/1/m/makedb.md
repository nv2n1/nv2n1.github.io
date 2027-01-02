---
title: "makedb(1)"
name: "makedb"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makedb/"
description: "makedb – Create simple DB database from textual input."
---

<p>makedb – Create simple DB database from textual input.</p> <h2>SYNOPSIS</h2>
<p>makedb [ options ] INPUT-FILE OUTPUT-FILE</p><p>makedb [ options ] -o OUTPUT-FILE INPUT-FILE</p><p>makedb [ options ] -u INPUT-FILE</p><h2>DESCRIPTION</h2>
<p>This program is mainly used to generate database files for the libnss_db.so module for the Name Service Switch.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--fold-case</b></dt> 
<dd>Convert key to lower case.</dd> 
<dt><b>-o</b>, <b>--output</b> <i>OUTPUT-FILE</i></dt> 
<dd>Write output to file <i>OUTPUT-FILE</i></dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not print messages while building database.</dd> 
<dt><b>-u</b>, <b>--undo</b></dt> 
<dd>Print content of database file, one entry a line</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Give help message.</dd> 
<dt><b>--usage</b></dt> 
<dd>Give a short usage message.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version.</dd>
</dl> <h2>AUTHOR</h2>
<p><i>makedb</i> was written by Ulrich Drepper for the GNU C Library.</p>
<p>This manpage was written by Ben Collins &lt;bcollins@debian.org&gt; for the Debian GNU/Linux system.</p>
