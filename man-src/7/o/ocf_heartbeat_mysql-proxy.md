---
title: "ocf_heartbeat_mysql-proxy(7)"
name: "ocf_heartbeat_mysql-proxy"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_mysql-proxy/"
description: "ocf_heartbeat_mysql-proxy – Manages a MySQL Proxy instance"
---

<p>ocf_heartbeat_mysql-proxy – Manages a MySQL Proxy instance</p> <h2>SYNOPSIS</h2>
<pre><code>mysql-proxy [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This script manages MySQL Proxy as an OCF resource in a high-availability setup.</p>
<p>The default monitor operation will verify that mysql-proxy is running.</p>
<p>The level 10 monitor operation is left out intentionally for possible future enhancements in conjunction with the admin plugin.</p>
<p>The level 20 monitor operation will perform a SELECT on a given table to verify that the connection to a back-end server is actually working.</p>
<p>Tested with MySQL Proxy 0.8.1 and 0.8.3 on Debian 6.0.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>binary</b></p>
<p>Full path to the MySQL Proxy binary. For example, &quot;/usr/sbin/mysql-proxy&quot;.</p><p>(optional, string, default &quot;/usr/sbin/mysql-proxy&quot;)</p> <p><b>client_binary</b></p>
<p>Location of the MySQL client binary.</p><p>(optional, string, default &quot;mysql&quot;)</p> <p><b>defaults_file</b></p>
<p>Full path to a MySQL Proxy configuration file. For example, &quot;/etc/mysql-proxy.conf&quot;.</p><p>(optional, string, no default)</p> <p><b>proxy_backend_addresses</b></p>
<p>Address:port of the remote back-end servers (default: 127.0.0.1:3306).</p><p>(optional, string, default &quot;127.0.0.1:3306&quot;)</p> <p><b>proxy_read_only_backend_addresses</b></p>
<p>Address:port of the remote (read only) unpromoted-server (default: ).</p><p>(optional, string, no default)</p> <p><b>proxy_address</b></p>
<p>Listening address:port of the proxy server (default: :4040). You can also specify a socket like &quot;/var/run/mysql-proxy.sock&quot;.</p><p>(optional, string, default &quot;:4040&quot;)</p> <p><b>log_level</b></p>
<p>Log all messages of level (error|warning|info|message|debug|) or higher. An empty value disables logging.</p><p>(optional, string, no default)</p> <p><b>keepalive</b></p>
<p>Try to restart the proxy if it crashed (default: ). Valid values: true or false. An empty value equals &quot;false&quot;.</p><p>(optional, string, no default)</p> <p><b>plugins</b></p>
<p>Whitespace separated list of plugins to load (default: ). Note: The admin plugin will be auto-loaded in case you specify an admin_* parameter.</p><p>(optional, string, no default)</p> <p><b>admin_address</b></p>
<p>Listening address:port of the admin plugin (default: 127.0.0.1:4041). Note: The admin plugin will be auto-loaded in case you specify an admin_* parameter.</p><p>(optional, string, default &quot;127.0.0.1:4041&quot;)</p> <p><b>admin_username</b></p>
<p>Username for the admin plugin (default: ). Required since MySQL Proxy 0.8.1, if the admin plugin is loaded. Note: The admin plugin will be auto-loaded in case you specify an admin_* parameter.</p><p>(optional, string, no default)</p> <p><b>admin_password</b></p>
<p>Password for the admin plugin (default: ). Required since MySQL Proxy 0.8.1, if the admin plugin is loaded. Note: The admin plugin will be auto-loaded in case you specify an admin_* parameter.</p><p>(optional, string, no default)</p> <p><b>admin_lua_script</b></p>
<p>Script to execute by the admin plugin. Required since MySQL Proxy 0.8.1, if the admin plugin is loaded. Note: The admin plugin will be auto-loaded in case you specify an admin_* parameter.</p><p>(optional, string, no default)</p> <p><b>test_table</b></p>
<p>Table to be tested in monitor statement (in database.table notation)</p><p>(optional, string, default &quot;mysql.user&quot;)</p> <p><b>test_user</b></p>
<p>MySQL test user</p><p>(optional, string, no default)</p> <p><b>test_passwd</b></p>
<p>MySQL test user password</p><p>(optional, string, no default)</p> <p><b>parameters</b></p>
<p>The MySQL Proxy daemon may be called with additional parameters. Specify any of them here.</p><p>(optional, string, no default)</p> <p><b>pidfile</b></p>
<p>PID file</p><p>(unique, optional, string, default &quot;/run/resource-agents/mysql-proxy-RESOURCE_ID.pid&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 30s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 30s.</p>
<p><b>reload</b></p>
<p>Suggested minimum timeout: 30s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 60s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 30s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a mysql-proxy resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_mysql-proxy ocf:heartbeat:mysql-proxy \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;60s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a mysql-proxy resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_mysql-proxy ocf:heartbeat:mysql-proxy \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;60s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
