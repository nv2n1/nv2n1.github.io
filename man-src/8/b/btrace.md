---
title: "btrace(8)"
name: "btrace"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrace/"
description: "btrace – perform live tracing for block devices"
---

<p>btrace – perform live tracing for block devices</p>

 <h2>SYNOPSIS</h2>
<pre><code>btrace [-s] [-t] [-w N] [-n N] [-b N] [-r &lt;dbg mnt&gt;] [-a &lt;trace&gt;...] &lt;dev&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>The <i>btrace</i> script provides a quick and easy way to do live tracing of block devices. It calls <i>blktrace</i> on the specified devices and pipes the output through <i>blkparse</i> for formatting. See blktrace (8) for more in-depth information about how <i>blktrace</i> works.</p>
 <h2>OPTIONS</h2>
<p><b>-s</b> Displays data sorted by program (see <i>blkparse</i> (1)).</p>

<p><b>-t</b> Displays time deltas per IO (see <i>blkparse</i> (1)).</p>

<p><b>-w <i>N</i></b> Sets run time to the number of seconds specified (see <i>blktrace</i> (8)).</p>

<p><b>-n <i>N</i></b> Specifies the number of buffers to use (see <i>blktrace</i> (8)).</p>

<p><b>-b <i>N</i></b> Specifies buffer size for event extraction (scaled by 1024) (see <i>blktrace</i> (8)).</p>

<p><b>-r <i>&lt;dbg mnt&gt;</i></b> Specifies the debugfs mountpoint.</p>

<p><b>-a &lt;<i>trace</i>&gt;...</b> Adds mask to current filter (see <i>blktrace</i> (8)).</p>

<p><b>&lt;<i>dev</i>&gt;</b> Specifies the device to trace.</p>

 <h2>EXAMPLE</h2>
<p>Simply running</p>
<p> <br/> % btrace /dev/sda</p>
<p>will show a trace of the device <i>/dev/sda</i>.</p>

 <h2>AUTHORS</h2>
<p><i>blkparse</i> was written by Jens Axboe, Alan D. Brunelle and Nathan Scott. This man page was created from the <i>blktrace</i> documentation by Bas Zoetekouw.</p>

 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;linux-btrace@vger.kernel.org&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2006 Jens Axboe, Alan D. Brunelle and Nathan Scott. <br/> This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;http://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law. <br/> This manual page was created for Debian by Bas Zoetekouw. It was derived from the documentation provided by the authors and it may be used, distributed and modified under the terms of the GNU General Public License, version 2. <br/> On Debian systems, the text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p>
 <h2>SEE ALSO</h2>
<p>blktrace (8), blkparse (1), verify_blkparse (1), blkrawverify (1), btt (1)</p>
