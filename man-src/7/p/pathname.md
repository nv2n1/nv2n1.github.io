---
title: "pathname(7)"
name: "pathname"
section: "7"
letter: "p"
url: "/docs/linux/man/7-pathname/"
description: "pathname, filename – how pathnames are encoded and interpreted"
---

<p>pathname, filename – how pathnames are encoded and interpreted</p> <h2>DESCRIPTION</h2>
<p>Some system calls allow you to pass a pathname as a parameter. When writing code that deals with pathnames, there are kernel-space requirements that you must comply with, and user-space requirements that you should comply with.</p>
<p>The kernel stores pathnames as C strings, that is, sequences of non-null bytes terminated by a null byte. There are a few general rules that apply to all pathnames:</p>
<dl> 
<dt>•</dt> 
<dd>The last byte in the sequence needs to be a null byte.</dd> 
<dt>•</dt> 
<dd>Any other bytes in the sequence need to be non-null bytes.</dd> 
<dt>•</dt> 
<dd>A 0x2F byte (<i>'/'</i>) is always interpreted as a directory separator, and cannot be part of a filename.</dd> 
<dt>•</dt> 
<dd>A pathname can be at most <b>PATH_MAX</b> bytes long (see <b>limits.h</b>(0p)). A pathname that's longer than <b>PATH_MAX</b> bytes can be split into multiple smaller pathnames and opened piecewise using <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2).</dd> 
<dt>•</dt> 
<dd>A filename can be at most a certain number of bytes long. The number is filesystem-specific (see <b>_PC_NAME_MAX</b> in <b><a href="/docs/linux/man/3-fpathconf/">fpathconf</a></b>(3)). For maximum portability, programs should be able to handle filenames that are as long as the relevant filesystems will allow. For maximum portability, programs and users should limit the length of their own pathnames to <b>NAME_MAX</b> bytes (see <b>limits.h</b>(0p)).</dd>
</dl>
<p>Some filesystems or APIs may apply further restrictions, such as requiring shorter filenames, or restricting the allowed bytes in a filename.</p>
<p>For maximum interoperability, programs and users should also limit the characters that they use for their own pathnames to characters in the POSIX <a href="https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap03.html#tag_03_265">Portable Filename Character Set</a>.</p> <h2>VERSIONS</h2>
<p>POSIX.1-2024 encourages implementations to disallow creation of filenames containing new-line characters. Linux doesn't follow this, and allows using new-line characters.</p> <h2>SEE ALSO</h2>
<p><b>limits.h</b>(0p), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/3-fpathconf/">fpathconf</a></b>(3), <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)</p>
