---
title: "rmt-tar(8)"
name: "rmt-tar"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rmt-tar/"
description: "rmt – remote magnetic tape server"
---

<p>rmt – remote magnetic tape server</p> <h2>SYNOPSIS</h2>
<pre><code>rmt</code></pre><h2>DESCRIPTION</h2>
<p><b>Rmt</b> provides remote access to files and devices for <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1), <b><a href="/docs/linux/man/1-cpio/">cpio</a></b>(1), and similar backup utilities. It is normally called by running <b><a href="/docs/linux/man/1-rsh/">rsh</a></b>(1) or <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) to the remote machine, optionally using a different login name if one is supplied.</p>
<p>The calling program communicates with <b>rmt</b> by sending requests on its standard input and reading replies from the standard output. A request consists of a request letter followed by an argument (if required) and a newline character. Additional data, if any, are sent after the newline. On success, <b>rmt</b> returns</p>
<p> <br/> <b>A</b><i>number</i><b>\n</b></p>
<p>where <i>number</i> is an ASCII representation of a decimal return code. Additional data are returned after this line. On error, the following response is returned:</p>
<p> <br/> <b>E</b><i>errno</i><b>\n</b><i>error-message</i><b>\n</b></p>
<p>where <i>errno</i> is one of the system error codes, as described in <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3), and <i>error-message</i> is a one-line human-readable description of the error, as printed by <b><a href="/docs/linux/man/3-perror/">perror</a></b>(3).</p>
<p>Available commands and possible responses are discussed in detail in the subsequent section.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>O</b><i>device</i><b>\n</b><i>flags</i><b>\n</b></dt> 
<dd>Opens the <i>device</i> with given <i>flags</i>. If a device had already been opened, it is closed before opening the new one. <p><b>Arguments</b></p> </dd>
</dl> <dl> 
<dt><i>device</i></dt> 
<dd>The name of the device to open.</dd> 
<dt><i>flags</i></dt> 
<dd>Flags for <b><a href="/docs/linux/man/2-open/">open</a></b>(2): a decimal number, or any valid <b>O_*</b> constant from <b>fcntl.h</b> (the initial <b>O_</b> may be omitted), or a bitwise or (using <b>|</b>) of any number of these, e.g.: <br/> <pre>576
64|512
CREAT|TRUNC
    </pre> </dd>
</dl>
<p>In addition, a combined form is also allowed, i.e. a decimal mode followed by its symbolic representation. In this case the symbolic representation is given preference.</p>
<p><b>Reply</b></p>
<p><b>A0\n</b> on success.</p>
<p><b>Extensions</b></p>
<p>BSD version allows only decimal number as <i>flags</i>.</p> <dl> 
<dt><b>C</b>[<i>device</i>]<b>\n</b></dt> 
<dd>Close the currently open device.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 
<dd>Any arguments are silently ignored.</dd> 
<dt><b>Reply</b></dt> 
<dd><b>A0\n</b> on success.</dd>
</dl> <dl> 
<dt><b>L</b><i>whence</i><b>\n</b><i>offset</i><b>\n</b></dt> 

</dl>
<p>Performs an <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2) on the currently open device with the specified parameters.</p><dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt><i>whence</i></dt> 
<dd>Where to measure offset from. Valid values are:  <pre>	0, SET, SEEK_SET	seek from the file beginning
	1, CUR, SEEK_CUR	seek from the current location
	2, END, SEEK_END	seek from the file end</pre> </dd>
</dl> <dl> 
<dt><b>Reply</b></dt> 
<dd><b>A</b><i>offset</i><b>\n</b> on success. The <i>offset</i> is the new offset in file.</dd> 
<dt><b>Extensions</b></dt> 
<dd>BSD version allows only 0,1,2 as <i>whence</i>.</dd>
</dl> <dl> 
<dt><b>R</b><i>count</i><b>\n</b></dt> 
<dd>Read <i>count</i> bytes of data from the current device.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt><i>count</i></dt> 
<dd>number of bytes to read.</dd>
</dl> <dl> 
<dt><b>Reply</b></dt> 
<dd>On success: <p> <br/> <b>A</b><i>rdcount</i><b>\n</b></p> <p>followed by <i>rdcount</i> bytes of data read from the device.</p> </dd>
</dl> <dl> 
<dt><b>W</b><i>count</i><b>\n</b></dt> 
<dd>Writes data onto the current device. The command is followed by <i>count</i> bytes of input data.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt><i>count</i></dt> 
<dd>Number of bytes to write.</dd>
</dl> <dl> 
<dt><b>Reply</b></dt> 
<dd>On success: <b>A</b><i>wrcount</i><b>\n</b>, where <i>wrcount</i> is the number of bytes actually written.</dd>
</dl> <dl> 
<dt><b>I</b><i>opcode</i><b>\n</b><i>count</i><b>\n</b></dt> 
<dd>Perform a <b>MTIOCOP</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) command with the specified paramedters.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt><i>opcode</i></dt> 
<dd><b>MTIOCOP</b> operation code.</dd> 
<dt><i>count</i></dt> 
<dd>mt_count.</dd>
</dl> <dl> 
<dt><b>Reply</b></dt> 
<dd>On success: <b>A0\n</b>.</dd>
</dl> <dl> 
<dt><b>S\n</b></dt> 
<dd>Returns the status of the currently open device, as obtained from a <b>MTIOCGET</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) call.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 
<dd>None</dd> 
<dt><b>Reply</b></dt> 
<dd>On success: <b>A</b><i>count</i><b>\n</b> followed by <i>count</i> bytes of data.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tar/">tar</a></b>(1).</p> <h2>BUGS</h2>
<p>Using this utility as a general-purpose remote file access tool is discouraged.</p> <h2>BUG REPORTS</h2>
<p>Report bugs to &lt;bug-tar@gnu.org&gt;.</p> <h2>HISTORY</h2>
<p>The <b>rmt</b> command appeared in 4.2BSD. The GNU <b>rmt</b> is written from scratch, using the BSD specification.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013, 2018 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
