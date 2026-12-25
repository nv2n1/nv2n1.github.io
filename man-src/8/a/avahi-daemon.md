---
title: "avahi-daemon(8)"
name: "avahi-daemon"
section: "8"
letter: "a"
url: "/docs/linux/man/8-avahi-daemon/"
description: "avahi-daemon – The Avahi mDNS/DNS-SD daemon"
---

<p>avahi-daemon – The Avahi mDNS/DNS-SD daemon</p> <h2>SYNOPSIS</h2>
<p>avahi-daemon [options]</p><p>avahi-daemon --kill</p><p>avahi-daemon --reload</p><p>avahi-daemon --check</p><h2>DESCRIPTION</h2>
<p>The Avahi mDNS/DNS-SD daemon implements Apple's Zeroconf architecture (also known as &quot;Rendezvous&quot; or &quot;Bonjour&quot;). The daemon registers local IP addresses and static services using mDNS/DNS-SD and provides two IPC APIs for local programs to make use of the mDNS record cache the avahi-daemon maintains. First there is the so called &quot;simple protocol&quot; which is used exclusively by avahi-dnsconfd (a daemon which configures unicast DNS servers using server info published via mDNS) and nss-mdns (a libc NSS plugin, providing name resolution via mDNS). Finally there is the D-Bus interface which provides a rich object oriented interface to D-Bus enabled applications.</p>
<p>Upon startup avahi-daemon interprets its configuration file <i>/etc/avahi/avahi-daemon.conf</i> and reads XML fragments from <i>/etc/avahi/services/*.service</i> which may define static DNS-SD services. If you enable <b>publish-resolv-conf-dns-servers</b> in <i>avahi-daemon.conf</i> the file <i>/etc/resolv.conf</i> will be read, too.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f | --file=</b> <i>FILE</i></dt> 
<dd>Specify the configuration file to read. (default: /etc/avahi/avahi-daemon.conf)</dd> 
<dt><b>-D | --daemonize</b></dt> 
<dd>Daemonize after startup. Implies <b>--syslog</b>.</dd> 
<dt><b>-s | --syslog</b></dt> 
<dd>Log to syslog instead of STDERR. Implied by <b>--daemonize</b>.</dd> 
<dt><b>--debug</b></dt> 
<dd>Increase verbosity to debug level.</dd> 
<dt><b>--no-rlimits</b></dt> 
<dd>Don't enforce resource limits as specified in the configuration file. (See <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a>(2)</b> for more information)</dd> 
<dt><b>--no-drop-root</b></dt> 
<dd>Don't drop root privileges after startup and don't require daemon to be started as root. We recommend not to use this option.</dd> 
<dt><b>--no-chroot</b></dt> 
<dd>Don't <b><a href="/docs/linux/man/2-chroot/">chroot</a>(2)</b> the daemon. This option is only available when compiled with chroot() support.</dd> 
<dt><b>--no-proc-title</b></dt> 
<dd>Don't change the process name while running. Unless this option is specified avahi-daemon will reflect its current state and the selected host name in the process title.</dd> 
<dt><b>-k | --kill</b></dt> 
<dd>Kill an already running avahi-daemon. (equivalent to sending a SIGTERM)</dd> 
<dt><b>-r | --reload</b></dt> 
<dd>Tell an already running avahi-daemon to reread <i>/etc/resolv.conf</i> (in case you enabled <b>publish-resolv-conf-dns-servers</b> in <i>avahi-daemon.conf</i>) the files from <i>/etc/avahi/services/</i>. Please note that this will not reload the <i>/etc/avahi/avahi-daemon.conf</i>. (equivalent to sending a SIGHUP)</dd> 
<dt><b>-c | --check</b></dt> 
<dd>Return 0 as return code when avahi-daemon is already running.</dd> 
<dt><b>-h | --help</b></dt> 
<dd>Show help</dd> 
<dt><b>-v | --version</b></dt> 
<dd>Show version information</dd>
</dl> <h2>FILES</h2>
<p><i>/etc/avahi/avahi-daemon.conf</i>: the default configuration file for avahi-daemon, <b>avahi-daemon.conf(5)</b> for more information.</p>
<p><i>/etc/avahi/hosts</i>: additional static hostname mappings to publish in mDNS, see <b>avahi.<a href="/docs/linux/man/5-hosts/">hosts</a>(5)</b> for more information.</p>
<p><i>/etc/avahi/services/*.service</i>: static service definitions, see <b>avahi.service(5)</b> for more information.</p> <h2>SIGNALS</h2>
<p><i>SIGINT, SIGTERM</i>: avahi-daemon will shutdown. (Same as <b>--kill</b>).</p>
<p><i>SIGHUP</i>: avahi-daemon will reload unicast DNS server data from <i>/etc/resolv.conf</i> and static service definitions from <i>/etc/avahi/services/</i>. (Same as <b>--reload</b>)</p>
<p><i>SIGUSR1</i>: avahi-daemon will dump local and remote cached resource record data to syslog.</p> <h2>AUTHORS</h2>
<p>The Avahi Developers &lt;avahi (at) lists (dot) freedesktop (dot) org&gt;; Avahi is available from <b>http://avahi.org/</b></p> <h2>SEE ALSO</h2>
<p><b>avahi-daemon.conf(5)</b>, <b>avahi.<a href="/docs/linux/man/5-hosts/">hosts</a>(5)</b>, <b>avahi.service(5)</b>, <b><a href="/docs/linux/man/8-avahi-dnsconfd/">avahi-dnsconfd</a>(8)</b>, <b><a href="/docs/linux/man/1-avahi-set-host-name/">avahi-set-host-name</a>(1)</b></p>
<p>http://avahi.org/wiki/AvahiAndUnicastDotLocal documents the problems when using Avahi in a unicast DNS zone .local.</p> <h2>COMMENTS</h2>
<p>This man page was written using <b>xml2man(1)</b> by Oliver Kurth.</p>
