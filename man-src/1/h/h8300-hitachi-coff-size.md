---
title: "h8300-hitachi-coff-size(1)"
name: "h8300-hitachi-coff-size"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h8300-hitachi-coff-size/"
description: "size – list section sizes and total size."
---

<p>size – list section sizes and total size.</p> <h2>SYNOPSIS</h2>
<pre><code>size [-A⎪-B⎪--format=compatibility]
[--help]
[-d⎪-o⎪-x⎪--radix=number]
[-t⎪--totals]
[--target=bfdname] [-V⎪--version]
[objfile...]</code></pre><h2>DESCRIPTION</h2>
<p>The GNU <b>size</b> utility lists the section sizes---and the total size---for each of the object or archive files <i>objfile</i> in its argument list. By default, one line of output is generated for each object file or each module in an archive.</p>
<p><i>objfile</i>... are the object files to be examined. If none are specified, the file &quot;a.out&quot; will be used.</p> <h2>OPTIONS</h2>
<p>The command line options have the following meanings:</p>
<dl> 
<dt><b>-A</b></dt> 
 
<dt><b>-B</b></dt> 
 
<dt><b>--format=</b><i>compatibility</i></dt> 
<dd>Using one of these options, you can choose whether the output from GNU <b>size</b> resembles output from System V <b>size</b> (using <b>-A</b>, or <b>--format=sysv</b>), or Berkeley <b>size</b> (using <b>-B</b>, or <b>--format=berkeley</b>). The default is the one-line format similar to Berkeley's. <p>Here is an example of the Berkeley (default) format of output from <b>size</b>:</p>  <pre>        $ size --format=Berkeley ranlib size
        text    data    bss     dec     hex     filename
        294880  81920   11592   388392  5ed28   ranlib
        294880  81920   11888   388688  5ee50   size
    </pre> <p>This is the same data, but displayed closer to System V conventions:</p>  <pre>        $ size --format=SysV ranlib size
        ranlib  :
        section         size         addr
        .text         294880         8192       
        .data          81920       303104       
        .bss           11592       385024       
        Total         388392
    </pre>  <pre>        size  :
        section         size         addr
        .text         294880         8192       
        .data          81920       303104       
        .bss           11888       385024       
        Total         388688
    </pre> </dd> 
<dt><b>--help</b></dt> 
<dd>Show a summary of acceptable arguments and options.</dd> 
<dt><b>-d</b></dt> 
 
<dt><b>-o</b></dt> 
 
<dt><b>-x</b></dt> 
 
<dt><b>--radix=</b><i>number</i></dt> 
<dd>Using one of these options, you can control whether the size of each section is given in decimal (<b>-d</b>, or <b>--radix=10</b>); octal (<b>-o</b>, or <b>--radix=8</b>); or hexadecimal (<b>-x</b>, or <b>--radix=16</b>). In <b>--radix=</b><i>number</i>, only the three values (8, 10, 16) are supported. The total size is always given in two radices; decimal and hexadecimal for <b>-d</b> or <b>-x</b> output, or octal and hexadecimal if you're using <b>-o</b>.</dd> 
<dt><b>-t</b></dt> 
 
<dt><b>--totals</b></dt> 
<dd>Show totals of all objects listed (Berkeley format listing mode only).</dd> 
<dt><b>--target=</b><i>bfdname</i></dt> 
<dd>Specify that the object-code format for <i>objfile</i> is <i>bfdname</i>. This option may not be necessary; <b>size</b> can automatically recognize many formats.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display the version number of <b>size</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-ar/">ar</a></i>(1), <i><a href="/docs/linux/man/1-objdump/">objdump</a></i>(1), <i><a href="/docs/linux/man/1-readelf/">readelf</a></i>(1), and the Info entries for <i>binutils</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.1 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled ``GNU Free Documentation License''.</p>
