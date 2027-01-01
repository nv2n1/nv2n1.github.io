---
title: "gf2pbm(1)"
name: "gf2pbm"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gf2pbm/"
description: "gf2pbm – convert a character from a GF font file to PBM format"
---

<p>gf2pbm – convert a character from a GF font file to PBM format</p> <h2>SYNOPSIS</h2>
<pre><code>gf2pbm [options] GF-file</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>gf2pbm</b> command. <b>gf2pbm</b> is a program that converts a single character from a METAFONT-produced GF font file to PBM format. It is used internally by <b><a href="/docs/linux/man/1-mftrace/">mftrace</a></b>(1) to feed to <b><a href="/docs/linux/man/1-autotrace/">autotrace</a></b>(1) to create a Postscript outline description of the character.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Dump a bitmap file.</dd> 
<dt><b>-s</b></dt> 
<dd>Show glyph size.</dd> 
<dt><b>-n</b><i> NUM</i></dt> 
<dd>Process glyph number <i>NUM</i>.</dd> 
<dt><b>-o</b><i> FILE</i></dt> 
<dd>Output to <i>FILE</i> instead of <i>stdout</i>.</dd> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-d</b></dt> 
<dd>Display debugging information.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>gf2pbm</b> exits with status 0 if successful, status 1 if the requested glyph did not exist and status 2 if there was some other error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mf/">mf</a></b>(1), <b>pktrace</b>(1).</p> <h2>AUTHOR</h2>
<p><b>gf2pbm</b> is based on Paul Vojta's Xdvi, and was munged by Han-Wen Nienhuys &lt;hanwen@xs4all.nl&gt;. This manual page was written by Julian Gilbey &lt;jdg@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
