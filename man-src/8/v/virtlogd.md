---
title: "virtlogd(8)"
name: "virtlogd"
section: "8"
letter: "v"
url: "/docs/linux/man/8-virtlogd/"
description: "virtlogd – libvirt log management daemon"
---

<p>virtlogd - libvirt log management daemon</p> <h2>SYNOPSIS</h2>
<pre><code>virtlogd [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>virtlogd</b> program is a server side daemon component of the libvirt virtualization management system that is used to manage logs from virtual machine consoles.</p>
<p>This daemon is not used directly by libvirt client applications, rather it is called on their behalf by <b>libvirtd</b>. By maintaining the logs in a standalone daemon, the main libvirtd daemon can be restarted without risk of losing logs. The <b>virtlogd</b> daemon has the ability to re-exec() itself upon receiving SIGUSR1, to allow live upgrades without downtime.</p>
<p>The <b>virtlogd</b> daemon listens for requests on a local Unix domain socket.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Display command line help usage then exit.</p>
<p><b>-d</b>, <b>--daemon</b></p>
<p>Run as a daemon and write PID file.</p>
<p><b>-f</b>, <b>--config</b> <i>FILE</i></p>
<p>Use this configuration file, overriding the default value.</p>
<p><b>-t</b>, <b>--timeout</b> <i>SECONDS</i></p>
<p>Automatically shutdown after <i>SECONDS</i> have elapsed with no active console log.</p>
<p><b>-p</b>, <b>--pid-file</b> <i>FILE</i></p>
<p>Use this name for the PID file, overriding the default value.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Enable output of verbose messages.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version information then exit.</p> <h2>SIGNALS</h2>
<p>On receipt of <b>SIGUSR1</b>, <b>virtlogd</b> will re-exec() its binary, while maintaining all current logs and clients. This allows for live upgrades of the <b>virtlogd</b> service.</p> <h2>FILES</h2> <h3>When run as <i>root</i></h3> <dl> 
<dt>•</dt> 
<dd><b>/etc/libvirt/virtlogd.conf</b></dd>
</dl><p>The default configuration file used by <b>virtlogd</b>, unless overridden on the command line using the <b>-f</b> | <b>--config</b> option.</p> <dl> 
<dt>•</dt> 
<dd><b>/run/libvirt/virtlogd-sock</b></dd>
</dl><p>The sockets <b>virtlogd</b> will use.</p> <dl> 
<dt>•</dt> 
<dd><b>/run/virtlogd.pid</b></dd>
</dl><p>The PID file to use, unless overridden by the <b>-p</b> | <b>--pid-file</b> option.</p> <h3>When run as <i>non-root</i></h3> <dl> 
<dt>•</dt> 
<dd><b>$XDG_CONFIG_HOME/libvirt/virtlogd.conf</b></dd>
</dl><p>The default configuration file used by <b>virtlogd</b>, unless overridden on the command line using the <b>-f</b> | <b>--config</b> option.</p> <dl> 
<dt>•</dt> 
<dd><b>$XDG_RUNTIME_DIR/libvirt/virtlogd-sock</b></dd>
</dl><p>The socket <b>virtlogd</b> will use.</p> <dl> 
<dt>•</dt> 
<dd><b>$XDG_RUNTIME_DIR/libvirt/virtlogd.pid</b></dd>
</dl><p>The PID file to use, unless overridden by the <b>-p</b> | <b>--pid-file</b> option.</p>
<p>If <b>$XDG_CONFIG_HOME</b> is not set in your environment, <b>virtlogd</b> will use <b>$HOME/.config</b></p>
<p>If <b>$XDG_RUNTIME_DIR</b> is not set in your environment, <b>virtlogd</b> will use <b>$HOME/.cache</b></p> <h2>EXAMPLES</h2>
<p>To retrieve the version of <b>virtlogd</b>:</p> 
<pre># virtlogd --version
virtlogd (libvirt) 12.6.0
</pre>
<p>To start <b>virtlogd</b>, instructing it to daemonize and create a PID file:</p> 
<pre># virtlogd -d
# ls -la /run/virtlogd.pid
-rw-r--r-- 1 root root 6 Jul  9 02:40 /run/virtlogd.pid
</pre>
<h2>BUGS</h2>
<p>Please report all bugs you discover. This should be done via either:</p> <dl> 
<dt>1.</dt> 
<dd>the mailing list <p>&lt;https://libvirt.org/contact.html&gt;</p> </dd> 
<dt>2.</dt> 
<dd>the bug tracker <p>&lt;https://libvirt.org/bugs.html&gt;</p> </dd>
</dl><p>Alternatively, you may report bugs to your software distributor / vendor.</p> <h2>AUTHORS</h2>
<p>Please refer to the AUTHORS file distributed with libvirt.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2015 Red Hat, Inc., and the authors listed in the libvirt AUTHORS file.</p> <h2>LICENSE</h2>
<p><b>virtlogd</b> is distributed under the terms of the GNU LGPL v2.1+. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-libvirtd/">libvirtd</a>(8), &lt;https://libvirt.org/&gt;</p>
