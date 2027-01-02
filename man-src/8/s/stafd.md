---
title: "stafd(8)"
name: "stafd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-stafd/"
description: "stafd – STorage Appliance Finder"
---

<p>stafd – STorage Appliance Finder</p> <h2>SYNOPSIS</h2>
<pre><code>stafd [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>stafd</b> is a system daemon that can be used to automatically locate and connect to NVMe-oF Discovery Controllers using mDNS service discovery. It can also be manually configured with <b>stafd.conf</b>(5) to connect to Discovery Controllers that cannot be located using mDNS.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print the help text and exit.</p>
<p><b>--version</b></p>
<p>Print the version string and exit.</p>
<p><b>-fFILE</b>, <b>--conf-file=FILE</b></p>
<p>Specify a different configuration file than <b>stafd.conf</b>(5) (default: /etc/stas/stafd.conf).</p>
<p><b>-s</b>, <b>--syslog</b></p>
<p>Send messages to syslog instead of stdout. Use this when running stafd as a daemon. (default: false).</p>
<p><b>--tron</b></p>
<p>Trace ON. (default: false)</p>
<p><b>--idl=FILE</b></p>
<p>Print D-Bus IDL to FILE and exit.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>DAEMONIZATION</h2>
<p>stafd is managed by systemd. The following operations are supported:</p>
<p><b>Table 1. </b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Command</b></td> <td><b>Description</b></td> </tr> <tr> <td>$ systemctl start stafd </td> <td>Start daemon.</td> </tr>
</table>  <table border="1" style="border-style: solid;"> <tr> <td>$ systemctl stop stafd </td> <td>Stop daemon. The SIGTERM signal is used to tell the daemon to stop.</td> </tr>
</table>  <table border="1" style="border-style: solid;"> <tr> <td>$ systemctl restart stafd </td> <td>Effectively a stop + start.</td> </tr>
</table>  <table border="1" style="border-style: solid;"> <tr> <td>$ systemctl reload stafd </td> <td>Reload configuration. This is done in real time without restarting the daemon. The SIGHUP signal is used to tell the daemon to reload its configuration file. Note that configuration parameters that affect connections (e.g. kato), will not apply to existing connections. Only connections established after the configuration was changed will utilize the new configuration parameters.</td> </tr>
</table>   <h2>DESIGN</h2>
<p><b>stafd</b> <br/> use the GLib main loop. The GLib Python module provides several low-level building blocks that <b>stafd</b> requires. In addition, many Python modules &quot;play nice&quot; with GLib such as dasbus (D-Bus package) and pyudev (UDev package). GLib also provides additional components such as timers, signal handlers, and much more.</p>
<p><b>stafd</b> connects to the avahi-daemon using D-Bus. The avahi-daemon, or simply <i>Avahi</i>, is an mDNS discovery service used for zero-configuration networking (zeroconf). <b>stafd</b> registers with Avahi to automatically locate Central Discovery Controllers (CDC) and Direct Discovery Controllers (DDC). When Avahi finds Discovery Controllers (DC), it notifies <b>stafd</b> which connects to the DC with the help of the libnvme library. Once a connection to a DC is established, <b>stafd</b> can retrieve the <i>discovery log pages</i> from that DC and cache them in memory.</p> <h2>CONFIGURATION</h2>
<p><b>stafd</b> can automatically locate discovery controllers (DC) with the help of Avahi and connect to them. However, <b>stafd</b> can also operate in a non-automatic mode based on manually entered configuration. In other words, DCs can be entered in a configuration named /etc/stas/stafd.conf. This configuration file also provides additional parameters, such as log-level attributes used for debugging purposes.</p> <h2>D-BUS API</h2>
<p>The interface to <b>stafd</b> is D-Bus. This allows other programs, such as <b>stafctl</b>, to communicate with <b>stafd</b>. The D-Bus address is org.nvmexpress.staf.</p> <h2>SEE ALSO</h2>
<p><b>stafd.conf</b>(5), <b>stafd.service</b>(8), <b>stafctl</b>(1), <b>org.nvmexpress.staf</b>(5).</p>
