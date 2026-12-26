---
title: "kea-lfc(8)"
name: "kea-lfc"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kea-lfc/"
description: "kea-lfc – Lease File Cleanup process in Kea"
---

<p>kea-lfc – Lease File Cleanup process in Kea</p> <h2>SYNOPSIS</h2>
<pre><code>kea-lfc [-4**|-6**] [-c config-file] [-p pid-file] [-x previous-file] [-i copy-file] [-o output-file] [-f finish-file] [-v] [-V] [-W] [-d] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>kea-lfc</b> service process removes redundant information from the files used to provide persistent storage for the memfile database backend. The service is written to run as a stand-alone process. While it can be started externally, there is usually no need to do this. It is run periodically by the Kea DHCP servers.</p> <h2>ARGUMENTS</h2>
<p>The arguments are as follows:</p> <dl> 
<dt><b><b>-4 | -6</b></b></dt> 
<dd>Indicates the protocol version of the lease files; must be either 4 or 6.</dd> 
<dt><b><b>-c config-file</b></b></dt> 
<dd>Specifies the file with the configuration for the <b>kea-lfc</b> process. It may also contain configuration entries for other Kea services. Currently <b>kea-lfc</b> gets all of its arguments from the command line.</dd> 
<dt><b><b>-p pid-file</b></b></dt> 
<dd>Specifies the PID file. When the <b>kea-lfc</b> process starts, it attempts to determine if another instance of the process is already running, by examining the PID file. If one is already running, the new process is terminated. If one is not running, Kea writes its PID into the PID file.</dd> 
<dt><b><b>-x previous-file</b></b></dt> 
<dd>Specifies the previous or ex-lease file. When <b>kea-lfc</b> starts, this is the result of any previous run of <b>kea-lfc</b>; when <b>kea-lfc</b> finishes, it is the result of the current run. If <b>kea-lfc</b> is interrupted before completing, this file may not exist.</dd> 
<dt><b><b>-i copy-file</b></b></dt> 
<dd>Specifies the input or copy of lease file. Before the DHCP server invokes <b>kea-lfc</b>, it moves the current lease file here and then calls <b>kea-lfc</b> with this file.</dd> 
<dt><b><b>-o output-file</b></b></dt> 
<dd>Specifies the output lease file, which is the temporary file <b>kea-lfc</b> should use to write the leases. Once this file is finished writing, it is moved to the finish file (see below).</dd> 
<dt><b><b>-f finish-file</b></b></dt> 
<dd>Specifies the finish or completion file, another temporary file <b>kea-lfc</b> uses for bookkeeping. When <b>kea-lfc</b> finishes writing the output file, it moves it to this file name. After <b>kea-lfc</b> finishes deleting the other files (previous and input), it moves this file to the previous lease file. By moving the files in this fashion, the <b>kea-lfc</b> and the DHCP server processes can determine the correct file to use even if one of the processes was interrupted before completing its task.</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>Displays the Kea version.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Displays the extended Kea version.</dd> 
<dt><b><b>-W</b></b></dt> 
<dd>Displays the configuration report.</dd> 
<dt><b><b>-d</b></b></dt> 
<dd>Sets the logging level to debug with extra verbosity. This is primarily for development purposes in stand-alone mode.</dd> 
<dt><b><b>-h</b></b></dt> 
<dd>Causes the usage string to be printed.</dd>
</dl><h2>DOCUMENTATION</h2>
<p>Kea comes with an extensive Kea Administrator Reference Manual that covers all aspects of running the Kea software - compilation, installation, configuration, configuration examples, and much more. Kea also features a Kea Messages Manual, which lists all possible messages Kea can print with a brief description for each of them. Both documents are available in various formats (.txt, .html, .pdf) with the Kea distribution. The Kea documentation is available at &lt;https://kea.readthedocs.io&gt;.</p>
<p>Kea source code is documented in the Kea Developer's Guide, available at &lt;https://reports.kea.isc.org/dev_guide/&gt;.</p>
<p>The Kea project website is available at &lt;https://kea.isc.org&gt;.</p> <h2>MAILING LISTS AND SUPPORT</h2>
<p>There are two public mailing lists available for the Kea project. <b>kea-users</b> (kea-users at lists.isc.org) is intended for Kea users, while <b>kea-dev</b> (kea-dev at lists.isc.org) is intended for Kea developers, prospective contributors, and other advanced users. Both lists are available at &lt;https://lists.isc.org&gt;. The community provides best-effort support on both of those lists.</p>
<p>ISC provides professional support for Kea services. See &lt;https://www.isc.org/kea/&gt; for details.</p> <h2>HISTORY</h2>
<p>The <b>kea-lfc</b> process was first coded in January 2015 by the ISC Kea/DHCP team.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-kea-dhcp4/">kea-dhcp4</a>(8)</b>, <b><a href="/docs/linux/man/8-kea-dhcp6/">kea-dhcp6</a>(8)</b>, <b><a href="/docs/linux/man/8-kea-dhcp-ddns/">kea-dhcp-ddns</a>(8)</b>, <b>kea-ctrl-agent(8)</b>, <b><a href="/docs/linux/man/8-kea-admin/">kea-admin</a>(8)</b>, <b><a href="/docs/linux/man/8-keactrl/">keactrl</a>(8)</b>, <b><a href="/docs/linux/man/8-perfdhcp/">perfdhcp</a>(8)</b>, <b>kea-netconf(8)</b>, Kea Administrator Reference Manual.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2019-2025, Internet Systems Consortium</p>
