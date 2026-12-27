---
title: "ocf_heartbeat_dnsupdate(7)"
name: "ocf_heartbeat_dnsupdate"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_dnsupdate/"
description: "ocf_heartbeat_dnsupdate – IP take-over via dynamic DNS update"
---

<p>ocf_heartbeat_dnsupdate – IP take-over via dynamic DNS update</p> <h2>SYNOPSIS</h2>
<pre><code>dnsupdate [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This resource agent manages IP take-over via dynamic DNS updates.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>hostname</b></p>
<p>Either the hostname whose IP address will need to be updated (in case of type=A) or alias whose hostname will need to be updated (in case of type=CNAME).</p><p>(unique, required, string, no default)</p> <p><b>type</b></p>
<p>The type of DNS record that need to be updated (A or CNAME).</p><p>(optional, string, default &quot;A&quot;)</p> <p><b>ip</b></p>
<p>IP address to set.</p><p>(optional, string, no default)</p> <p><b>cname</b></p>
<p>The CNAME whose hostname address will need to be updated.</p><p>(optional, string, no default)</p> <p><b>ttl</b></p>
<p>Time to live, in seconds, for the DNS record. This affects how soon DNS updates propagate. It should be a reasonable compromise between update speed and DNS server load.</p><p>If using booth, the ticket timeout is a good start.</p>
<p>(optional, integer, default 300)</p> <p><b>keyfile</b></p>
<p>The file containing the shared secret needed to update the DNS record. Please see the nsupdate man page for the exact syntax.</p><p>(optional, string, no default)</p> <p><b>server</b></p>
<p>Which DNS server to send these updates for. When no server is provided, this defaults to the promoted server for the correct zone.</p><p>(optional, string, no default)</p> <p><b>serverport</b></p>
<p>Port number on the DNS server.</p><p>Note: due to a limitation in the nsupdate command, this option will only take effect if you also specify the DNS server!</p>
<p>(optional, integer, default 53)</p> <p><b>nsupdate_opts</b></p>
<p>Additional options to be passed to nsupdate.</p><p>(optional, string, no default)</p> <p><b>unregister_on_stop</b></p>
<p>Whether or not to actively remove records on stop. This is not needed for normal operation, since the site taking over the IP address will delete all previous records.</p><p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 30s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 30s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 30s. Suggested interval: 10s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a dnsupdate resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_dnsupdate ocf:heartbeat:dnsupdate \
  params \
    hostname=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a dnsupdate resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_dnsupdate ocf:heartbeat:dnsupdate \
  hostname=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
