---
title: "ocf_heartbeat_slapd(7)"
name: "ocf_heartbeat_slapd"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_slapd/"
description: "ocf_heartbeat_slapd – Manages a Stand-alone LDAP Daemon (slapd) instance"
---

<p>ocf_heartbeat_slapd – Manages a Stand-alone LDAP Daemon (slapd) instance</p> <h2>SYNOPSIS</h2>
<pre><code>slapd [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource script for Stand-alone LDAP Daemon (slapd). It manages a slapd instance as an OCF resource.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>slapd</b></p>
<p>Full path to the slapd binary. For example, &quot;/usr/sbin/slapd&quot;.</p><p>(optional, string, default &quot;/usr/sbin/slapd&quot;)</p> <p><b>ldapsearch</b></p>
<p>Full path to the ldapsearch binary. For example, &quot;/usr/bin/ldapsearch&quot;.</p><p>(optional, string, default &quot;ldapsearch&quot;)</p> <p><b>config</b></p>
<p>Full path to a slapd configuration directory or a slapd configuration file. For example, &quot;/etc/ldap/slapd.d&quot; or &quot;/etc/ldap/slapd.conf&quot;.</p><p>(unique, optional, string, no default)</p> <p><b>pidfile</b></p>
<p>File to read the PID from; read from olcPidFile/pidfile in config if not set.</p><p>(optional, string, no default)</p> <p><b>user</b></p>
<p>User name or id slapd will run with. The group id is also changed to this user's gid, unless the group parameter is used to override.</p><p>(optional, string, no default)</p> <p><b>group</b></p>
<p>Group name or id slapd will run with.</p><p>(optional, string, no default)</p> <p><b>services</b></p>
<p>LDAP (and other scheme) URLs slapd will serve. For example, &quot;ldap://127.0.0.1:389 ldaps:/// ldapi:///&quot;</p><p>(unique, optional, string, default &quot;ldap:///&quot;)</p> <p><b>watch_suffix</b></p>
<p>Suffix (database backend) that will be monitored for availability. Multiple suffixes can be specified by providing a space separated list. By providing one or more suffixes here, the ignore_suffix parameter is discarded. All suffixes will be monitored if left blank.</p><p>(optional, string, no default)</p> <p><b>ignore_suffix</b></p>
<p>Suffix (database backend) that will not be monitored for availability. Multiple suffixes can be specified by providing a space separated list. No suffix will be excluded if left blank.</p><p>(optional, string, no default)</p> <p><b>bind_dn</b></p>
<p>Distinguished Name used to bind to the LDAP directory for testing. Leave blank to bind to the LDAP directory anonymously.</p><p>(optional, string, no default)</p> <p><b>password</b></p>
<p>Password used to bind to the LDAP directory for testing.</p><p>(optional, string, no default)</p> <p><b>parameters</b></p>
<p>slapd may be called with additional parameters. Specify any of them here.</p><p>(optional, string, no default)</p> <p><b>stop_escalate</b></p>
<p>Number of seconds to wait for shutdown (using SIGTERM) before resorting to SIGKILL</p><p>(optional, integer, default 15)</p> <p><b>maxfiles</b></p>
<p>Maximum number of open files (for ulimit -n)</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 60s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a slapd resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_slapd ocf:heartbeat:slapd \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;60s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a slapd resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_slapd ocf:heartbeat:slapd \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;60s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
