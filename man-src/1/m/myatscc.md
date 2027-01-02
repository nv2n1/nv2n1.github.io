---
title: "myatscc(1)"
name: "myatscc"
section: "1"
letter: "m"
url: "/docs/linux/man/1-myatscc/"
description: "myatscc – Simple ATS2 compiler frontend"
---

<p>myatscc – Simple ATS2 compiler frontend</p> <h2>SYNOPSIS</h2>
<pre><code>myatscc [options] files...</code></pre><h2>DESCRIPTION</h2>
<p><b>myatscc</b> is a frontend intended to simplify the compilation of ATS source code. <b>myatscc</b> attempts to figure out the necessary flags to compile any .dats file given to it on the command-line. A special comment-based syntax is provided for specifying options to the the <b>myatscc</b> frontend, and these comments are written directly into the source file to be compiled.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--dry</b></dt> 
<dd>See the commands that <b>myatscc</b> would generate without actually running them.</dd> 
<dt><b>--gc</b></dt> 
<dd>For use of the Boehm garbage collector for malloc.</dd> 
<dt><b>--help</b></dt> 
<dd>Show usage information.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Whatever needed for compiling foo.dats should be written as some form of comment inside foo.dats. For instance, the following comment is assumed to be the default (if nothing is given explicitly):</p>
<p><b>(*</b> <br/> <b>##myatsccdef= </b> <br/> <b>patscc -D_GNU_SOURCE -DATS_MEMALLOC_LIBC -o $fname($1) $1</b> <br/> <b>*)</b></p>
<p>Then on the command line the file may be compiled with:</p>
<p><b>myatscc foo.dats</b></p> <h2>SEE ALSO</h2>
<p><b>patsopt</b>(1), <b>patscc</b>(1) <br/> These programs are documented fully by <b>The ATS2/Postiats user's manual</b> available via the web at http://www.ats-lang.org/</p> <h2>AUTHOR</h2>
<p><b>myatscc</b> was written by Hongwei Xi.</p>
<p>This manual page was written by Matthew Danish &lt;mrd@debian.org&gt;, for the Debian project (and may be used by others).</p>
