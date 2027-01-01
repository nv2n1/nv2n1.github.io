---
title: "avahi-autoipd(8)"
name: "avahi-autoipd"
section: "8"
letter: "a"
url: "/docs/linux/man/8-avahi-autoipd/"
description: "avahi-autoipd – IPv4LL network address configuration daemon"
---

<p>avahi-autoipd – IPv4LL network address configuration daemon</p> <h2>SYNOPSIS</h2>
<p>avahi-autoipd [options] interface</p><p>avahi-autoipd --kill interface</p><p>avahi-autoipd --refresh interface</p><p>avahi-autoipd --check interface</p><h2>DESCRIPTION</h2>
<p>avahi-autoipd implements IPv4LL, &quot;Dynamic Configuration of IPv4 Link-Local Addresses&quot; (IETF RFC3927), a protocol for automatic IP address configuration from the link-local 169.254.0.0/16 range without the need for a central server. It is primarily intended to be used in ad-hoc networks which lack a DHCP server.</p>
<p>IPv4LL is part of the Zeroconf stack.</p>
<p>avahi-autoipd can be used as stand-alone address allocator or as plugin for a DHCP client such as ISC's dhclient, where it can be used as fallback solution if no DHCP server is found.</p>
<p>To allow communication between hosts that have only an IPv4LL address assigned and hosts that only have a routable IP address assigned you may add the following routes to both network configurations:</p>
<p><b>route add -net 169.254.0.0 netmask 255.255.0.0 dev eth0 metric 99</b></p>
<p><b>route add default dev eth0 metric 99</b></p>
<p>See http://developer.apple.com/qa/qa2004/qa1357.html for more information.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-D | --daemonize</b></dt> 
<dd>Daemonize after startup. Implies <b>--syslog</b>.</dd> 
<dt><b>-k | --kill</b></dt> 
<dd>Kill an already running avahi-autoipd on the specified network interface. (Equivalent to sending a SIGTERM)</dd> 
<dt><b>-r | --refresh</b></dt> 
<dd>Tell an already running avahi-autoipd to re-announce the acquired IP address on the specified network interface. (Equivalent to sending a SIGHUP)</dd> 
<dt><b>-c | --check</b></dt> 
<dd>Return 0 as return code if avahi-autoipd is already running for the specified network interface.</dd> 
<dt><b>-s | --syslog</b></dt> 
<dd>Log to syslog instead of STDERR. Implied by <b>--daemonize</b>.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable verbose mode.</dd> 
<dt><b>--no-drop-root</b></dt> 
<dd>Don't drop root privileges after startup. We recommend not to use this option.</dd> 
<dt><b>--no-chroot</b></dt> 
<dd>Don't <b><a href="/docs/linux/man/2-chroot/">chroot</a>(2)</b> the daemon. This option is only available when compiled with chroot() support.</dd> 
<dt><b>-S | --start=</b></dt> 
<dd>Try to acquire the specified IP address, which must be from the IPv4LL range 169.254.0.0/16.</dd> 
<dt><b>-w | --wait</b></dt> 
<dd>Wait until a IP address has been successfully acquired before detaching. Only valid in combination with <b>--daemonize</b>.</dd> 
<dt><b>--force-bind</b></dt> 
<dd>Acquire an IPv4LL address, even if a routable address has been configured on the interface.</dd> 
<dt><b>--no-proc-title</b></dt> 
<dd>Don't change the process name while running. Unless this option is specified avahi-autoipd will reflect its current state and the IP address in the process title.</dd> 
<dt><b>-h | --help</b></dt> 
<dd>Show help.</dd> 
<dt><b>-v | --version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>FILES</h2>
<p><i>/etc/avahi/avahi-autoipd.action</i>: the script to run when an IP address as been acquired or is lost.</p> <h2>SIGNALS</h2>
<p><i>SIGINT, SIGTERM</i>: avahi-autoipd will shutdown. (Same as <b>--kill</b>)</p>
<p><i>SIGHUP</i>: avahi-autoipd will re-announce the acquired IP address. (Same as <b>--refresh</b>)</p> <h2>AUTHORS</h2>
<p>The Avahi Developers &lt;avahi (at) lists (dot) freedesktop (dot) org&gt;; Avahi is available from <b>http://avahi.org/</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-avahi-autoipd-action/">avahi-autoipd.action</a>(8)</b>, <b><a href="/docs/linux/man/8-dhclient/">dhclient</a>(8)</b></p>
<p>http://avahi.org/wiki/AvahiAutoipd documents how avahi-autoipd is best packaged and integrated into distributions.</p> <h2>COMMENTS</h2>
<p>This man page was written using <b>xml2man(1)</b> by Oliver Kurth.</p>
