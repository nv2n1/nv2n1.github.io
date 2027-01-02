---
title: "nettle-hash(1)"
name: "nettle-hash"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nettle-hash/"
description: "nettle-hash – compute message digests"
---

<p>nettle-hash – compute message digests</p> <h2>SYNOPSIS</h2>
<pre><code>nettle-hash -a ALGORITHM [OPTIONS] [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>nettle-hash</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page. Instead, it has documentation in the GNU Info format; see below.</p>
<p><b>nettle-hash</b> is a program that computes various message digests. The output is different from the familiar md5sum and sha*sum family. For each file, the file name and a colon is printed first, unless input is read from standard input, in which case nothing is printed. Then the hash is printed in chunks of 64 bits (16 hexadecimal digits) followed by the name of the algorithm. In raw (binary) mode, the hash is not split in chunks and is not followed by a newline.</p>
 <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below. For a complete description, see the Info files.</p>
<dl> 
<dt><b>-a, --algorithm=<i>algorithm</i></b></dt> 
<dd>Compute hash using <i>algorithm</i>.</dd> 
<dt><b>-l, --length=<i>length</i></b></dt> 
<dd>Truncate digests at <i>length</i> octets. It is an error to specify a <i>length</i> greater than the normal length of the selected digest.</dd> 
<dt><b>--raw</b></dt> 
<dd>Produce raw binary output.</dd> 
<dt><b>--list</b></dt> 
<dd>List supported hash algorithms.</dd> 
<dt><b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version of program.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-md5sum/">md5sum</a></b>(1), <b><a href="/docs/linux/man/1-sha1sum/">sha1sum</a></b>(1), etc.</p> <h2>AUTHOR</h2>
<p>This manual page was originally written by Magnus Holmgren &lt;holmgren@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
