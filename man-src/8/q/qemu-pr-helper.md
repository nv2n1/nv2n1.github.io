---
title: "qemu-pr-helper(8)"
name: "qemu-pr-helper"
section: "8"
letter: "q"
url: "/docs/linux/man/8-qemu-pr-helper/"
description: "qemu-pr-helper – QEMU persistent reservation helper"
---

<p>qemu-pr-helper – QEMU persistent reservation helper</p> <h2>SYNOPSIS</h2>
<pre><code>qemu-pr-helper [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>Implements the persistent reservation helper for QEMU.</p>
<p>SCSI persistent reservations allow restricting access to block devices to specific initiators in a shared storage setup. When implementing clustering of virtual machines, it is a common requirement for virtual machines to send persistent reservation SCSI commands. However, the operating system restricts sending these commands to unprivileged programs because incorrect usage can disrupt regular operation of the storage fabric. QEMU's SCSI passthrough devices <b>scsi-block</b> and <b>scsi-generic</b> support passing guest persistent reservation requests to a privileged external helper program. <b>qemu-pr-helper</b> is that external helper; it creates a listener socket which will accept incoming connections for communication with QEMU.</p>
<p>If you want to run VMs in a setup like this, this helper should be started as a system service, and you should read the QEMU manual section on &quot;persistent reservation managers&quot; to find out how to configure QEMU to connect to the socket created by <b>qemu-pr-helper</b>.</p>
<p>After connecting to the socket, <b>qemu-pr-helper</b> can optionally drop root privileges, except for those capabilities that are needed for its operation.</p>
<p><b>qemu-pr-helper</b> can also use the systemd socket activation protocol. In this case, the systemd socket unit should specify a Unix stream socket, like this:</p> 
<pre>[Socket]
ListenStream=/var/run/qemu-pr-helper.sock
</pre>
<h2>OPTIONS</h2> <dl> 
<dt><b>-d, --daemon</b></dt> 
<dd>run in the background (and create a PID file)</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>decrease verbosity</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>increase verbosity</dd>
</dl><dl> 
<dt><b>-f, --pidfile=PATH</b></dt> 
<dd>PID file when running as a daemon. By default the PID file is created in the system runtime state directory, for example <b>/var/run/qemu-pr-helper.pid</b>.</dd>
</dl><dl> 
<dt><b>-k, --socket=PATH</b></dt> 
<dd>path to the socket. By default the socket is created in the system runtime state directory, for example <b>/var/run/qemu-pr-helper.sock</b>.</dd>
</dl><dl> 
<dt><b>-T, --trace [[enable=]PATTERN][,events=FILE][,file=FILE]</b></dt> 
<dd>Specify tracing options. <p><b>[enable=]PATTERN</b></p> </dd>
</dl> <p>Immediately enable events matching <i>PATTERN</i> (either event name or a globbing pattern). This option is only available if QEMU has been compiled with the <b>simple</b>, <b>log</b> or <b>ftrace</b> tracing backend. To specify multiple events or patterns, specify the <b>-trace</b> option multiple times.</p><p>Use <b>-trace help</b> to print a list of names of trace points.</p>
<p><b>events=FILE</b></p> <p>Immediately enable events listed in <i>FILE</i>. The file must contain one event name (as listed in the <b>trace-events-all</b> file) per line; globbing patterns are accepted too. This option is only available if QEMU has been compiled with the <b>simple</b>, <b>log</b> or <b>ftrace</b> tracing backend.</p><p><b>file=FILE</b></p> <p>Log output traces to <i>FILE</i>. This option is only available if QEMU has been compiled with the <b>simple</b> tracing backend.</p><dl> 
<dt><b>-u, --user=USER</b></dt> 
<dd>user to drop privileges to</dd>
</dl><dl> 
<dt><b>-g, --group=GROUP</b></dt> 
<dd>group to drop privileges to</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display a help message and exit.</dd>
</dl><dl> 
<dt><b>-V, --version</b></dt> 
<dd>Display version information and exit.</dd>
</dl><h2>Copyright</h2>
<p>2026, The QEMU Project Developers</p>
