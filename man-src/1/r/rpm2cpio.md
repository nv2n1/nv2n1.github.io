---
title: "rpm2cpio(1)"
name: "rpm2cpio"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpm2cpio/"
description: "rpm2cpio – Extract cpio archive from RPM Package Manager (RPM) package"
---

<p>rpm2cpio – Extract cpio archive from RPM Package Manager (RPM) package</p> <h2>SYNOPSIS</h2>
<p>rpm2cpio PACKAGE_FILE</p><p>rpm2cpio -</p><h2>DESCRIPTION</h2>
<p><b>rpm2cpio</b> converts the specified <b>rpm</b> package to a <b><a href="/docs/linux/man/1-cpio/">cpio</a></b>(1) archive on the standard output.</p>
<p><b>Note:</b> the <b><a href="/docs/linux/man/5-cpio/">cpio</a></b>(5) format cannot host individual files over 4GB in size, and so this tool is considered obsolete. Use <b>rpm2archive</b>(1) instead.</p> <h2>ARGUMENTS</h2>
<p><i>PACKAGE_FILE</i></p>
<p>A binary or source RPM package.</p>
<p>If dash (<b>-</b>) is given as the argument, data is read from the standard input.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a nonzero failure code otherwise.</p> <h2>EXAMPLES</h2>
<p><b>rpm2cpio glint-1.0-1.i386.rpm | cpio -dium</b></p>
<p>Extract <i>glint-1.0-1.i386.rpm</i> contents relative to current directory.</p>
<p><b>cat glint-1.0-1.i386.rpm | rpm2cpio - | cpio -tv</b></p>
<p>View <i>glint-1.0-1.i386.rpm</i> file list with <b><a href="/docs/linux/man/1-cpio/">cpio</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cpio/">cpio</a></b>(1), <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8), <b>rpm2archive</b>(1)</p>
