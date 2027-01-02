---
title: "firejail-ui(1)"
name: "firejail-ui"
section: "1"
letter: "f"
url: "/docs/linux/man/1-firejail-ui/"
description: "firejail-ui – Firejail sandbox configuration wizard"
---

<p>firejail-ui – Firejail sandbox configuration wizard</p> <h2>SYNOPSIS</h2>
<pre><code>firejail-ui [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly firejail-ui, the sandbox configuration wizard for Firejail sandbox.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--debug</b></dt> 
<dd>Print debug messages.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Print options end exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print software version and exit.</dd>
</dl> <h2>ABOUT FIREJAIL</h2>
<p>Firejail is a SUID sandbox program that reduces the risk of security breaches by restricting the running environment of untrusted applications using Linux namespaces, seccomp-bpf and Linux capabilities. It allows a process and all its descendants to have their own private view of the globally shared kernel resources, such as the network stack, process table, mount table. Firejail can work in a SELinux or AppArmor environment, and it is integrated with Linux Control Groups.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Homepage: http://firejail.wordpress.com</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-firejail/">firejail</a>(1), firetools(1)</p>
