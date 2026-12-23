---
title: "mcatman(8)"
name: "mcatman"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mcatman/"
description: "catman – format all manual pages below a directory"
---

<p><code>catman</code> – format all manual pages below a directory</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>catman</code></td> <td>[<code>-I</code> <code>os</code>=<var>name</var>] [<code>-T</code> <var>output</var>] <var>srcdir dstdir</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>catman</code> utility assumes that all files below <var>srcdir</var> are manual pages in <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) and <a href="/docs/linux/man/7-man/">man</a>(7) format and formats all of them, storing the formatted versions in the same relative paths below <var>dstdir</var>. Subdirectories of <var>dstdir</var> are created as needed. Existing files are not explicitly deleted, but possibly overwritten.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-I</code> <code>os</code>=<var>name</var></dt> 
<dd>Override the default operating system <var>name</var> for the <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) <code>Os</code> and for the <a href="/docs/linux/man/7-man/">man</a>(7) <code>TH</code> macro.</dd> 
<dt><code>-T</code> <var>output</var></dt> 
<dd>Output format. The <var>output</var> argument can be <code>ascii</code>, <code>utf8</code>, or <code>html</code>; see <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1). In <code>html</code> output mode, the <code>fragment</code> output option is implied. Other output options are not supported.</dd>
</dl> <h2>IMPLEMENTATION NOTES</h2>
<p>Since this version avoids <a href="/docs/linux/man/2-fork/">fork</a>(2) and <a href="/docs/linux/man/3-exec/">exec</a>(3) overhead and uses the much faster <b>mandoc</b> parsers and formatters rather than <b>groff</b>, it may be about one order of magnitude faster than other <code>catman</code> implementations.</p> <h2>EXIT STATUS</h2>
<p>The <code>catman</code> utility exits 0 on success, and &gt;0 if an error occurs.</p>
<p>Possible errors include:</p>
<ul> <li>missing, invalid, or excessive command line arguments</li> <li>failure to change the current working directory to <var>srcdir</var></li> <li>failure to open <var>dstdir</var></li> <li>communication failure with mandocd(8)</li> <li>resource exhaustion, for example file descriptor, process table, or memory exhaustion</li>
</ul>
<p>Except for memory exhaustion and similar system-level failures, failures while trying to open, read, parse, or format individual manual pages, to save individual formatted files to the file system, or even to create directories do not cause <code>catman</code> to return an error exit status. In such cases, <code>catman</code> will simply continue with the next file or subdirectory.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mandoc/">mandoc</a>(1), mandocd(8)</p> <h2>HISTORY</h2>
<p>A <code>catman</code> utility first appeared in FreeBSD 1.0. Other, incompatible implementations appeared in NetBSD 1.0 and in <b>man-db</b> 2.2.</p>
<p>This version appeared in version 1.14.1 of the <b>mandoc</b> toolkit.</p> <h2>AUTHORS</h2>
<p>The first <code>catman</code> implementation was a short shell script by Christoph Robitschko in July 1993.</p>
<p>The NetBSD implementations were written by J. T. Conklin &lt;<a href="mailto:jtc@netbsd.org">jtc@netbsd.org</a>&gt; in 1993, Christian E. Hopps &lt;<a href="mailto:chopps@netbsd.org">chopps@netbsd.org</a>&gt; in 1994, and Dante Profeta &lt;<a href="mailto:dante@netbsd.org">dante@netbsd.org</a>&gt; in 1999; the <b>man-db</b> implementation by Graeme W. Wilford in 1994; and the FreeBSD implementations by Wolfram Schneider &lt;<a href="mailto:wosch@freebsd.org">wosch@freebsd.org</a>&gt; in 1995 and John Rochester &lt;<a href="mailto:john@jrochester.org">john@jrochester.org</a>&gt; in 2002.</p>
<p>The concept of the present version was designed and implemented by Michael Stapelberg &lt;<a href="mailto:stapelberg@debian.org">stapelberg@debian.org</a>&gt; in 2017. Option and argument handling and directory iteration was added by Ingo Schwarze &lt;<a href="mailto:schwarze@openbsd.org">schwarze@openbsd.org</a>&gt;.</p> <h2>CAVEATS</h2>
<p>All versions of <code>catman</code> are incompatible with each other because each caters to the needs of a specific operating system, for example regarding directory structures and file naming conventions.</p>
<p>This version is more flexible than the others in so far as it does not assume any particular directory structure or naming convention. That flexibility comes at the price of not being able to change the names and relative paths of the source files when reusing them to store the formatted files, of not supporting any configuration file formats or environment variables, and of being unable to scan for and remove junk files in <var>dstdir</var>.</p>
<p>Currently, <code>catman</code> always reformats each page, even if the formatted version is newer than the source version.</p>
