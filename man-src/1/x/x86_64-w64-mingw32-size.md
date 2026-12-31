---

title: "x86_64-w64-mingw32-size(1)"
name: "x86_64-w64-mingw32-size"
section: "1"
letter: "x"
url: "/docs/linux/man/1-x86_64-w64-mingw32-size/"
description: "size – list section sizes and total size of binary files"
---

<p>size – list section sizes and total size of binary files</p> <h2>SYNOPSIS</h2>
<pre><code>size [-A|-B|-G|--format=compatibility]
[--help]
[-d|-o|-x|--radix=number]
[--common]
[-t|--totals]
[--target=bfdname] [-V|--version]
[-f]
[objfile...]</code></pre><h2>DESCRIPTION</h2>
<p>The GNU <b>size</b> utility lists the section sizes and the total size for each of the binary files <i>objfile</i> on its argument list. By default, one line of output is generated for each file or each module if the file is an archive.</p>
<p><i>objfile</i>... are the files to be examined. If none are specified, the file &quot;a.out&quot; will be used instead.</p> <h2>OPTIONS</h2>
<p>The command-line options have the following meanings:</p>
<dl> 
<dt><b>-A</b></dt> 
 
<dt><b>-B</b></dt> 
 
<dt><b>-G</b></dt> 
 
<dt><b>--format=</b><i>compatibility</i></dt> 
<dd>Using one of these options, you can choose whether the output from GNU <b>size</b> resembles output from System V <b>size</b> (using <b>-A</b>, or <b>--format=sysv</b>), or Berkeley <b>size</b> (using <b>-B</b>, or <b>--format=berkeley</b>). The default is the one-line format similar to Berkeley's. Alternatively, you can choose the GNU format output (using <b>-G</b>, or <b>--format=gnu</b>), this is similar to Berkeley's output format, but sizes are counted differently. <p>Here is an example of the Berkeley (default) format of output from <b>size</b>:</p>  <pre>        $ size --format=Berkeley ranlib size
           text    data     bss     dec     hex filename
         294880   81920   11592  388392   5ed28 ranlib
         294880   81920   11888  388688   5ee50 size
    </pre> <p>The Berkeley style output counts read only data in the &quot;text&quot; column, not in the &quot;data&quot; column, the &quot;dec&quot; and &quot;hex&quot; columns both display the sum of the &quot;text&quot;, &quot;data&quot;, and &quot;bss&quot; columns in decimal and hexadecimal respectively.</p> <p>The GNU format counts read only data in the &quot;data&quot; column, not the &quot;text&quot; column, and only displays the sum of the &quot;text&quot;, &quot;data&quot;, and &quot;bss&quot; columns once, in the &quot;total&quot; column. The <b>--radix</b> option can be used to change the number base for all columns. Here is the same data displayed with GNU conventions:</p>  <pre>        $ size --format=GNU ranlib size
              text       data        bss      total filename
            279880      96920      11592     388392 ranlib
            279880      96920      11888     388688 size
    </pre> <p>This is the same data, but displayed closer to System V conventions:</p>  <pre>        $ size --format=SysV ranlib size
        ranlib  :
        section         size         addr
        .text         294880         8192
        .data          81920       303104
        .bss           11592       385024
        Total         388392
        
        
        size  :
        section         size         addr
        .text         294880         8192
        .data          81920       303104
        .bss           11888       385024
        Total         388688
    </pre> </dd> 
<dt><b>--help</b></dt> 
 
<dt><b>-h</b></dt> 
 
<dt><b>-H</b></dt> 
 
<dt><b>-?</b></dt> 
<dd>Show a summary of acceptable arguments and options.</dd> 
<dt><b>-d</b></dt> 
 
<dt><b>-o</b></dt> 
 
<dt><b>-x</b></dt> 
 
<dt><b>--radix=</b><i>number</i></dt> 
<dd>Using one of these options, you can control whether the size of each section is given in decimal (<b>-d</b>, or <b>--radix=10</b>); octal (<b>-o</b>, or <b>--radix=8</b>); or hexadecimal (<b>-x</b>, or <b>--radix=16</b>). In <b>--radix=</b><i>number</i>, only the three values (8, 10, 16) are supported. The total size is always given in two radices; decimal and hexadecimal for <b>-d</b> or <b>-x</b> output, or octal and hexadecimal if you're using <b>-o</b>.</dd> 
<dt><b>--common</b></dt> 
<dd>Print total size of common symbols in each file. When using Berkeley or GNU format these are included in the bss size.</dd> 
<dt><b>-t</b></dt> 
 
<dt><b>--totals</b></dt> 
<dd>Show totals of all objects listed (Berkeley or GNU format mode only).</dd> 
<dt><b>--target=</b><i>bfdname</i></dt> 
<dd>Specify that the object-code format for <i>objfile</i> is <i>bfdname</i>. This option may not be necessary; <b>size</b> can automatically recognize many formats.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display the version number of <b>size</b>.</dd> 
<dt><b>-f</b></dt> 
<dd>Ignored. This option is used by other versions of the <b>size</b> program, but it is not supported by the GNU Binutils version.</dd> 
<dt><b>@</b><i>file</i></dt> 
<dd>Read command-line options from <i>file</i>. The options read are inserted in place of the original @<i>file</i> option. If <i>file</i> does not exist, or cannot be read, then the option will be treated literally, and not removed. <p>Options in <i>file</i> are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The <i>file</i> may itself contain additional @<i>file</i> options; any such options will be processed recursively.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ar/">ar</a></b>(1), <b><a href="/docs/linux/man/1-objdump/">objdump</a></b>(1), <b><a href="/docs/linux/man/1-readelf/">readelf</a></b>(1), and the Info entries for <i>binutils</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991-2026 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled &quot;GNU Free Documentation License&quot;.</p>
