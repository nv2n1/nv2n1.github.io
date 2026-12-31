---
title: "avahi-dnsconfd(8)"
name: "avahi-dnsconfd"
section: "8"
letter: "a"
url: "/docs/linux/man/8-avahi-dnsconfd/"
description: "avahi-dnsconfd – Unicast DNS server from mDNS/DNS-SD configuration daemon"
---

<p>avahi-dnsconfd – Unicast DNS server from mDNS/DNS-SD configuration daemon</p> <h2>SYNOPSIS</h2>
<p>avahi-dnsconfd [options]</p><p>avahi-dnsconfd --kill</p><p>avahi-dnsconfd --refresh</p><p>avahi-dnsconfd --check</p><h2>DESCRIPTION</h2>
<p>avahi-dnsconfd connects to a running avahi-daemon and runs the script <i>/etc/avahi/avahi-dnsconfd.action</i> for each unicast DNS server that is announced on the local LAN. This is useful for configuring unicast DNS servers in a DHCP-like fashion with mDNS.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-D | --daemonize</b></dt> 
<dd>Daemonize after startup and redirect log messages to syslog.</dd> 
<dt><b>-s | --syslog</b></dt> 
<dd>Log to syslog instead of STDERR. Implied by <b>--daemonize</b>.</dd> 
<dt><b>-k | --kill</b></dt> 
<dd>Kill an already running avahi-dnsconfd. (equivalent to sending a SIGTERM)</dd> 
<dt><b>-r | --refresh</b></dt> 
<dd>Tell an already running avahi-dnsconfd to refresh the DNS server data. (equivalent to sending a SIGHUP)</dd> 
<dt><b>-c | --check</b></dt> 
<dd>Return 0 as return code when avahi-dnsconfd is already running.</dd> 
<dt><b>-h | --help</b></dt> 
<dd>Show help</dd> 
<dt><b>-v | --version</b></dt> 
<dd>Show version information</dd>
</dl> <h2>FILES</h2>
<p><i>/etc/avahi/avahi-dnsconfd.action</i>: the script to run when a DNS server is found or removed.</p> <h2>SIGNALS</h2>
<p><i>SIGINT, SIGTERM</i>: avahi-dnsconfd will shutdown. This is issued by passing --kill to avahi-daemon.</p>
<p><i>SIGHUP</i>: avahi-dnsconfd will refresh the DNS server data.</p> <h2>AUTHORS</h2>
<p>The Avahi Developers &lt;avahi (at) lists (dot) freedesktop (dot) org&gt;; Avahi is available from <b>http://avahi.org/</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-avahi-daemon/">avahi-daemon</a>(8)</b>, <b><a href="/docs/linux/man/8-avahi-dnsconfd-action/">avahi-dnsconfd.action</a>(8)</b></p> <h2>COMMENTS</h2>
<p>This man page was written using <b>xml2man(1)</b> by Oliver Kurth.</p>
