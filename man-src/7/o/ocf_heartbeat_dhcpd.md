---
title: "ocf_heartbeat_dhcpd(7)"
name: "ocf_heartbeat_dhcpd"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_dhcpd/"
description: "ocf_heartbeat_dhcpd – Chrooted ISC DHCP server resource agent."
---

<p>ocf_heartbeat_dhcpd – Chrooted ISC DHCP server resource agent.</p> <h2>SYNOPSIS</h2>
<pre><code>dhcpd [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Manage an ISC DHCP server service in a chroot environment.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>config</b></p>
<p>The absolute path to the DHCP server configuration file.</p><p>(unique, required, string, no default)</p> <p><b>chrooted</b></p>
<p>Configure the dhcpd service to run in a chrooted or non-chrooted mode.</p><p>(unique, optional, boolean, default true)</p> <p><b>chrooted_path</b></p>
<p>The absolute path of the chrooted DHCP environment.</p><p>(unique, optional, string, default &quot;/var/lib/dhcp&quot;)</p> <p><b>binary</b></p>
<p>The binary for the DHCP server process. An absolute path definition is not required, but can be used to override environment path.</p><p>(optional, string, default &quot;dhcpd&quot;)</p> <p><b>user</b></p>
<p>The system user the DHCP server process will run as when it is chrooted.</p><p>(optional, string, default &quot;dhcpd&quot;)</p> <p><b>group</b></p>
<p>The system group the DHCP server process will run as when it is chrooted.</p><p>(optional, string, default &quot;nogroup&quot;)</p> <p><b>interface</b></p>
<p>The network interface(s) the DHCP server process will bind to. A blank value will bind the process to all interfaces.</p><p>(optional, string, no default)</p> <p><b>includes</b></p>
<p>This parameter provides a means to copy include files into the chrooted environment. If a dhcpd.conf file contains a line similar to this:</p><p>include &quot;/etc/named.keys&quot;;</p>
<p>Then an admin also has to tell the dhcpd RA that this file should be pulled into the chrooted environment. This is a space delimited list.</p>
<p>(optional, string, no default)</p> <p><b>leases</b></p>
<p>The leases database file, relative to chrooted_path.</p><p>(optional, string, default &quot;/db/dhcpd.leases&quot;)</p> <p><b>pid</b></p>
<p>The path and filename of the PID file. It is relative to chrooted_path.</p><p>(optional, string, default &quot;/var/run/dhcpd.pid&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>restart</b></p>
<p>Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a dhcpd resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_dhcpd ocf:heartbeat:dhcpd \
  params \
    config=<i>string</i> \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a dhcpd resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_dhcpd ocf:heartbeat:dhcpd \
  config=<i>string</i> \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
