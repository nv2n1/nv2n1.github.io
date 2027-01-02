---
title: "seg-fault(1)"
name: "seg-fault"
section: "1"
letter: "s"
url: "/docs/linux/man/1-seg-fault/"
description: "seg-fault – try to write to address zero and crash"
---

<p>seg-fault – try to write to address zero and crash</p> <h2>SYNOPSIS</h2>
<pre><code>seg-fault</code></pre><h2>DESCRIPTION</h2>
<p><b>seg-fault</b> tries write to address zero and will trigger a segmentation fault (signal 11). It is useful to test the process core dump configuration. See the Linux kernel sysctl setting <i>kernel.core_pattern</i> and <i>fs.suid_dumpable</i> for more information. In case of using a bug reporting system like apport, this program allows testing reporting the crash and retracing it.</p> <h2>OPTIONS</h2>
<p>This program takes no options.</p> <h2>AUTHOR</h2>
<p>Benjamin Drung <a href="mailto:bdrung@posteo.de">bdrung@posteo.de</a></p>
