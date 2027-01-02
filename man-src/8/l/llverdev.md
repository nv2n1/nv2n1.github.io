---
title: "llverdev(8)"
name: "llverdev"
section: "8"
letter: "l"
url: "/docs/linux/man/8-llverdev/"
description: "llverdev – verify a block device is functioning properly over its full size"
---

<p>llverdev – verify a block device is functioning properly over its full size</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>llverdev</code></td> <td>[<b>-c</b> <i>CHUNKSIZE</i>] [<b>-f</b>] [<b>-h</b>] [<b>-o</b> <i>OFFSET_KB</i>] [<b>-l</b>] [<b>-p</b>] [<b>-r</b>] [<b>-s</b> <i>SIZE_MB</i>] [<b>-t</b> <i>TIMESTAMP</i>] [<b>-v</b>] [<b>-w</b>] <i>DEVICE</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Sometimes kernel drivers or hardware devices have bugs that prevent them from accessing the full device size correctly, or possibly have bad sectors on disk or other problems which prevent proper data storage. There are often defects associated with major system boundaries such as 2^32 bytes, 2^31 sectors, 2^31 blocks, 2^32 blocks, etc.</p>
<p>The <b>llverdev</b> tool will write and verify a unique test pattern across the entire device in order to ensure that not only is data accessible after it was written, but also that data written to one part of the disk is not overwriting data on another part of the disk.</p>
<p>It is expected that llverdev tool will be run on large size devices (TB), so it is always better to run llverdev tool in verbose mode, so that one can easily restart device testing from the point at which it had stopped.</p>
<p>Running a full verification can be time consuming for very large devices, so it is advisable to start with a partial verification to ensure the device is minimally sane before investing the time in a full verification.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--chunksize</b> <i>CHUNK_MB</i></dt> 
<dd>IO chunk size in megabytes (default=1), with optional KMG suffix.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>force test to run without confirmation that the device will be overwritten and all data therein will be permanently destroyed.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display a brief help message.</dd> 
<dt><b>-l</b>, <b>--long</b></dt> 
<dd>Run a full check, writing and then reading and verifying every block on the disk.</dd> 
<dt><b>-o</b>, <b>--offset</b> <i>OFFSET_KB</i></dt> 
<dd>offset of IO start in kilobytes (default=0), with optional KMGTP suffix.</dd> 
<dt><b>-p</b>, <b>--partial</b></dt> 
<dd>Run a partial check, only doing periodic checks across the device (1GB steps).</dd> 
<dt><b>-r</b>, <b>--read</b></dt> 
<dd>Run test in read (verify) mode only, after having run the test in <b>-w</b> mode previously.</dd> 
<dt><b>-s</b>, <b>--size</b> <i>SIZE_MB</i></dt> 
<dd>device or file size in megabytes to use for the test, with optional KMGTP suffix. If unspecified, use the actual device or file size (or write until an error is hit if 0).</dd> 
<dt><b>-t</b>, <b>--timestamp</b> <i>TIMESTAMP</i></dt> 
<dd>Set test start time as printed at the start of a previously interrupted test to ensure that the validation data is the same across the whole filesystem (default=current time())</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Run test in verbose mode, listing each read and write operation.</dd> 
<dt><b>-w</b>, <b>--write</b></dt> 
<dd>Run test in write (test-pattern) mode (default run both read and write)</dd>
</dl> <h2>EXAMPLES</h2>
<p>Run a partial device verification on <b>/dev/sda</b>:</p> <pre><b># llverdev -v -p /dev/sda</b>
llverdev: permanently overwrite all data on /dev/sda (yes/no)? y
llverdev: /dev/sda is 4398046511104 bytes (4096.0 GB) in size
Timestamp: 1009839028
Current write offset:        4096 kB
</pre> <p>Continue an interrupted verification at offset <b>4096</b>kB from the start of the device, using the same timestamp as the previous run:</p> <pre><b># llverdev -f -v -p --offset=4096 --timestamp=1009839028 /dev/sda</b>
llverdev: /dev/sda is 4398046511104 bytes (4096.0 GB) in size
Timestamp: 1009839028
write complete
read complete
</pre> <h2>AVAILABILITY</h2>
<p><b>llverdev</b> is part of the <b>lustre</b>(7) filesystem package since release 1.4.0</p> <h2>SEE ALSO</h2>
<p><b>llverfs</b>(8)</p>
