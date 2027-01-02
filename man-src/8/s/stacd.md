---
title: "stacd(8)"
name: "stacd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-stacd/"
description: "stacd – STorage Appliance Connector"
---

<p>stacd – STorage Appliance Connector</p> <h2>SYNOPSIS</h2>
<pre><code>stacd [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>stacd</b> is a system daemon that can be used to automatically connect to NVMe-oF I/O Controllers using the discovery log pages collected by <b>stafd</b>(8). It can also be manually configured with <b>stacd.conf</b>(5) to connect to I/O Controllers that otherwise cannot be found automatically.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print the help text and exit.</p>
<p><b>--version</b></p>
<p>Print the version string and exit.</p>
<p><b>-fFILE</b>, <b>--conf-file=FILE</b></p>
<p>Specify a different configuration file than <b>stacd.conf</b>(5) (default: /etc/stas/stacd.conf).</p>
<p><b>-s</b>, <b>--syslog</b></p>
<p>Send messages to syslog instead of stdout. Use this when running stacd as a daemon. (default: false).</p>
<p><b>--tron</b></p>
<p>Trace ON. (default: false)</p>
<p><b>--idl=FILE</b></p>
<p>Print D-Bus IDL to FILE and exit.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>DAEMONIZATION</h2>
<p>stacd is managed by systemd. The following operations are supported:</p>
<p><b>Table 1. </b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Command</b></td> <td><b>Description</b></td> </tr> <tr> <td>$ systemctl start stacd </td> <td>Start daemon.</td> </tr>
</table>  <table border="1" style="border-style: solid;"> <tr> <td>$ systemctl stop stacd </td> <td>Stop daemon. The SIGTERM signal is used to tell the daemon to stop.</td> </tr>
</table>  <table border="1" style="border-style: solid;"> <tr> <td>$ systemctl restart stacd </td> <td>Effectively a stop + start.</td> </tr>
</table>  <table border="1" style="border-style: solid;"> <tr> <td>$ systemctl reload stacd </td> <td>Reload configuration. This is done in real time without restarting the daemon. The SIGHUP signal is used to tell the daemon to reload its configuration file. Note that configuration parameters that affect connections (e.g. kato), will not apply to existing connections. Only connections established after the configuration was changed will utilize the new configuration parameters.</td> </tr>
</table>   <h2>DESIGN</h2>
<p><b>stacd</b> <br/> use the GLib main loop. The GLib Python module provides several low-level building blocks that <b>stacd</b> requires. In addition, many Python modules &quot;play nice&quot; with GLib such as dasbus (D-Bus package) and pyudev (UDev package). GLib also provides additional components such as timers, signal handlers, and much more.</p> <h2>CONFIGURATION</h2>
<p><b>stacd</b> can automatically set up the I/O connections to discovered storage subsystems. However, <b>stacd</b> can also operate in a non-automatic mode based on manually entered configuration. In other words, storage subsystems can be entered in a configuration file named /etc/stas/stacd.conf. This configuration file also provides additional parameters, as log-level attributes used for debugging purposes.</p> <h2>D-BUS API</h2>
<p>The interface to <b>stacd</b> is D-Bus. This allows other programs, such as <b>stacctl</b>, to communicate with <b>stacd</b>. The D-Bus address is org.nvmexpress.stac.</p> <h2>SEE ALSO</h2>
<p><b>stacd.conf</b>(5), <b>stacd.service</b>(8), <b>stacctl</b>(1), <b>stafd</b>(8), <b>org.nvmexpress.stac</b>(5).</p>
