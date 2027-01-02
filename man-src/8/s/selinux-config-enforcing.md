---
title: "selinux-config-enforcing(8)"
name: "selinux-config-enforcing"
section: "8"
letter: "s"
url: "/docs/linux/man/8-selinux-config-enforcing/"
description: "selinux-config-enforcing – change /etc/selinux/config to set enforcing or permissive modes"
---

<p>selinux-config-enforcing – change /etc/selinux/config to set enforcing or permissive modes</p> <h2>SYNOPSIS</h2>
<pre><code>selinux-config-enforcing [permissive]</code></pre><h2>DESCRIPTION</h2>
<p><b>selinux-config-enforcing</b> this command will modify /etc/selinux/config to specify whether SE Linux should be in enforcing or permissive mode on boot. This may be overridden by the &quot;enforcing=&quot; kernel command-line option (which takes the value 0 for permissive and 1 for enforcing). The parameter &quot;0&quot; or &quot;permissive&quot; will cause it to set permissive mode, any other parameter will result in enforcing mode being set.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/8-sestatus/">sestatus</a>(8),</b> <b>selinuxenabled</b>(1), <b><a href="/docs/linux/man/8-load_policy/">load_policy</a>(8),</b> <b><a href="/docs/linux/man/8-semodule/">semodule</a>(8),</b> <b>postfix-nochroot(8),</b> <b>check-selinux-installation(8),</b> <b>selinux-policy-upgrade(8),</b> http://wiki.debian.org/SELinux - More about SELinux Debian install, http://etbe.coker.com.au/tag/selinux/ - Russell's SE Linux blog posts.</p> <h2>AUTHOR</h2>
<p>This program and it's man page was written by Russell Coker &lt;russell@coker.com.au&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-3.</p>
