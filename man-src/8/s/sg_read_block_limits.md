---
title: "sg_read_block_limits(8)"
name: "sg_read_block_limits"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_read_block_limits/"
description: "sg_read_block_limits – send SCSI READ BLOCK LIMITS command"
---

<p>sg_read_block_limits – send SCSI READ BLOCK LIMITS command</p> <h2>SYNOPSIS</h2>
<pre><code>sg_read_block_limits [--help] [--hex]
    [--mloi] [--raw] [--readonly] [--verbose]
    [--version] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Send a SCSI READ BLOCK LIMITS command to <i>DEVICE</i> and outputs the response. This command is defined for tape (drives) and its description is found in the SSC documents at https://www.t10.org .</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output response in hex (rather than decode it).</dd> 
<dt><b>-m</b>, <b>--mloi</b></dt> 
<dd>sets the MLOI bit in the READ BLOCK LIMITS command and if that succeeds, prints out the Maximum Logical Object Identifier (MLOI) value. The MLOI bit was introduced in the ssc4r02.pdf draft.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>output response in binary to stdout.</dd> 
<dt><b>-R</b>, <b>--readonly</b></dt> 
<dd>open <i>DEVICE</i> in read-only mode. The default is to open it in read-write mode.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status of sg_read_block_limits is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>EXAMPLES</h2>
<p>It is usually okay to use no options. Here is an invocation (on the first line following the &quot;#&quot; command prompt) followed by some typical output:</p>
<p> <br/> # sg_read_block_limits /dev/st0 <br/> Read Block Limits results: <br/> Minimum block size: 1 byte(s) <br/> Maximum block size: 16777215 byte(s), 16383 KB, 15 MB <br/> Granularity: 0</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2022 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg3_utils(sg3_utils)</b></p>
