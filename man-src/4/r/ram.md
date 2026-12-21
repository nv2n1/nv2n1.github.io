---
title: "ram(4)"
name: "ram"
section: "4"
letter: "r"
url: "/docs/linux/man/4-ram/"
description: "ram – ram disk device"
---

<p>ram – ram disk device</p> <h2>DESCRIPTION</h2>
<p>The <i>ram</i> device is a block device to access the ram disk in raw mode.</p>
<p>It is typically created by:</p>

<pre>mknod -m 660 /dev/ram b 1 1
chown root:disk /dev/ram
</pre><h2>FILES</h2>
<p><i>/dev/ram</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chown/">chown</a></b>(1), <b><a href="/docs/linux/man/1-mknod/">mknod</a></b>(1), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)</p>
