---
title: "proc_filesystems(5)"
name: "proc_filesystems"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_filesystems/"
description: "/proc/filesystems – supported filesystems"
---

<p>/proc/filesystems – supported filesystems</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/filesystems</i></dt> 
<dd>A text listing of the filesystems which are supported by the kernel, namely filesystems which were compiled into the kernel or whose kernel modules are currently loaded. (See also <b><a href="/docs/linux/man/5-filesystems/">filesystems</a></b>(5).) If a filesystem is marked with &quot;nodev&quot;, this means that it does not require a block device to be mounted (e.g., virtual filesystem, network filesystem).</dd>
<dd>Incidentally, this file may be used by <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) when no filesystem is specified and it didn't manage to determine the filesystem type. Then filesystems contained in this file are tried (excepted those that are marked with &quot;nodev&quot;).</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
