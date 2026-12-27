---
title: "ocf_heartbeat_oralsnr(7)"
name: "ocf_heartbeat_oralsnr"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_oralsnr/"
description: "ocf_heartbeat_oralsnr – Manages an Oracle TNS listener"
---

<p>ocf_heartbeat_oralsnr – Manages an Oracle TNS listener</p> <h2>SYNOPSIS</h2>
<pre><code>oralsnr [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource script for Oracle Listener. It manages an Oracle Listener instance as an HA resource.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>sid</b></p>
<p>The Oracle SID (aka ORACLE_SID). Necessary for the monitor op, i.e. to do tnsping SID.</p><p>(unique, required, string, no default)</p> <p><b>home</b></p>
<p>The Oracle home directory (aka ORACLE_HOME). If not specified, then the SID should be listed in /etc/oratab.</p><p>(optional, string, no default)</p> <p><b>user</b></p>
<p>Run the listener as this user.</p><p>(optional, string, no default)</p> <p><b>listener</b></p>
<p>Listener instance to be started (as defined in listener.ora). Defaults to LISTENER.</p><p>(unique, optional, string, default &quot;LISTENER&quot;)</p> <p><b>tns_admin</b></p>
<p>Full path to the directory that contains the Oracle listener tnsnames.ora configuration file. The shell variable TNS_ADMIN is set to the value provided.</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 120s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 120s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 60s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 10s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>methods</b></p>
<p>Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a oralsnr resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_oralsnr ocf:heartbeat:oralsnr \
  params \
    sid=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a oralsnr resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_oralsnr ocf:heartbeat:oralsnr \
  sid=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
