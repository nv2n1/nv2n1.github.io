---
title: "akaidump(1)"
name: "akaidump"
section: "1"
letter: "a"
url: "/docs/linux/man/1-akaidump/"
description: "akaidump – Dump an AKAI media (i.e. CDROM) as disk image file to your HD."
---

<p>akaidump – Dump an AKAI media (i.e. CDROM) as disk image file to your HD.</p> <h2>SYNOPSIS</h2>
<pre><code>akaiextract SOURCE DESTFILE</code></pre><h2>DESCRIPTION</h2>
<p>Reads an AKAI media (i.e. from a CDROM drive, ZIP drive or directly from an AKAI hard disk drive) and writes it as AKAI disk image file to your hard disc drive for more convenient and faster further usage.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b> SOURCE</b></dt> 
<dd>On Windows: drive letter of the source disk drive to read from. On POSIX systems (i.e. Linux, Mac): path to the input source, which may either be an AKAI disk image file already being available on your HD, or a disk drive path (i.e. '/dev/cdrom'). On Mac: You can omit this argument on Mac, which will cause it to access the CDROM drive automatically ('/dev/rdisk1s0').</dd> 
<dt><b> DESTFILE</b></dt> 
<dd>Target filename to write the AKAI disk image to.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>akaiextract(1),</b> <b>gigdump(1),</b> <b>gigextract(1),</b> <b>korgdump(1),</b> <b>sf2dump(1)</b></p>
 <h2>BUGS</h2>
<p>Check and report bugs at http://bugs.linuxsampler.org</p>
 <h2>Author</h2>
<p>This program and its library are based on Sébastien Métrot's libakai. This is a fork of libakai and its tools which is now also providing support for LINUX and other POSIX compliant operating system, and it does not have a dependency to libngl as the original libakai had. Linux port and man page written by Christian Schoenebeck &lt;cuse@users.sf.net&gt;</p>
