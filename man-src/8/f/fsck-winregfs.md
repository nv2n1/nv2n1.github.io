---
title: "fsck.winregfs(8)"
name: "fsck-winregfs"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fsck-winregfs/"
description: "fsck.winregfs – Check a Windows registry file"
---

<p>fsck.winregfs – Check a Windows registry file</p> <h2>SYNOPSIS</h2>
<pre><code>fsck.winregfs [-v] hivefile</code></pre><h2>DESCRIPTION</h2>
<p><b>fsck.winregfs</b> scans a Windows registry hive file for problems that indicate the hive has been damaged by hardware or software issues. If the <i>-v</i> option is specified, the program will output detailed information about the problems it finds.</p> <h2>LIMITATIONS</h2>
<p><b>fsck.winregfs</b> works by recursively reading the key and value data structures in the registry hive. Currently it does not read the actual data stored in a value, and due to the nature of the ntreg library's interfaces the checks are currently limited to reporting that errors exist; the details of the error conditions encountered are not broken down in the final output.</p> <h2>SEE ALSO</h2>
<p><b>mount.winregfs</b>(8)</p>
