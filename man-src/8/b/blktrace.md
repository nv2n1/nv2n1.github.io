---
title: "blktrace(8)"
name: "blktrace"
section: "8"
letter: "b"
url: "/docs/linux/man/8-blktrace/"
description: "blktrace – generate traces of the i/o traffic on block devices"
---

<p>blktrace – generate traces of the i/o traffic on block devices</p>

 <h2>SYNOPSIS</h2>
<pre><code>blktrace -d dev [ -r debugfs_path ] [ -o output ] [ -w time ] [ -a action ] [ -A action_mask ] [ -v ]</code></pre><h2>DESCRIPTION</h2>
<p>blktrace is a block layer IO tracing mechanism which provides detailed information about request queue operations up to user space. There are three major components: a kernel component, a utility to record the i/o trace information for the kernel to user space, and utilities to analyse and view the trace information. This man page describes blktrace, which records the i/o event trace information for a specific block device to a file.</p>
<p>The <b>blktrace</b> utility extracts event traces from the kernel (via the relaying through the debug file system). Some background details concerning the run-time behaviour of blktrace will help to understand some of the more arcane command line options:</p>

<dl> 
<dt>-</dt> 
<dd>blktrace receives data from the kernel in buffers passed up through the debug file system (relay). Each device being traced has a file created in the mounted directory for the debugfs, which defaults to <i>/sys/kernel/debug</i> -- this can be overridden with the <b>-r</b> command line argument.  </dd> 
<dt>-</dt> 
<dd>blktrace defaults to collecting all events that can be traced. To limit the events being captured, you can specify one or more filter masks via the <b>-a</b> option. <p>Alternatively, one may specify the entire mask utilising a hexadecimal value that is version-specific. (Requires understanding of the internal representation of the filter mask.)</p>  </dd> 
<dt>-</dt> 
<dd>As noted above, the events are passed up via a series of buffers stored into debugfs files. The size and number of buffers can be specified via the <b>-b</b> and <b>-n</b> arguments respectively.  </dd> 
<dt>-</dt> 
<dd>blktrace stores the extracted data into files stored in the local directory. The format of the file names is (by default) <b>device</b>.<b>blktrace</b>.<b>cpu</b>, where <b>device</b> is the base device name (e.g, if we are tracing /dev/sda, the base device name would be <b>sda</b>); and <b>cpu</b> identifies a CPU for the event stream. <p>The <b>device</b> portion of the event file name can be changed via the <b>-o</b> option.</p>  </dd> 
<dt>-</dt> 
<dd>blktrace may also be run concurrently with blkparse to produce <b>live</b> output -- to do this specify <b>-o -</b> for blktrace.  </dd> 
<dt>-</dt> 
<dd>The default behaviour for blktrace is to run forever until explicitly killed by the user (via a control-C, or sending SIGINT signal to the process via invocation the kill (1) utility). Also you can specify a run-time duration for blktrace via the <b>-w</b> option -- then blktrace will run for the specified number of seconds, and then halt.   </dd>
</dl> <h2>OPTIONS</h2>
<p>-A <i>hex-mask</i> <br/> --set-mask=<i>hex-mask</i></p>
<p>Set filter mask to <i>hex-mask</i> (see below for masks)</p>
<p>-a <i>mask</i> <br/> --act-mask=<i>mask</i></p>
<p>Add <i>mask</i> to current filter (see below for masks)</p>
<p>-b <i>size</i> <br/> --buffer-size=<i>size</i></p>
<p>Specifies buffer size for event extraction (scaled by 1024). The default buffer size is 512KiB.</p>
<p>-d <i>dev</i> <br/> --dev=<i>dev</i></p>
<p>Adds <i>dev</i> as a device to trace</p>
<p>-I <i>file</i> <br/> --input-devs=<i>file</i></p>
<p>Adds the devices found in <i>file</i> as devices to trace</p>
<p>-n <i>num-sub</i> <br/> --num-sub-buffers=<i>num-sub</i></p>
<p>Specifies number of buffers to use. blktrace defaults to 4 sub buffers.</p>
<p>-l <br/> --listen</p>
<p>Run in network listen mode (blktrace server)</p>
<p>-h <i>hostname</i> <br/> --host=<i>hostname</i></p>
<p>Run in network client mode, connecting to the given host</p>
<p>-p <i>number</i> <br/> --port=<i>number</i></p>
<p>Network port to use (default 8462)</p>
<p>-s <br/> --no-sendfile</p>
<p>Make the network client NOT use sendfile() to transfer data</p>
<p>-o <i>basename</i> <br/> --output=<i>basename</i></p>
<p>Specifies base name for input files. Default is device.blktrace.cpu. Specifying -o - runs in live mode with blkparse (writing data to standard out).</p>
<p>-D <i>dir</i> <br/> --output-dir=<i>dir</i></p>
<p>Prepend <i>file</i> to output file name(s)</p><p>This only works when supplying a single device, or when piping the output via &quot;-o -&quot; with multiple devices.</p> <p>-r <i>rel-path</i> <br/> --relay=<i>rel-path</i></p>
<p>Specifies debugfs mount point</p>
<p>-v <br/> --version</p>
<p>Outputs version</p>
<p>-V <br/> --version</p>
<p>Outputs version</p>
<p>-w <i>seconds</i> <br/> --stopwatch=<i>seconds</i></p>
<p>Sets run time to the number of seconds specified</p>

 <h2>FILTER MASKS</h2>
<p>The following masks may be passed with the <i>-a</i> command line option, multiple filters may be combined via multiple <i>-a</i> command line options.</p>

<p><i>barrier</i>: barrier attribute
<br/>
<i>complete</i>: completed by driver
<br/>
<i>discard</i>: discard / trim traces
<br/>
<i>fs</i>: requests
<br/>
<i>issue</i>: issued to driver
<br/>
<i>pc</i>: packet command events
<br/>
<i>queue</i>: queue operations
<br/>
<i>read</i>: read traces
<br/>
<i>requeue</i>: requeue operations
<br/>
<i>sync</i>: synchronous attribute
<br/>
<i>write</i>: write traces
<br/>
<i>notify</i>: trace messages
<br/>
<i>drv_data</i>: additional driver specific trace</p>

 <h2>REQUEST TYPES</h2>
<p>blktrace distinguishes between two types of block layer requests, file system and SCSI commands. The former are dubbed <b>fs</b> requests, the latter <b>pc</b> requests. File system requests are normal read/write operations, i.e. any type of read or write from a specific disk location at a given size. These requests typically originate from a user process, but they may also be initiated by the vm flushing dirty data to disk or the file system syncing a super or journal block to disk. <b>pc</b> requests are SCSI commands. blktrace sends the command data block as a payload so that blkparse can decode it.</p>

 <h2>EXAMPLES</h2>
<p>To trace the i/o on the device <i>/dev/sda</i> and parse the output to human readable form, use the following command:</p>
<p> <br/> % blktrace -d /dev/sda -o - | blkparse -i -</p>
<p>This same behaviour can be achieve with the convenience script <i>btrace</i>. The command</p>
<p> <br/> % btrace /dev/sda</p>
<p>has exactly the same effect as the previous command. See <i>btrace</i> (8) for more information.</p>
<p>To trace the i/o on a device and save the output for later processing with <i>blkparse</i>, use <i>blktrace</i> like this:</p>
<p> <br/> % blktrace /dev/sda /dev/sdb</p>
<p>This will trace i/o on the devices <i>/dev/sda</i> and <i>/dev/sdb</i> and save the recorded information in the files <i>sda</i> and <i>sdb</i> in the current directory, for the two different devices, respectively. This trace information can later be parsed by the <i>blkparse</i> utility:</p>
<p> <br/> % blkparse sda sdb</p>
<p>which will output the previously recorded tracing information in human readable form to stdout. See <i>blkparse</i> (1) for more information.</p>

 <h2>AUTHORS</h2>
<p>blktrace was written by Jens Axboe, Alan D. Brunelle and Nathan Scott. This man page was created from the blktrace documentation by Bas Zoetekouw.</p>

 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;linux-btrace@vger.kernel.org&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2006 Jens Axboe, Alan D. Brunelle and Nathan Scott. <br/> This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;http://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law. <br/> This manual page was created for Debian by Bas Zoetekouw. It was derived from the documentation provided by the authors and it may be used, distributed and modified under the terms of the GNU General Public License, version 2. <br/> On Debian systems, the text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p>
 <h2>SEE ALSO</h2>
<p>btrace (8), blkparse (1), verify_blkparse (1), blkrawverify (1), btt (1)</p>
