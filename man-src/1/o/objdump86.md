---
title: "objdump86(1)"
name: "objdump86"
section: "1"
letter: "o"
url: "/docs/linux/man/1-objdump86/"
description: "objdump86, size86, nm86 – Examine object, archive or executable files"
---

<p>objdump86, size86, nm86 – Examine object, archive or executable files</p> <h2>SYNOPSIS</h2>
<p>objdump86 [file...]</p><p>size86 [file...]</p><p>nm86 [file...]</p><h2>DESCRIPTION</h2>
<p>These commands are used to examine the contents of object files. They may also be used to examine archive or executable files. When archive files are examined each module in the archive will be processed in sequence.</p>
<p><b>nm86</b> prints the symbol table in each of the specified files.</p>
<p><b>size86</b> displays a summary of the sizes of the segments in each of the files.</p>
<p><b>objdump86</b> decodes and displays the contents of the object files specified. This includes the section headers, symbols tables, segment sizes, and segment contents.</p> <h2>OPTIONS</h2>
<p>The programs are not designed to accept any options.</p>
<p>It should be noted that all three of <b>objdump86</b>, <b>size86</b>, and <b>nm86</b> are implemented as links to the same executable file (called <b>objdump86</b> in the source distribution). The result of running this executable is determined by the file name actually used to execute it.</p>
<p>It is possible to force a specific behavior irrespective of the invocation file name using one of the options below</p>
<dl> 
<dt><b>-s</b></dt> 
<dd>Behave like <b>size86</b>.</dd> 
<dt><b>-n</b></dt> 
<dd>Behave like <b>nm86</b>.</dd>
</dl> <h2>RESTRICTIONS</h2>
<p>These commands are intended for use only with the Dev86/ELKS toolchain.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-as86/">as86</a></b>(1), <b><a href="/docs/linux/man/1-bcc/">bcc</a></b>(1), <b><a href="/docs/linux/man/1-ld86/">ld86</a></b>(1)</p> <h2>AUTHORS</h2>
<p><b>objdump86</b>, <b>size86</b>, and <b>nm86</b> © 1999 Greg Haerr &lt;greg@censoft.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>The manual page was written for Debian GNU/Linux, © 2006 Shyamal Prasad &lt;shyamal@member.fsf.org&gt;. It is distributed under the terms of the GNU General Public License version 2 (or any later version released by the Free Software Foundation).</p>
