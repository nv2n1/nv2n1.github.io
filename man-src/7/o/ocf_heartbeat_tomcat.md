---
title: "ocf_heartbeat_tomcat(7)"
name: "ocf_heartbeat_tomcat"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_tomcat/"
description: "ocf_heartbeat_tomcat – Manages a Tomcat servlet environment instance"
---

<p>ocf_heartbeat_tomcat – Manages a Tomcat servlet environment instance</p> <h2>SYNOPSIS</h2>
<pre><code>tomcat [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource script for Tomcat. It manages a Tomcat instance as a cluster resource.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>tomcat_name</b></p>
<p>The name of the resource, added as a Java parameter in JAVA_OPTS:</p><p>-Dname=&lt;tomcat_name&gt; to Tomcat process on start. Used to ensure process is still running and must be unique.</p>
<p>(unique, optional, string, default &quot;tomcat&quot;)</p> <p><b>script_log</b></p>
<p>Log file, used during start and stop operations.</p><p>(unique, optional, string, default &quot;/var/log/tomcat.log&quot;)</p> <p><b>tomcat_stop_timeout</b></p>
<p>Time-out for stop operation. DEPRECATED</p><p>(optional, integer, no default)</p> <p><b>tomcat_suspend_trialcount</b></p>
<p>Maximum number of times to retry stop operation before suspending and killing Tomcat. DEPRECATED. Does not retry.</p><p>(optional, integer, no default)</p> <p><b>tomcat_user</b></p>
<p>The user who starts Tomcat.</p><p>(optional, string, default &quot;root&quot;)</p> <p><b>statusurl</b></p>
<p>URL for state confirmation.</p><p>(optional, string, default &quot;http://127.0.0.1:8080&quot;)</p> <p><b>max_stop_time</b></p>
<p>Number of seconds to wait during a stop before drastic measures (force kill) are used on the tomcat process. This number MUST be less than your cluster stop timeout for the resource. The default value is five seconds before the timeout value of stop operation. When it is over this value, it stops a process in kill commands. This parameter is only effective on Tomcat 6 or later.</p><p>(optional, integer, no default)</p> <p><b>java_home</b></p>
<p>Home directory of Java.</p><p>(required, string, no default)</p> <p><b>java_opts</b></p>
<p>Java JVM options used on start and stop.</p><p>(optional, string, no default)</p> <p><b>catalina_home</b></p>
<p>Home directory of Tomcat.</p><p>(required, string, no default)</p> <p><b>catalina_base</b></p>
<p>Instance directory of Tomcat</p><p>(unique, optional, string, no default)</p> <p><b>catalina_out</b></p>
<p>Log file name of Tomcat</p><p>(unique, optional, string, default &quot;/logs/catalina.out&quot;)</p> <p><b>catalina_pid</b></p>
<p>A PID file name for Tomcat.</p><p>(unique, optional, string, no default)</p> <p><b>force_systemd</b></p>
<p>Force use of systemd when available.</p><p>(optional, string, default &quot;0&quot;)</p> <p><b>tomcat_start_script</b></p>
<p>Absolute path to the custom tomcat start script to use.</p><p>(optional, string, no default)</p> <p><b>tomcat_start_opts</b></p>
<p>Tomcat start options.</p><p>(optional, string, no default)</p> <p><b>catalina_opts</b></p>
<p>Catalina options, for the start operation only.</p><p>(optional, string, no default)</p> <p><b>catalina_tmpdir</b></p>
<p>Temporary directory of Tomcat</p><p>(unique, optional, string, no default)</p> <p><b>catalina_rotate_log</b></p>
<p>Rotate catalina.out flag.</p><p>(optional, boolean, default NO)</p> <p><b>catalina_rotatetime</b></p>
<p>catalina.out rotation interval (seconds).</p><p>(optional, integer, default 86400)</p> <p><b>java_endorsed_dirs</b></p>
<p>Java_endorsed_dirs of tomcat</p><p>(unique, optional, string, no default)</p> <p><b>logging_config</b></p>
<p>Logging_config of tomcat</p><p>(unique, optional, string, no default)</p> <p><b>logging_manager</b></p>
<p>Logging_manager of tomcat</p><p>(unique, optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 60s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 120s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 60s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a tomcat resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_tomcat ocf:heartbeat:tomcat \
  params \
    java_home=<i>string</i> \
    catalina_home=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a tomcat resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_tomcat ocf:heartbeat:tomcat \
  java_home=<i>string</i> \
  catalina_home=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
