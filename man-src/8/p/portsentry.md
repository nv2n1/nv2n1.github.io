---
title: "portsentry(8)"
name: "portsentry"
section: "8"
letter: "p"
url: "/docs/linux/man/8-portsentry/"
description: "portsentry – Detect and respond to port scans against a target host in real-time"
---

<p><b>portsentry</b> - Detect and respond to port scans against a target host in real-time</p> <h2>SYNOPSIS</h2>
<pre><code>portsentry [options]</code></pre><h2>DESCRIPTION</h2>
<p>Portsentry does three main things:</p>
<dl> 
<dt>•</dt> 
<dd>It listens to TCP and/or UDP ports you specify.</dd> 
<dt>•</dt> 
<dd>It stealthily (or visibly) logs connection attempts to the ports you have specified.</dd> 
<dt>•</dt> 
<dd>It can optionally execute scripts or applications when connection attempts are made.</dd>
</dl>
<p>The most common use-case for Portsentry is to block unwanted service enumeration attempts against your host. This could be accomplished by simply listening to a wide variety of <b>unused</b> ports and blocking all connection attempts to those ports. Portsentry can also be deployed as a Network Intrusion Detection System (NIDS). By listening to unused ports on your internal networks, you will be notified as soon as a potential attacker tries to scan for services within your organization. For a more detailed explanation and guide to the various uses of Portsentry, refer to the https://github.com/portsentry/portsentry/blob/master/docs/HOWTO-Use.md HOWTO-Use guide.</p> <h2>OPTIONS</h2> <h3>--stealth</h3>
<p>Stealth mode <b>(default)</b> uses libpcap (or raw sockets on Linux if desired, see the <b>-m</b> option) in order to quietly listen for incoming packets on the network. The main advantage of Stealth mode is that the system gives off no indication that it is listening for incoming packets making it very difficult (if not impossible) for an attacker to detect that Portsentry is running.</p> <h3>--connect</h3>
<p>Connect mode <b>(legacy option)</b> uses the kernel socket API to listen for incoming packets. Connect mode is considered a legacy mode and is mainly preserved for users with very specific use-cases. For example, connect mode can be used to add a “port banner”, thus sending a message to anyone connecting to a specified port. Be aware however that connect mode comes with several additional security implications which must be considered. For example:</p>
<dl> 
<dt>•</dt> 
<dd>When monitoring TCP ports, Portsentry will require a three-way TCP handshake to be completed before Portsentry registers the connection attempt. Thus, a “stealth scan attack” will go unnoticed by Portsentry.</dd> 
<dt>•</dt> 
<dd>Additionally, other TCP protocol attacks, such as SYN floods must be taken into consideration when using Connect Mode.</dd> 
<dt>•</dt> 
<dd>Connect mode will require Portsentry to bind to each port to be monitored individually. If you are monitoring a large number of ports you could potentially hit the max number of file descriptors allowed by the system and could also lead to performance issues. Most modern systems will allow you to increase the number of max opened file descriptors, but this is something to be aware of.</dd>
</dl> <h3>Stealth Mode Options</h3>
<p>This section covers options only relevant when Stealth mode <b>--stealth</b> is used.</p> <h3>-m, --method=pcap|raw</h3>
<p><b>This option is only relevant on Linux</b>. It sets the sentry method to use in stealth mode. Can be set to use either <b>pcap</b> or Linux <b>raw</b> sockets. <b>(default: pcap)</b></p>
<dl> 
<dt>•</dt> 
<dd><b>pcap</b>: Uses the libpcap library to listen for incoming packets. This is the default method and is recommended for most use-cases.</dd> 
<dt>•</dt> 
<dd><b>raw</b>: Uses the Linux raw socket API to listen for incoming packets. This method is less efficient than pcap and is not recommended unless you have a specific use-case where pcap is not available or not desired.</dd>
</dl> <h3>-i, --interface=ALL|ALL_NLO|&lt;interface&gt;</h3>
<p><b>This option is only relevant when pcap mode is used</b>. Specify interface(s) to listen on. You can either specify an “interface alias” or a specific interface:</p>
<dl> 
<dt>•</dt> 
<dd>ALL - Listen on all interfaces (including the loopback interface) (Alias)</dd> 
<dt>•</dt> 
<dd>ALL_NLO - Listen on all interfaces except the loopback interface (Alias)</dd> 
<dt>•</dt> 
<dd>any - This is a special “interface” option, built-in to libpcap. The libpcap library will attempt to listen to “all” interfaces except some special interfaces when using this option.</dd> 
<dt>•</dt> 
<dd>&lt;interface&gt; - Listen on the specified interface. NOTE: You can specify multiple interfaces by using multiple --interface switches, e.g. --interface eth0 --interface eth1</dd>
</dl> <h3>Generic Options</h3>
<p>These options can be used regardless of mode used.</p> <h3>-L, --disable-local-check</h3>
<p>Under normal operations; if Portsentry detects traffic with the same source and destination IP address, no logging or actions are performed. This is to prevent Portsentry from potentially taking actions on itself. This option disables this logic. i.e., logging and actions are taken on the host on which Portsentry is run. Use this option with care.</p> <h3>-l, --logoutput=stdout|syslog</h3>
<p>Portsentry can log to either stdout or syslog. The log output can be set using the --logoutput (or -l) command line option. The default log output is stdout.</p> <h3>-c, --configfile=path</h3>
<p>Portsentry can be configured using an alternative path for the configuration file. The configuration file can be set using the --configfile (or -c) command line option. The default configuration file is /etc/portsentry/portsentry.conf. See portsentry.conf(8) for more information.</p> <h3>-D, --daemon</h3>
<p>Portsentry can be run as a daemon using the --daemon (or -D) command line option. This will cause Portsentry to fork into the background and run as a daemon. By default, Portsentry runs in the foreground.</p> <h3>-d, --debug</h3>
<p>Enable debug output using the --debug (or -d) command line option. This will cause Portsentry to become very noisy.</p> <h3>-v, --verbose</h3>
<p>Enable verbose output using the --verbose (or -v) command line option. This will cause Portsentry to log additional information to the log output.</p> <h3>-h, --help</h3>
<p>Display command line help message</p> <h3>-V, --version</h3>
<p>Display version information</p> <h3>EXAMPLES</h3>
<p>Review the https://github.com/portsentry/portsentry/blob/master/docs/HOWTO-Use.md HOWTO-Use guide for detailed setup scenarios and configuration guides.</p> <h3>FILES</h3>
<p>/etc/portsentry/portsentry.conf</p>
<p>/etc/portsentry/portsentry.ignore</p>
<p>/var/log/portsentry.log</p>
<p>/tmp/portsentry.blocked</p> <h3>BUGS</h3>
<p>All bugs should be reported via the Portsentry GitHub issue tracker https://github.com/portsentry/portsentry/issues</p> <h3>AUTHORS</h3>
<p>Marcus Hufvudsson <a href="mailto:mh@protohuf.com">mh@protohuf.com</a></p> <h3>SEE ALSO</h3>
<p>portsentry.conf(8)</p> <h3>LICENSE</h3>
<p>Portsentry is licensed under the BSD-2-Clause license.</p>
