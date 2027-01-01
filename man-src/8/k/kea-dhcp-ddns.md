---
title: "kea-dhcp-ddns(8)"
name: "kea-dhcp-ddns"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kea-dhcp-ddns/"
description: "kea-dhcp-ddns – DHCP-DDNS process in Kea"
---

<p>kea-dhcp-ddns – DHCP-DDNS process in Kea</p> <h2>SYNOPSIS</h2>
<pre><code>kea-dhcp-ddns [-v] [-V] [-W] [-d] [-c config-file] [-t config-file]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>kea-dhcp-ddns</b> service process requests an update of DNS mapping based on DHCP lease-change events. It runs as a separate process that expects to receive Name Change Requests from Kea DHCP servers.</p> <h2>ARGUMENTS</h2>
<p>The arguments are as follows:</p> <dl> 
<dt><b><b>-v</b></b></dt> 
<dd>Displays the Kea version.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Displays the extended Kea version.</dd> 
<dt><b><b>-W</b></b></dt> 
<dd>Displays the configuration report.</dd> 
<dt><b><b>-d</b></b></dt> 
<dd>Sets the logging level to debug with extra verbosity. This is primarily for development purposes in stand-alone mode.</dd> 
<dt><b><b>-c config-file</b></b></dt> 
<dd>Specifies the configuration file with the configuration for the DHCP-DDNS server. It may also contain configuration entries for other Kea services.</dd> 
<dt><b><b>-t config-file</b></b></dt> 
<dd>Checks the syntax of the configuration file and reports the first error, if any. Note that not all parameters are completely checked; in particular, a service socket is not opened.</dd>
</dl><h2>DOCUMENTATION</h2>
<p>Kea comes with an extensive Kea Administrator Reference Manual that covers all aspects of running the Kea software - compilation, installation, configuration, configuration examples, and much more. Kea also features a Kea Messages Manual, which lists all possible messages Kea can print with a brief description for each of them. Both documents are available in various formats (.txt, .html, .pdf) with the Kea distribution. The Kea documentation is available at &lt;https://kea.readthedocs.io&gt;.</p>
<p>Kea source code is documented in the Kea Developer's Guide, available at &lt;https://reports.kea.isc.org/dev_guide/&gt;.</p>
<p>The Kea project website is available at &lt;https://kea.isc.org&gt;.</p> <h2>MAILING LISTS AND SUPPORT</h2>
<p>There are two public mailing lists available for the Kea project. <b>kea-users</b> (kea-users at lists.isc.org) is intended for Kea users, while <b>kea-dev</b> (kea-dev at lists.isc.org) is intended for Kea developers, prospective contributors, and other advanced users. Both lists are available at &lt;https://lists.isc.org&gt;. The community provides best-effort support on both of those lists.</p>
<p>ISC provides professional support for Kea services. See &lt;https://www.isc.org/kea/&gt; for details.</p> <h2>HISTORY</h2>
<p>The <b>b10-dhcp-ddns</b> process was first coded in May 2013 by Thomas Markwalder.</p>
<p>Kea became a standalone server and the BIND 10 framework was removed. The DHCP-DDNS server binary was renamed to kea-dhcp-ddns in July 2014. Kea 1.0.0 was released in December 2015.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-kea-dhcp4/">kea-dhcp4</a>(8)</b>, <b><a href="/docs/linux/man/8-kea-dhcp6/">kea-dhcp6</a>(8)</b>, <b>kea-ctrl-agent(8)</b>, <b><a href="/docs/linux/man/8-kea-admin/">kea-admin</a>(8)</b>, <b><a href="/docs/linux/man/8-keactrl/">keactrl</a>(8)</b>, <b><a href="/docs/linux/man/8-perfdhcp/">perfdhcp</a>(8)</b>, <b>kea-netconf(8)</b>, <b><a href="/docs/linux/man/8-kea-lfc/">kea-lfc</a>(8)</b>, Kea Administrator Reference Manual.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2019-2025, Internet Systems Consortium</p>
