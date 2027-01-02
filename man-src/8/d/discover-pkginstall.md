---
title: "discover-pkginstall(8)"
name: "discover-pkginstall"
section: "8"
letter: "d"
url: "/docs/linux/man/8-discover-pkginstall/"
description: "discover-pkginstall – intsall packages for available hardware using discover(1)"
---

<p>discover-pkginstall – intsall packages for available hardware using discover(1)</p> <h2>SYNOPSIS</h2>
<pre><code>discover-pkginstall [-l] [-n] [-v]</code></pre><h2>Description</h2>
<p><b>discover-pkginstall</b> install packages based on detected hardware. It will use the discover-data database to map for hardware to debian packages, install the packages by default. Packages using module-assistant will be automatically built and the result installed if module-assistant is installed or pulled in as a dependency.</p> <h2>Options</h2>
<dl> 
<dt><b>-l</b></dt> 
<dd>Only list the detected packages</dd> 
<dt><b>-n</b></dt> 
<dd>Echo the <b>aptitude and</b> <b>module-assistant</b> invocations instead of running them.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose.</dd>
</dl> <h2>See Also</h2>
<p>aptitude(8), discover(1), module-assistant(8)</p>
