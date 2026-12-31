---
title: "netlabel-config(8)"
name: "netlabel-config"
section: "8"
letter: "n"
url: "/docs/linux/man/8-netlabel-config/"
description: "netlabel-config – NetLabel configuration utility"
---

<p>netlabel-config – NetLabel configuration utility</p> <h2>SYNOPSIS</h2>
<pre><code>netlabel-config reset| load</code></pre><h2>DESCRIPTION</h2>
<p>The NetLabel configuration utility, netlabel-config, is a script designed to make it easier for system administratiors to create, manage, and use complex NetLabel configurations. The netlabel-config script uses the <a href="/docs/linux/man/8-netlabelctl/">netlabelctl</a>(8) tool and /etc/netlabel.rules configuration file to load a saved NetLabel configuration into the kernel and reset the kernel's NetLabel configuration to the default state when needed.</p>
<dl> 
<dt><b>reset</b></dt> 
<dd>Removes any NetLabel configuration loaded into the kernel and resets the kernel's NetLabel state to the default.</dd> 
<dt><b>load</b></dt> 
<dd>Loads the NetLabel configuration specified by /etc/netlabel.rules into the kernel.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>Returns zero on success, errno values on failure.</p> <h2>NOTES</h2>
<p>The NetLabel subsystem is supported on Linux Kernels version 2.6.19 and later. The static, or fallback, labels are only supported on Linux Kernels version 2.6.25 and later. The domain mapping address selectors are only supported on Linux Kernels 2.6.28 and later and CALIPSO/RFC5570 is only supported on Linux Kernels 4.8.0 and later.</p>
<p>The NetLabel project site, with more information including the source code repository, can be found at https://github.com/netlabel. Please report any bugs at the project site or directly to the author.</p> <h2>AUTHOR</h2>
<p>Paul Moore &lt;paul@paul-moore.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-netlabelctl/">netlabelctl</a></b>(8)</p>
