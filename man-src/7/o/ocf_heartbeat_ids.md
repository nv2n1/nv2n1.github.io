---
title: "ocf_heartbeat_ids(7)"
name: "ocf_heartbeat_ids"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_ids/"
description: "ocf_heartbeat_ids – Manages an Informix Dynamic Server (IDS) instance"
---

<p>ocf_heartbeat_ids – Manages an Informix Dynamic Server (IDS) instance</p> <h2>SYNOPSIS</h2>
<pre><code>ids [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>OCF resource agent to manage an IBM Informix Dynamic Server (IDS) instance as an High-Availability resource.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>informixdir</b></p>
<p>The value the environment variable INFORMIXDIR has after a typical installation of IDS. Or in other words: the path (without trailing '/') where IDS was installed to. If this parameter is unspecified the script will try to get the value from the shell environment.</p><p>(optional, string, no default)</p> <p><b>informixserver</b></p>
<p>The value the environment variable INFORMIXSERVER has after a typical installation of IDS. Or in other words: the name of the IDS server instance to manage. If this parameter is unspecified the script will try to get the value from the shell environment.</p><p>(optional, string, no default)</p> <p><b>onconfig</b></p>
<p>The value the environment variable ONCONFIG has after a typical installation of IDS. Or in other words: the name of the configuration file for the IDS instance specified in INFORMIXSERVER. The specified configuration file will be searched at '/etc/'. If this parameter is unspecified the script will try to get the value from the shell environment.</p><p>(optional, string, no default)</p> <p><b>dbname</b></p>
<p>This parameter defines which database to use in order to monitor the IDS instance. If this parameter is unspecified the script will use the 'sysmaster' database as a default.</p><p>(optional, string, default &quot;sysmaster&quot;)</p> <p><b>sqltestquery</b></p>
<p>SQL test query to run on the database specified by the parameter 'dbname' in order to monitor the IDS instance and determine if it's functional or not. If this parameter is unspecified the script will use 'SELECT COUNT(*) FROM systables;' as a default.</p><p>(optional, string, default &quot;SELECT COUNT(*) FROM systables;&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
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
<p>Suggested minimum timeout: 5s.</p>
<p><b>usage</b></p>
<p>Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a ids resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_ids ocf:heartbeat:ids \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a ids resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_ids ocf:heartbeat:ids \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
