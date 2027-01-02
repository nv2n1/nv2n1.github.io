---
title: "mdnsd(8)"
name: "mdnsd"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mdnsd/"
description: "mdnsd – small multicast DNS daemon"
---

<p><code>mdnsd</code> – small multicast DNS daemon</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mdnsd</code></td> <td>[<code>-hnsv</code>] [<code>-g</code> <var>GROUP</var>] [<code>-H</code> <var>NAME</var>] [<code>-i</code> <var>IFACE</var>] [<code>-l</code> <var>LEVEL</var>] [<code>-p</code> <var>FILE</var>] [<code>-t</code> <var>TTL</var>] [<code>-u</code> <var>USER</var>] [<var>PATH</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mdnsd</code> is a small mDNS-SD daemon for UNIX like systems. It is based on an original implementation made by Jeremie Miller in 2003. Multicast DNS is an open standard defined in RFC6762, with service discovery (-SD) in RFC6763, commonly known to end-users as Bonjour or Avahi, depending on the operating system.</p>
<p><code>mdnsd</code> reads service definitions of services to announce from /etc/mdns.d/*.service, a different path may be given on the command line, which can be a directory or a single service file.</p>
<p><code>mdnsd</code> by default runs on all multicast capable interfaces on a system, over both IPv4 and IPv6. Use <code>-i</code> <var>IFACE</var> to only run on a single interface.</p>
<p><code>mdnsd</code> advertises and answers for the local host and its services; it does not make the system resolver mDNS-aware. To resolve .local names on the host, install libnss-mdns and add it to <a href="/docs/linux/man/5-nsswitch-conf/">nsswitch.conf</a>(5).</p> <h2>OPTIONS</h2>
<p>This program follows the usual UNIX command line syntax. The options are as follows:</p>
<dl> 
<dt><code>-g</code> <var>GROUP</var></dt> 
<dd>Group to drop privileges to after start. See <code>-u</code> for details.</dd> 
<dt><code>-H</code> <var>NAME</var></dt> 
<dd>Hostname to advertise, default: the system hostname.</dd> 
<dt><code>-h</code></dt> 
<dd>Print a help message and exit.</dd> 
<dt><code>-i</code> <var>IFACE</var></dt> 
<dd>Interface to announce services on. By default <code>mdnsd</code> runs on all interfaces. <p>Only available on Linux.</p> </dd> 
<dt><code>-l</code> <var>LEVEL</var></dt> 
<dd>Set log level: none, err, notice (default), info, debug.</dd> 
<dt><code>-n</code></dt> 
<dd>Run in foreground, do not detach from controlling terminal.</dd> 
<dt><code>-p</code> <var>FILE</var></dt> 
<dd>Path to the pid file, default: /run/mdnsd.pid. When dropping privileges, point this at a directory the target user may write to, so the file can be updated on <code>SIGHUP</code> and removed at exit.</dd> 
<dt><code>-s</code></dt> 
<dd>Use syslog even if running in foreground.</dd> 
<dt><code>-t</code> <var>TTL</var></dt> 
<dd>Set TTL of mDNS packets, default: 1 (link-local only).</dd> 
<dt><code>-u</code> <var>USER</var></dt> 
<dd>User to drop privileges to after start. Must be started as root. <p><code>mdnsd</code> needs no special privileges to answer over mDNS, so it can also be started directly as a non-root user. The only privileged operation is the <code>-i</code> <var>IFACE</var> filter, which uses <code>SO_BINDTODEVICE</code> and thus needs the <code>CAP_NET_RAW</code> capability; grant it out-of-band, e.g. with <code>AmbientCapabilities=CAP_NET_RAW</code> in the systemd unit. Without it the daemon still runs, but listens on all interfaces and logs a warning.</p> </dd> 
<dt><code>-v</code></dt> 
<dd>Show program version, along with the project homepage and the address for bug reports.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/mdns.d/*.service</dt> 
<dd>mDNS-SD services to announce.</dd> 
<dt>/run/mdnsd.pid</dt> 
<dd>Process ID of the running daemon, see <code>-p</code>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>mquery(1), mdnsd.service(5), mdns-scan(1), <a href="/docs/linux/man/5-nsswitch-conf/">nsswitch.conf</a>(5)</p> <h2>AUTHORS</h2>
<p>This mDNS-SD implementation was created in 2003 by Jeremie Miller ⟨jer@jabber.org⟩. Much later, in 2016, it was adopted by <br/> Joachim Wiberg ⟨troglobit@gmail.com⟩ for further development and maintenance at GitHub: ⟨https://github.com/troglobit/mdnsd⟩.</p>
