---
title: "postfix-nochroot(8)"
name: "postfix-nochroot"
section: "8"
letter: "p"
url: "/docs/linux/man/8-postfix-nochroot/"
description: "postfix-nochroot – change /etc/postfix/master.cf to not use chroot"
---

<p>postfix-nochroot – change /etc/postfix/master.cf to not use chroot</p> <h2>SYNOPSIS</h2>
<pre><code>postfix-nochroot</code></pre><h2>DESCRIPTION</h2>
<p>Renames /etc/postfix/master.cf to /etc/postfix/master.cf.bak and creates a new /etc/postfix/master.cf file with every service configured to not use chroot. Every modified line is commented. It also restarts Postfix (to apply the change) and rmoves the unused chroot directories /var/spool/postfix/{etc,lib,usr} .</p>
<p>Using a chroot environment makes upgrades more difficult and gets in the way when running SE Linux (without actually providing any security benefit in a SE Linux system).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/8-sestatus/">sestatus</a>(8),</b> <b>selinuxenabled</b>(1), <b>check-selinux-installation(8),</b> <b>selinux-config-enforcing(8),</b> <b>selinux-policy-upgrade(8),</b> http://wiki.debian.org/SELinux - More about SELinux Debian install, http://etbe.coker.com.au/tag/selinux/ - Russell's SE Linux blog posts, http://etbe.coker.com.au/2008/08/02/postfix-and-chroot/ - post about this script.</p> <h2>AUTHOR</h2>
<p>This program and it's man page was written by Russell Coker &lt;russell@coker.com.au&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-3.</p>
