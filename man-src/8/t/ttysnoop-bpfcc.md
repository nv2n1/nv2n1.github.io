---
title: "ttysnoop-bpfcc(8)"
name: "ttysnoop-bpfcc"
section: "8"
letter: "t"
url: "/docs/linux/man/8-ttysnoop-bpfcc/"
description: "ttysnoop – Watch output from a tty or pts device. Uses Linux eBPF/bcc."
---

<p>ttysnoop – Watch output from a tty or pts device. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>ttysnoop [-h] [-C] device</code></pre><h2>DESCRIPTION</h2>
<p>ttysnoop watches a tty or pts device, and prints the same output that is appearing on that device. It can be used to mirror the output from a shell session, or the system console.</p>
<p>This works by use of kernel dynamic tracing of the tty_write() function. This tool will need updating in case that kernel function changes in a future kernel version.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-C</dt> 
<dd>Don't clear the screen.</dd> 
<dt>-s SIZE , --datasize SIZE</dt> 
<dd>Size of the transmitting buffer (default 256).</dd> 
<dt>-c COUNT, --datacount COUNT</dt> 
<dd>Number of times ttysnop checks for SIZE bytes of data (default 16).</dd> 
<dt>device</dt> 
<dd>Either a path to a tty device (eg, /dev/tty0) or a pts number (eg, the &quot;3&quot; from /dev/pts/3).</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Snoop output from /dev/pts/2</dt> 
<dd># <b>ttysnoop /dev/pts/2</b></dd> 
<dt>Snoop output from /dev/pts/2 (shortcut)</dt> 
<dd># <b>ttysnoop 2</b></dd> 
<dt>Snoop output from the system console</dt> 
<dd># <b>ttysnoop /dev/console</b></dd> 
<dt>Snoop output from /dev/tty0</dt> 
<dd># <b>ttysnoop /dev/tty0</b></dd>
</dl> <h2>OVERHEAD</h2>
<p>As the rate of tty_write() is expected to be very low (&lt;100/s), the overhead of this tool is expected to be negligible.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>opensnoop(1)</p>
