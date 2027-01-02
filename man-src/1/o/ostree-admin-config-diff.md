---
title: "ostree-admin-config-diff(1)"
name: "ostree-admin-config-diff"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-admin-config-diff/"
description: "ostree-admin-config-diff – Diff current /etc configuration versus default"
---

<p>ostree-admin-config-diff – Diff current /etc configuration versus default</p> <h2>SYNOPSIS</h2>
<pre><code>ostree admin config-diff [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p>Prints the differences between the current /etc directory and the default configuration in /usr/etc. Newly added files (present in /etc but not in /usr/etc) will be prefixed with 'A'. Modified files will be prefixed with 'M', and deleted files with 'D'.</p> <h2>OPTIONS</h2>
<p><b>--os</b>=&quot;STATEROOT&quot;</p>
<p>Use a different operating system stateroot than the current one.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree admin config-diff</b></p>
 <pre>        M   shadow
        A   example.txt
	</pre>
