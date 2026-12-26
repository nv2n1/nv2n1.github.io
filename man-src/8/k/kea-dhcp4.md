---
title: "kea-dhcp4(8)"
name: "kea-dhcp4"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kea-dhcp4/"
description: "kea-dhcp4 – DHCPv4 server in Kea"
---

<p>kea-dhcp4 – DHCPv4 server in Kea</p> <h2>SYNOPSIS</h2>
<pre><code>kea-dhcp4 [-v] [-V] [-W] [-d] [-c config-file] [-t config-file] [-p server-port-number] [-P client-port-number]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>kea-dhcp4</b> daemon provides the DHCPv4 server implementation.</p> <h2>ARGUMENTS</h2>
<p>The arguments are as follows:</p> <dl> 
<dt><b><b>-v</b></b></dt> 
<dd>Displays the Kea version.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Displays the extended Kea version.</dd> 
<dt><b><b>-W</b></b></dt> 
<dd>Displays the configuration report.</dd> 
<dt><b><b>-d</b></b></dt> 
<dd>Enables the debug mode with extra verbosity.</dd> 
<dt><b><b>-c config-file</b></b></dt> 
<dd>Specifies the configuration file with the configuration for the DHCPv4 server. It may also contain configuration entries for other Kea services.</dd> 
<dt><b><b>-t config-file</b></b></dt> 
<dd>Checks the configuration file and reports the first error, if any. Note that not all parameters are completely checked; in particular, service and control channel sockets are not opened, and hook libraries are not loaded.</dd> 
<dt><b><b>-T config-file</b></b></dt> 
<dd>Checks the configuration file and reports the first error, if any. It performs extra checks beyond what -t offers, such as establishing database connections (for the lease backend, host reservations backend, configuration backend, and forensic logging backend), loading hook libraries, parsing hook-library configurations, etc. It does not open UNIX or TCP/UDP sockets, nor does it open or rotate files, as any of these actions could interfere with a running process on the same machine.</dd> 
<dt><b><b>-p server-port-number</b></b></dt> 
<dd>Specifies the server port number (1-65535) on which the server listens. This is useful for testing purposes only.</dd> 
<dt><b><b>-P client-port-number</b></b></dt> 
<dd>Specifies the client port number (1-65535) to which the server responds. This is useful for testing purposes only.</dd>
</dl><h2>DOCUMENTATION</h2>
<p>Kea comes with an extensive Kea Administrator Reference Manual that covers all aspects of running the Kea software - compilation, installation, configuration, configuration examples, and much more. Kea also features a Kea Messages Manual, which lists all possible messages Kea can print with a brief description for each of them. Both documents are available in various formats (.txt, .html, .pdf) with the Kea distribution. The Kea documentation is available at &lt;https://kea.readthedocs.io&gt;.</p>
<p>Kea source code is documented in the Kea Developer's Guide, available at &lt;https://reports.kea.isc.org/dev_guide/&gt;.</p>
<p>The Kea project website is available at &lt;https://kea.isc.org&gt;.</p> <h2>MAILING LISTS AND SUPPORT</h2>
<p>There are two public mailing lists available for the Kea project. <b>kea-users</b> (kea-users at lists.isc.org) is intended for Kea users, while <b>kea-dev</b> (kea-dev at lists.isc.org) is intended for Kea developers, prospective contributors, and other advanced users. Both lists are available at &lt;https://lists.isc.org&gt;. The community provides best-effort support on both of those lists.</p>
<p>ISC provides professional support for Kea services. See &lt;https://www.isc.org/kea/&gt; for details.</p> <h2>HISTORY</h2>
<p>The <b>b10-dhcp4</b> daemon was first coded in November 2011 by Tomek Mrugalski.</p>
<p>In mid-2014, Kea was decoupled from the BIND 10 framework and became a standalone DHCP server. The DHCPv4 server binary was renamed to <b>kea-dhcp4</b>. Kea 1.0.0 was released in December 2015.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-kea-dhcp6/">kea-dhcp6</a>(8)</b>, <b><a href="/docs/linux/man/8-kea-dhcp-ddns/">kea-dhcp-ddns</a>(8)</b>, <b>kea-ctrl-agent(8)</b>, <b><a href="/docs/linux/man/8-kea-admin/">kea-admin</a>(8)</b>, <b><a href="/docs/linux/man/8-keactrl/">keactrl</a>(8)</b>, <b><a href="/docs/linux/man/8-perfdhcp/">perfdhcp</a>(8)</b>, <b>kea-netconf(8)</b>, <b><a href="/docs/linux/man/8-kea-lfc/">kea-lfc</a>(8)</b>, Kea Administrator Reference Manual.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2019-2025, Internet Systems Consortium</p>
