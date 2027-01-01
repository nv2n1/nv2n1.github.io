---
title: "qemu-ga(8)"
name: "qemu-ga"
section: "8"
letter: "q"
url: "/docs/linux/man/8-qemu-ga/"
description: "qemu-ga – QEMU Guest Agent"
---

<p>qemu-ga – QEMU Guest Agent</p> <h2>SYNOPSIS</h2>
<pre><code>qemu-ga [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The QEMU Guest Agent is a daemon intended to be run within virtual machines. It allows the hypervisor host to perform various operations in the guest, such as:</p> <ul> <li>get information from the guest</li> <li>set the guest's system time</li> <li>read/write a file</li> <li>sync and freeze the filesystems</li> <li>suspend the guest</li> <li>reconfigure guest local processors</li> <li>set user's password</li> <li>...</li>
</ul><p>qemu-ga will read a system configuration file on startup (located at <b>/etc/qemu</b><b>/qemu-ga.conf</b> by default), then parse remaining configuration options on the command line. For the same key, the last option wins, but the lists accumulate (see below for configuration file format).</p>
<p>If an allowed RPCs list is defined in the configuration, then all RPCs will be blocked by default, except for the allowed list.</p>
<p>If a blocked RPCs list is defined in the configuration, then all RPCs will be allowed by default, except for the blocked list.</p>
<p>If both allowed and blocked RPCs lists are defined in the configuration, then all RPCs will be blocked by default, then the allowed list will be applied, followed by the blocked list.</p>
<p>While filesystems are frozen, all except for a designated safe set of RPCs will blocked, regardless of what the general configuration declares.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-c, --config=PATH</b></dt> 
<dd>Configuration file path (the default is <b>/etc/qemu</b><b>/qemu-ga.conf</b>, unless overridden by the QGA_CONF environment variable)</dd>
</dl><dl> 
<dt><b>-m, --method=METHOD</b></dt> 
<dd>Transport method: one of <b>unix-listen</b>, <b>virtio-serial</b>, or <b>isa-serial</b>, or <b>vsock-listen</b> (<b>virtio-serial</b> is the default).</dd>
</dl><dl> 
<dt><b>-p, --path=PATH</b></dt> 
<dd>Device/socket path (the default for virtio-serial is <b>/dev/virtio-ports/org.qemu.guest_agent.0</b>, the default for isa-serial is <b>/dev/ttyS0</b>). Socket addresses for vsock-listen are written as <b>&lt;cid&gt;:&lt;port&gt;</b>.</dd>
</dl><dl> 
<dt><b>-l, --logfile=PATH</b></dt> 
<dd>Set log file path (default is stderr).</dd>
</dl><dl> 
<dt><b>-f, --pidfile=PATH</b></dt> 
<dd>Specify pid file (default is <b>/var/run/qemu-ga.pid</b>).</dd>
</dl><dl> 
<dt><b>-F, --fsfreeze-hook=PATH</b></dt> 
<dd>Enable fsfreeze hook. Accepts an optional argument that specifies script to run on freeze/thaw. Script will be called with 'freeze'/'thaw' arguments accordingly (default is <b>/etc/qemu</b><b>/fsfreeze-hook</b>). If using -F with an argument, do not follow -F with a space (for example: <b>-F/var/run/fsfreezehook.sh</b>).</dd>
</dl><dl> 
<dt><b>-t, --statedir=PATH</b></dt> 
<dd>Specify the directory to store state information (absolute paths only, default is <b>/var/run</b>).</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Log extra debugging information.</dd>
</dl><dl> 
<dt><b>-V, --version</b></dt> 
<dd>Print version information and exit.</dd>
</dl><dl> 
<dt><b>-d, --daemon</b></dt> 
<dd>Daemonize after startup (detach from terminal).</dd>
</dl><dl> 
<dt><b>-b, --block-rpcs=LIST</b></dt> 
<dd>Comma-separated list of RPCs to disable (no spaces, use <b>--block-rpcs=help</b> to list available RPCs).</dd>
</dl><dl> 
<dt><b>-a, --allow-rpcs=LIST</b></dt> 
<dd>Comma-separated list of RPCs to enable (no spaces, use <b>--allow-rpcs=help</b> to list available RPCs).</dd>
</dl><dl> 
<dt><b>-D, --dump-conf</b></dt> 
<dd>Dump the configuration in a format compatible with <b>qemu-ga.conf</b> and exit.</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display this help and exit.</dd>
</dl><h2>FILES</h2>
<p>The syntax of the <b>qemu-ga.conf</b> configuration file follows the Desktop Entry Specification, here is a quick summary: it consists of groups of key-value pairs, interspersed with comments.</p> 
<pre># qemu-ga configuration sample
[general]
daemonize = 0
pidfile = /var/run/qemu-ga.pid
verbose = 0
method = virtio-serial
path = /dev/virtio-ports/org.qemu.guest_agent.0
statedir = /var/run
</pre>
<p>The list of keys follows the command line options:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Key</td> <td>Key type</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">daemon</td> <td>boolean</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">method</td> <td>string</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">path</td> <td>string</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">logfile</td> <td>string</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">pidfile</td> <td>string</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">fsfreeze-hook</td> <td>string</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">statedir</td> <td>string</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">verbose</td> <td>boolean</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">block-rpcs</td> <td>string list</td> </tr> <tr> <td style="border-right-style: solid;">allow-rpcs</td> <td>string list</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-qemu/">qemu</a>(1)</b></p> <h2>Author</h2>
<p>Michael Roth &lt;mdroth@linux.vnet.ibm.com&gt;</p> <h2>Copyright</h2>
<p>2026, The QEMU Project Developers</p>
