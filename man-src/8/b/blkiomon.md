---
title: "blkiomon(8)"
name: "blkiomon"
section: "8"
letter: "b"
url: "/docs/linux/man/8-blkiomon/"
description: "blkiomon – monitor block device I/O based o blktrace data"
---

<p>blkiomon – monitor block device I/O based o blktrace data</p>

 <h2>SYNOPSIS</h2>
<pre><code>blkiomon -I interval [ -h file ] [ -b file ] [ -d file ] [ -D file ] [ -Q path_name -q msg_queue_id -m msg_id ] [ -V ]</code></pre><h2>DESCRIPTION</h2>
<p>blkiomon is a block device I/O monitor. It periodically generates per-device request size and request latency statistics from blktrace data. It provides histograms as well as data that can be used to calculate min, max, average and variance. For this purpose, it consumes D and C traces read from stdin. Note, that this doesn't work for logical volumes, as high-level drivers don't see the completion of the events (C).</p>
<p>There are options for binary output and human-readable output to files and stdout. Output to a message queue is supported as well.</p>
<p>There is no need to use blkparse with blkiomon. blkiomon is capable of consuming binary output written to stdout by blktrace.</p>

 <h2>OPTIONS</h2>
<p>-I <i>interval</i> <br/> --interval=<i>interval</i></p>
<p>Set sample interval</p>
<p>-h <i>file</i> <br/> --human-readable=<i>file</i></p>
<p>Human-readable output file. Use '-' for stdout.</p>
<p>-b <i>file</i> <br/> --binary=<i>file</i></p>
<p>Binary output file. Use '-' for stdout.</p>
<p>-d <i>file</i> <br/> --dump-lldd=<i>file</i></p>
<p>Output file for data emitted by low level device driver.</p>
<p>-D <i>file</i> <br/> --debug=<i>file</i></p>
<p>Output file for debugging data. Use '-' for stdout.</p>
<p>-Q <i>path_name</i> <br/> --msg-queue=<i>path_name</i></p>
<p>Sets <i>path_name</i> as path name for existing message queue to be used for binary output.</p>
<p>-q <i>msg_queue_id</i> <br/> --msg-queue-id=<i>msg_queue_id</i></p>
<p>Sets <i>msg_queue_id</i> as ID for an existing message queue to be used for binary output.</p>
<p>-m <i>msg_id</i> <br/> --msg-id=<i>msg_id</i></p>
<p>Sets <i>msg_id</i> as message identifier to be used for binary output messages written to an existing message queue.</p>
<p>-V <br/> --version</p>
<p>Print program version.</p>

 <h2>EXAMPLES</h2>
<p>To get I/O statistics for /dev/sdw every 10 seconds for a period of one hour, use the following command:</p>
<p> <br/> % blktrace /dev/sdw -a issue -a complete -w 3600 -o - | blkiomon -I 10 -h -</p>

 <h2>AUTHORS</h2>
<p>blkiomon and this man page were written by Martin Peschke.</p>

 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;linux-btrace@vger.kernel.org&gt;</p>

 <h2>COPYRIGHT</h2>
<p>Copyright © 2008 IBM Corp. <br/> This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;http://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law.</p>

 <h2>SEE ALSO</h2>
<p>btrace (8), blktrace (8), blkparse (1), verify_blkparse (1), blkrawverify (1), btt (1)</p>
