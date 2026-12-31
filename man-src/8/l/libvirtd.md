---
title: "libvirtd(8)"
name: "libvirtd"
section: "8"
letter: "l"
url: "/docs/linux/man/8-libvirtd/"
description: "libvirtd – libvirt management daemon"
---

<p>libvirtd - libvirt management daemon</p> <h2>SYNOPSIS</h2>
<pre><code>libvirtd [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libvirtd</b> program is the server side daemon component of the libvirt virtualization management system.</p>
<p>This daemon runs on host servers and performs required management tasks for virtualized guests. This includes activities such as starting, stopping and migrating guests between host servers, configuring and manipulating networking, and managing storage for use by guests.</p>
<p>The libvirt client libraries and utilities connect to this daemon to issue tasks and collect information about the configuration and resources of the host system and guests.</p>
<p>By default, the <b>libvirtd</b> daemon listens for requests on a local Unix domain socket. Using the <b>-l</b> | <b>--listen</b> command line option, the <b>libvirtd</b> daemon can be instructed to additionally listen on a TCP/IP socket. The TCP/IP socket to use is defined in the <b>libvirtd</b> configuration file.</p>
<p>Restarting <b>libvirtd</b> does not impact running guests. Guests continue to operate and will be picked up automatically if their XML configuration has been defined. Any guests whose XML configuration has not been defined will be lost from the configuration.</p> <h2>SYSTEM SOCKET ACTIVATION</h2>
<p>The <b>libvirtd</b> daemon is capable of starting in two modes.</p>
<p>In the traditional mode, it will create and listen on UNIX sockets itself. If the <b>--listen</b> parameter is given, it will also listen on TCP/IP socket(s), according to the <b>listen_tcp</b> and <b>listen_tls</b> options in <b>/etc/libvirt/libvirtd.conf</b></p>
<p>In socket activation mode, it will rely on systemd to create and listen on the UNIX, and optionally TCP/IP, sockets and pass them as pre-opened file descriptors. In this mode, it is not permitted to pass the <b>--listen</b> parameter, and most of the socket related config options in <b>/etc/libvirt/libvirtd.conf</b> will no longer have any effect. To enable TCP or TLS sockets use either</p> 
<pre>$ systemctl start libvirtd-tls.socket
</pre>
<p>Or</p> 
<pre>$ systemctl start libvirtd-tcp.socket
</pre>
<p>Socket activation mode is generally the default when running on a host OS that uses systemd. To revert to the traditional mode, all the socket unit files must be masked:</p> 
<pre>$ systemctl mask libvirtd.socket libvirtd-ro.socket \
   libvirtd-admin.socket libvirtd-tls.socket libvirtd-tcp.socket
</pre>
<p>On top of that make sure that the --timeout argument is not used for the daemon since it would not be started upon any later connection.</p>
<p>If using libvirt-guests service then the ordering for that service needs to be adapted so that it is ordered after the service unit instead of the socket unit. Since dependencies and ordering cannot be changed with drop-in overrides, the whole libvirt-guests unit file needs to be changed. In order to preserve such change copy the installed <b>/usr/lib/systemd/system/libvirt-guests.service</b> to <b>/etc/systemd/system/libvirt-guests.service</b> and make the change there, specifically make sure the <b>After=</b> ordering mentions <b>libvirtd.service</b> and not <b>libvirtd.socket</b>:</p> 
<pre>[Unit]
After=libvirtd.service
</pre>
<h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Display command line help usage then exit.</p>
<p><b>-d</b>, <b>--daemon</b></p>
<p>Run as a daemon &amp; write PID file.</p>
<p><b>-f</b>, <b>--config *FILE*</b></p>
<p>Use this configuration file, overriding the default value.</p>
<p><b>-l</b>, <b>--listen</b></p>
<p>Listen for TCP/IP connections. This should not be set if using systemd socket activation. Instead activate the <b>libvirtd-tls.socket</b> or <b>libvirtd-tcp.socket</b> unit files.</p>
<p><b>-p</b>, <b>--pid-file *FILE*</b></p>
<p>Use this name for the PID file, overriding the default value.</p>
<p><b>-t</b>, <b>--timeout *SECONDS*</b></p>
<p>Exit after timeout period (in seconds), provided there are neither any client connections nor any running domains.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Enable output of verbose messages.</p>
<p><b>--version</b></p>
<p>Display version information then exit.</p> <h2>SIGNALS</h2>
<p>On receipt of <b>SIGHUP</b> <b>libvirtd</b> will reload its configuration.</p> <h2>FILES</h2> <h3>When run as <i>root</i></h3> <dl> 
<dt>•</dt> 
<dd><b>/etc/libvirt/libvirtd.conf</b></dd>
</dl><p>The default configuration file used by <b>libvirtd</b>, unless overridden on the command line using the <b>-f</b> | <b>--config</b> option.</p>
<p>Depending on what driver is installed, then the following files are also read:</p> <ul> <li><b>/etc/libvirt/qemu.conf</b> for the QEMU driver</li> <li><b>/etc/libvirt/lxc.conf</b> for the LXC driver</li> <li><b>/etc/libvirt/libxl.conf</b> for the libxl driver</li>
</ul><p>These files contain various knobs and default values for virtual machines created within their respective drivers, and offer a way to override the built in defaults, for instance (but not limited to): paths to various supplementary binaries, TLS certificates location, graphical consoles configuration and others. Location of neither of these files can be overridden by any command line switch.</p> <ul> <li><b>/run/libvirt/libvirt-sock</b></li> <li><b>/run/libvirt/libvirt-sock-ro</b></li>
</ul><p>The sockets <b>libvirtd</b> will use.</p> <dl> 
<dt>•</dt> 
<dd><b>/etc/pki/CA/cacert.pem</b></dd>
</dl><p>The TLS <b>Certificate Authority</b> certificate <b>libvirtd</b> will use.</p> <dl> 
<dt>•</dt> 
<dd><b>/etc/pki/libvirt/servercert.pem</b></dd>
</dl><p>The TLS <b>Server</b> certificate <b>libvirtd</b> will use.</p> <dl> 
<dt>•</dt> 
<dd><b>/etc/pki/libvirt/private/serverkey.pem</b></dd>
</dl><p>The TLS <b>Server</b> private key <b>libvirtd</b> will use.</p> <dl> 
<dt>•</dt> 
<dd><b>/run/libvirtd.pid</b></dd>
</dl><p>The PID file to use, unless overridden by the <b>-p</b> | <b>--pid-file</b> option.</p> <h3>When run as <i>non-root</i></h3> <dl> 
<dt>•</dt> 
<dd><b>$XDG_CONFIG_HOME/libvirt/libvirtd.conf</b></dd>
</dl><p>The default configuration file used by <b>libvirtd</b>, unless overridden on the command line using the <b>-f``|</b>--config`` option.</p>
<p>If QEMU driver is installed, then the following file is also read:</p> <dl> 
<dt>•</dt> 
<dd><b>$XDG_CONFIG_HOME/libvirt/qemu.conf</b></dd>
</dl><p>If the file exists, it can contain various knobs and default values for virtual machines created within QEMU driver, and offers a way to override the built in defaults, for instance (but not limited to): paths to various supplementary binaries, TLS certificates location, graphical consoles configuration and others. Location of this file can't be overridden by any command line switch.</p> <dl> 
<dt>•</dt> 
<dd><b>$XDG_RUNTIME_DIR/libvirt/libvirt-sock</b></dd>
</dl><p>The socket <b>libvirtd</b> will use.</p> <dl> 
<dt>•</dt> 
<dd><b>$HOME/.pki/libvirt/cacert.pem</b></dd>
</dl><p>The TLS <b>Certificate Authority</b> certificate <b>libvirtd</b> will use.</p> <dl> 
<dt>•</dt> 
<dd><b>$HOME/.pki/libvirt/servercert.pem</b></dd>
</dl><p>The TLS <b>Server</b> certificate <b>libvirtd</b> will use.</p> <dl> 
<dt>•</dt> 
<dd><b>$HOME/.pki/libvirt/serverkey.pem</b></dd>
</dl><p>The TLS <b>Server</b> private key <b>libvirtd</b> will use.</p> <dl> 
<dt>•</dt> 
<dd><b>$XDG_RUNTIME_DIR/libvirt/libvirtd.pid</b></dd>
</dl><p>The PID file to use, unless overridden by the <b>-p``|</b>--pid-file`` option.</p>
<p>If <b>$XDG_CONFIG_HOME</b> is not set in your environment, <b>libvirtd</b> will use <b>$HOME/.config</b></p>
<p>If <b>$XDG_RUNTIME_DIR</b> is not set in your environment, <b>libvirtd</b> will use <b>$HOME/.cache</b></p> <h2>EXAMPLES</h2>
<p>To retrieve the version of <b>libvirtd</b>:</p> 
<pre># libvirtd --version
libvirtd (libvirt) 12.6.0
</pre>
<p>To start <b>libvirtd</b>, instructing it to daemonize and create a PID file:</p> 
<pre># libvirtd -d
# ls -la /run/libvirtd.pid
-rw-r--r-- 1 root root 6 Jul  9 02:40 /run/libvirtd.pid
</pre>
<h2>BUGS</h2>
<p>Please report all bugs you discover. This should be done via either:</p> <dl> 
<dt>1.</dt> 
<dd>the mailing list <p>&lt;https://libvirt.org/contact.html&gt;</p> </dd> 
<dt>2.</dt> 
<dd>the bug tracker <p>&lt;https://libvirt.org/bugs.html&gt;</p> </dd>
</dl><p>Alternatively, you may report bugs to your software distributor / vendor.</p> <h2>AUTHORS</h2>
<p>Please refer to the AUTHORS file distributed with libvirt.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2012 Red Hat, Inc., and the authors listed in the libvirt AUTHORS file.</p> <h2>LICENSE</h2>
<p><b>libvirtd</b> is distributed under the terms of the GNU LGPL v2.1+. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-virsh/">virsh</a>(1), <a href="/docs/linux/man/1-virt-install/">virt-install</a>(1), <a href="/docs/linux/man/1-virt-xml-validate/">virt-xml-validate</a>(1), <a href="/docs/linux/man/1-virt-top/">virt-top</a>(1), <a href="/docs/linux/man/1-virt-df/">virt-df</a>(1), &lt;https://libvirt.org/&gt;</p>
