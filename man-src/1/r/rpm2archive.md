---
title: "rpm2archive(1)"
name: "rpm2archive"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpm2archive/"
description: "rpm2archive – Create tar or cpio archive from RPM Package Manager (RPM) package"
---

<p>rpm2archive – Create tar or cpio archive from RPM Package Manager (RPM) package</p> <h2>SYNOPSIS</h2>
<pre><code>rpm2archive [options] [PACKAGE_FILE] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>rpm2archive</b> converts RPM package files to other archive formats.</p>
<p>If the standard output is a regular file or a pipe, the archive is written to the standard output. If the standard output is a terminal, the output is written to a file by the same name, appended with a <i>.tgz</i> or <i>.cpio.gz</i> suffix when compressed or <i>.tar</i> or <i>.cpio</i> otherwise depending on the format. The output is compressed in the <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1) format by default.</p>
<p><b>rpm2archive</b> does not verify package-level signatures or checksums, but it does verify the per-file checksums.</p>
<p>Supports RPM package formats 3, 4 and 6.</p> <h2>ARGUMENTS</h2>
<p><i>PACKAGE_FILE</i></p>
<p>A binary or source RPM package.</p>
<p>If no arguments are present, or a dash (<b>-</b>) is given as an argument, data is read from the standard input.</p> <h2>OPTIONS</h2>
<p><b>-n</b>, <b>--nocompression</b></p>
<p>Generate an uncompressed archive. If in the file creation mode, use <i>.tar</i> as postfix of the filename.</p>
<p><b>-f</b>, <b>--format</b>=&lt;<i>FORMAT</i>&gt;</p>
<p>Generate archive in specified <i>FORMAT</i>:</p><ul> <li><b>pax</b>: Restricted Portable Archive Exchange as used by <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1) (default)</li> <li><b>cpio</b>: The &quot;new&quot; ASCII <b><a href="/docs/linux/man/5-cpio/">cpio</a></b>(5) format. Note that this format has a 4GB limit on the individual file size.</li>
</ul> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a nonzero failure code otherwise.</p> <h2>EXAMPLES</h2>
<p><b>rpm2archive glint-1.0-1.i386.rpm | tar -xvz</b></p>
<p>Extract <i>glint-1.0-1.i386.rpm</i> package contents with <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1).</p>
<p><b>rpm2archive --nocompression --format=cpio glint-1.0-1.i386.rpm | cpio -idv</b></p>
<p>Extract <i>glint-1.0-1.i386.rpm</i> package contents as an uncompressed <b><a href="/docs/linux/man/5-cpio/">cpio</a></b>(5), compatible with <b>rpm2cpio</b>(1) output.</p>
<p><b>rpm2archive glint-1.0-1.i386.rpm ; tar -xvz glint-1.0-1.i386.rpm.tgz</b></p>
<p>Extract <i>glint-1.0-1.i386.rpm</i> package contents into an archive named <i>glint-1.0-1.i386.rpm.tgz</i> and extract the written archive with <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1).</p>
<p><b>cat glint-1.0-1.i386.rpm | rpm2archive - | tar -tvz</b></p>
<p>Feed <i>glint-1.0-1.i386.rpm</i> package into <b>rpm2archive</b> via standard input, and list contents with <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b>rpm2cpio</b>(1), <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8)</p>
