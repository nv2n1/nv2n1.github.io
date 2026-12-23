---
title: "blkpr(8)"
name: "blkpr"
section: "8"
letter: "b"
url: "/docs/linux/man/8-blkpr/"
description: "blkpr – run a persistent-reservations command on a device"
---

<p>blkpr – run a persistent-reservations command on a device</p> <h2>SYNOPSIS</h2>
<pre><code>blkpr [options] device</code></pre><h2>DESCRIPTION</h2>
<p><b>blkpr</b> is used to run a persistent-reservations command on a device that supports the Persistent Reservations feature.</p>
<p>The <i>device</i> argument is the pathname of the block device.</p> <h2>OPTIONS</h2>
<p><b>-c</b>, <b>--command</b> <i>command</i></p>
<p>The command for managing persistent reservations. Supported commands are: <b>register</b>, <b>reserve</b>, <b>release</b>, <b>preempt</b>, <b>preempt-abort</b>, <b>clear</b>, <b>read-keys</b>, and <b>read-reservation</b>.</p>
<p><b>-k</b>, <b>--key</b> <i>key</i></p>
<p>The key the command should operate on.</p>
<p><b>-K</b>, <b>--oldkey</b> <i>oldkey</i></p>
<p>The old key the command should operate on.</p>
<p><b>-f</b>, <b>--flag</b> <i>flag</i></p>
<p>Supported flag is <b>ignore-key</b>.</p>
<p><b>-t</b>, <b>--type</b> <i>type</i></p>
<p>Supported types are <b>write-exclusive</b>, <b>exclusive-access</b>, <b>write-exclusive-reg-only</b>, <b>exclusive-access-reg-only</b>, <b>write-exclusive-all-regs</b>, and <b>exclusive-access-all-regs</b>.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>AUTHORS</h2>
<p><i>zhenwei pi</i> &lt;pizhenwei@bytedance.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sg_persist/">sg_persist</a></b>(8)</p>
<p>Linux documentation at: <i></i> &lt;https://docs.kernel.org/block/pr.html&gt; iSCSI specification at: <i></i> &lt;https://datatracker.ietf.org/doc/html/rfc3720&gt; NVMe-oF specification at: <i></i> &lt;https://nvmexpress.org/nvme-over-fabrics-part-two/&gt;</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>blkpr</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
