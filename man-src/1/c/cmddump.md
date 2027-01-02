---
title: "cmddump(1)"
name: "cmddump"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmddump/"
description: "cmddump – simulated TRS-80 CMD file loader"
---

<p><b> </b></p> <h2>Name</h2>
<p><b>cmddump</b> - simulated TRS-80 CMD file loader</p> <h2>Synopsis</h2>
<table> <tr> <td><code>cmddump</code></td> <td>[<b>-d</b>] [<b>-i</b> <i>n</i>] [<b>-m</b>] [<b>-p</b> <i>entry</i>] [<b>-q</b>] [<b>-s</b>] [<b>-t</b>] [<b>-x</b>] <i>infile</i> [<i>outfile startbyte nbytes</i>]</td> </tr>
</table><h2>Description</h2>
<p><b>cmddump</b> displays information about TRS-80 DOS CMD (binary executable) files. It takes a mandatory input CMD file <i>infile,</i> and an optional triplet of arguments: an output file <i>outfile</i>, a starting offset of <i>startbyte</i> into the CMD file <i>infile</i>, and a number of bytes to dump, <i>nbytes</i>. If <i>startbytes</i> is specified, the given byte range is dumped from the simulated memory after loading.</p>
<p>The numeric arguments, including that to the option <b>-i</b>, may be given in any format recognized by <b><a href="/docs/linux/man/3-strtol/">strtol</a></b>(3); in other words, traditional C literals for decimal, octal, and hexadecimal.</p> <h2>Options</h2>
<p>The optional arguments and their parameters direct <b>cmddump</b> as follows.</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>print detailed map; same as <b>-m</b>, but do not coalesce adjacent blocks</dd> 
<dt><b>-i </b><i>n</i></dt> 
<dd>select ISAM entry <i>n</i></dd> 
<dt><b>-m</b></dt> 
<dd>print running load map as file is parsed, coalescing adjacent blocks (implies <b>-t</b>); default</dd> 
<dt><b>-p </b><i>entry</i></dt> 
<dd>select PDS entry <i>entry</i>; <b>cmddump</b> will truncate or right-pad <i>entry</i> with spaces, as needed, to the required fixed field width</dd> 
<dt><b>-q</b></dt> 
<dd>quiet; turns off <b>-d</b>, <b>-m</b>, <b>-s</b>, and <b>-t</b> (later flags can override)</dd> 
<dt><b>-s</b></dt> 
<dd>print summary load map after file is parsed</dd> 
<dt><b>-t</b></dt> 
<dd>print text of module headers, PDS headers, patch names, and copyright notices</dd> 
<dt><b>-x</b></dt> 
<dd>ignore anything after the first transfer address</dd>
</dl> <h2>Author</h2>
<p><b>cmddump</b> was written by Timothy Mann.</p> <h2>See also</h2>
<p><b>xtrs</b>(1)</p>
<p>The <a href="http://www.tim-mann.org/misosys.html"><i>LDOS Quarterly</i>, April 1, 1982 (Vol 1, No 4)</a>, has documentation of the TRS-80 DOS CMD file format.</p>
