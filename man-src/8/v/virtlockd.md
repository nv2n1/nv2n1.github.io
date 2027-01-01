---
title: "virtlockd(8)"
name: "virtlockd"
section: "8"
letter: "v"
url: "/docs/linux/man/8-virtlockd/"
description: "virtlockd – libvirt lock management daemon"
---

<p>virtlockd - libvirt lock management daemon</p> <h2>SYNOPSIS</h2>
<pre><code>virtlockd [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>virtlockd</b> program is a server side daemon component of the libvirt virtualization management system that is used to manage locks held against virtual machine resources, such as their disks.</p>
<p>This daemon is not used directly by libvirt client applications, rather it is called on their behalf by <b>libvirtd</b>. By maintaining the locks in a standalone daemon, the main libvirtd daemon can be restarted without risk of losing locks. The <b>virtlockd</b> daemon has the ability to re-exec() itself upon receiving SIGUSR1, to allow live upgrades without downtime.</p>
<p>The <b>virtlockd</b> daemon listens for requests on a local Unix domain socket.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Display command line help usage then exit.</p>
<p><b>-d</b>, <b>--daemon</b></p>
<p>Run as a daemon and write PID file.</p>
<p><b>-f</b>, <b>--config</b> <i>FILE</i></p>
<p>Use this configuration file, overriding the default value.</p>
<p><b>-t</b>, <b>--timeout</b> <i>SECONDS</i></p>
<p>Automatically shutdown after <i>SECONDS</i> have elapsed with no active client or lock.</p>
<p><b>-p</b>, <b>--pid-file</b> <i>FILE</i></p>
<p>Use this name for the PID file, overriding the default value.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Enable output of verbose messages.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version information then exit.</p> <h2>SIGNALS</h2>
<p>On receipt of <b>SIGUSR1</b>, <b>virtlockd</b> will re-exec() its binary, while maintaining all current locks and clients. This allows for live upgrades of the <b>virtlockd</b> service.</p> <h2>FILES</h2> <h3>When run as <i>root</i></h3> <dl> 
<dt>•</dt> 
<dd><b>/etc/libvirt/virtlockd.conf</b></dd>
</dl><p>The default configuration file used by <b>virtlockd</b>, unless overridden on the command line using the <b>-f</b> | <b>--config</b> option.</p> <dl> 
<dt>•</dt> 
<dd><b>/run/libvirt/virtlockd-sock</b></dd>
</dl><p>The sockets <b>virtlockd</b> will use.</p> <dl> 
<dt>•</dt> 
<dd><b>/run/virtlockd.pid</b></dd>
</dl><p>The PID file to use, unless overridden by the <b>-p</b> | <b>--pid-file</b> option.</p> <h3>When run as <i>non-root</i></h3> <dl> 
<dt>•</dt> 
<dd><b>$XDG_CONFIG_HOME/libvirt/virtlockd.conf</b></dd>
</dl><p>The default configuration file used by <b>virtlockd</b>, unless overridden on the command line using the <b>-f</b> | <b>--config</b> option.</p> <dl> 
<dt>•</dt> 
<dd><b>$XDG_RUNTIME_DIR/libvirt/virtlockd-sock</b></dd>
</dl><p>The socket <b>virtlockd</b> will use.</p> <dl> 
<dt>•</dt> 
<dd><b>$XDG_RUNTIME_DIR/libvirt/virtlockd.pid</b></dd>
</dl><p>The PID file to use, unless overridden by the <b>-p</b> | <b>--pid-file</b> option.</p>
<p>If <b>$XDG_CONFIG_HOME</b> is not set in your environment, <b>virtlockd</b> will use <b>$HOME/.config</b></p>
<p>If <b>$XDG_RUNTIME_DIR</b> is not set in your environment, <b>virtlockd</b> will use <b>$HOME/.cache</b></p> <h2>EXAMPLES</h2>
<p>To retrieve the version of <b>virtlockd</b>:</p> 
<pre># virtlockd --version
virtlockd (libvirt) 12.6.0
</pre>
<p>To start <b>virtlockd</b>, instructing it to daemonize and create a PID file:</p> 
<pre># virtlockd -d
# ls -la /run/virtlockd.pid
-rw-r--r-- 1 root root 6 Jul  9 02:40 /run/virtlockd.pid
</pre>
<h2>BUGS</h2>
<p>Please report all bugs you discover. This should be done via either:</p> <dl> 
<dt>1.</dt> 
<dd>the mailing list <p>&lt;https://libvirt.org/contact.html&gt;</p> </dd> 
<dt>2.</dt> 
<dd>the bug tracker <p>&lt;https://libvirt.org/bugs.html&gt;</p> </dd>
</dl><p>Alternatively, you may report bugs to your software distributor / vendor.</p> <h2>AUTHORS</h2>
<p>Please refer to the AUTHORS file distributed with libvirt.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2013 Red Hat, Inc., and the authors listed in the libvirt AUTHORS file.</p> <h2>LICENSE</h2>
<p><b>virtlockd</b> is distributed under the terms of the GNU LGPL v2.1+. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-libvirtd/">libvirtd</a>(8), &lt;https://libvirt.org/&gt;</p>
