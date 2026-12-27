---
title: "ocf_heartbeat_jboss(7)"
name: "ocf_heartbeat_jboss"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_jboss/"
description: "ocf_heartbeat_jboss – Manages a JBoss application server instance"
---

<p>ocf_heartbeat_jboss – Manages a JBoss application server instance</p> <h2>SYNOPSIS</h2>
<pre><code>jboss [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource script for Jboss. It manages a Jboss instance as an HA resource.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>jboss_version</b></p>
<p>The version of JBoss. Default is 5. The usage of JBoss was greatly changed as of JBoss 6. Specify &quot;6&quot; when you use JBoss 6.</p><p>(optional, integer, default 5)</p> <p><b>resource_name</b></p>
<p>The name of the resource. Defaults to the name of the resource instance.</p><p>(unique, optional, string, default &quot;RESOURCE_ID&quot;)</p> <p><b>console</b></p>
<p>A destination of the log of jboss run and shutdown script.</p><p>(unique, optional, string, default &quot;/var/log/RESOURCE_ID.log&quot;)</p> <p><b>shutdown_timeout</b></p>
<p>Timeout for jboss bin/shutdown.sh. We wait for this timeout to expire, then send the TERM and QUIT signals. Finally, the KILL signal is used to terminate the jboss process. You should set the timeout for the stop operation to a value bigger than the sum of the timeout parameters. See also kill_timeout.</p><p>(optional, integer, default 5)</p> <p><b>kill_timeout</b></p>
<p>If bin/shutdown.sh doesn't stop the jboss process, then we send it TERM and QUIT signals, intermittently and once a second. After this timeout expires, if the process is still live, we use the KILL signal. See also shutdown_timeout.</p><p>(optional, integer, default 10)</p> <p><b>user</b></p>
<p>A user name to start a JBoss.</p><p>(optional, string, default &quot;root&quot;)</p> <p><b>statusurl</b></p>
<p>URL to test in the monitor operation.</p><p>(optional, string, default &quot;http://127.0.0.1:8080&quot;)</p> <p><b>java_home</b></p>
<p>Home directory of Java. Defaults to the environment variable JAVA_HOME. If it is not set, then define this parameter.</p><p>(optional, string, no default)</p> <p><b>java_opts</b></p>
<p>Java options.</p><p>(optional, string, no default)</p> <p><b>jboss_home</b></p>
<p>Home directory of Jboss.</p><p>(required, string, no default)</p> <p><b>jboss_base_dir</b></p>
<p>Base directory of JBoss. This parameter is not used in JBoss5.</p><p>(optional, string, no default)</p> <p><b>pstring</b></p>
<p>With this string heartbeat matches for the right process to kill.</p><p>(optional, string, default &quot;java -Dprogram.name=run.sh&quot;)</p> <p><b>run_command</b></p>
<p>JBoss start command.</p><p>(optional, string, default &quot;/bin/run.sh&quot;)</p> <p><b>run_opts</b></p>
<p>Start options to start Jboss with, defaults are from the Jboss-Doku.</p><p>(optional, string, default &quot;-c default&quot;)</p> <p><b>shutdown_opts</b></p>
<p>Stop options to stop Jboss with.</p><p>(optional, string, default &quot;-s 127.0.0.1:1099&quot;)</p> <p><b>rotate_consolelog</b></p>
<p>Rotate console log flag.</p><p>(optional, boolean, default false)</p> <p><b>rotate_value</b></p>
<p>Console log rotation value (default is 86400 seconds).</p><p>(optional, integer, default 86400)</p> <p><b>rotate_logsuffix</b></p>
<p>Rotate console log suffix.</p><p>(optional, integer, default .%F)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 60s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 120s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 30s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a jboss resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_jboss ocf:heartbeat:jboss \
  params \
    jboss_home=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a jboss resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_jboss ocf:heartbeat:jboss \
  jboss_home=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
