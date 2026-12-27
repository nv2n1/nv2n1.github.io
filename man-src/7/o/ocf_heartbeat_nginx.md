---
title: "ocf_heartbeat_nginx(7)"
name: "ocf_heartbeat_nginx"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_nginx/"
description: "ocf_heartbeat_nginx – Manages an Nginx web/proxy server instance"
---

<p>ocf_heartbeat_nginx – Manages an Nginx web/proxy server instance</p> <h2>SYNOPSIS</h2>
<pre><code>nginx [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This is the resource agent for the Nginx web/proxy server. This resource agent does not monitor POP or IMAP servers, as we don't know how to determine meaningful status for them.</p>
<p>The start operation ends with a loop in which monitor is repeatedly called to make sure that the server started and that it is operational. Hence, if the monitor operation does not succeed within the start operation timeout, the nginx resource will end with an error status.</p>
<p>The default monitor operation will verify that nginx is running.</p>
<p>The level 10 monitor operation by default will try and fetch the /nginx_status page - which is commented out in sample nginx configurations. Make sure that the /nginx_status page works and that the access is restricted to localhost (address 127.0.0.1) plus whatever places _outside the cluster_ you want to monitor the server from. See the status10url and status10regex attributes for more details.</p>
<p>The level 20 monitor operation will perform a more complex set of tests from a configuration file.</p>
<p>The level 30 monitor operation will run an external command to perform an arbitrary monitoring operation.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>configfile</b></p>
<p>The full pathname of the Nginx configuration file. This file is parsed to provide defaults for various other resource agent parameters.</p><p>(unique, optional, string, no default)</p> <p><b>httpd</b></p>
<p>The full pathname of the httpd binary (optional).</p><p>(optional, string, default &quot;/usr/sbin/httpd&quot;)</p> <p><b>port</b></p>
<p>A port number that we can probe for status information using the statusurl. This will default to the port number found in the configuration file, or 80, if none can be found in the configuration file.</p><p>(optional, integer, no default)</p> <p><b>status10url</b></p>
<p>The URL to monitor (the nginx server status page by default) when given a level 10 monitor operation. If left unspecified, it will be inferred from the nginx configuration file, or defaulted to /nginx_status.</p><p>If you set this, make sure that it succeeds *only* from the localhost (127.0.0.1) and no other cluster nodes. Otherwise, the cluster software may complain about it being active on multiple nodes.</p>
<p>(optional, string, no default)</p> <p><b>status10regex</b></p>
<p>Regular expression to match in the output of status10url. Case insensitive.</p><p>(optional, string, default &quot;Reading: [0-9]+ Writing: [0-9]+ Waiting: [0-9]+&quot;)</p> <p><b>testclient</b></p>
<p>Client to use to query to Nginx for level 10 and level 20 tests. If not specified, the RA will try to find one on the system. Currently, wget and curl are supported, with curl being preferred. For example, you can set this parameter to &quot;wget&quot; if you prefer that to curl.</p><p>(optional, string, no default)</p> <p><b>test20url</b></p>
<p>URL to test. If it does not start with &quot;http&quot;, then it's considered to be relative to the document root address.</p><p>(optional, string, no default)</p> <p><b>test20regex</b></p>
<p>Regular expression to match in the output of test20url. Case insensitive.</p><p>(optional, string, no default)</p> <p><b>test20conffile</b></p>
<p>A file which contains a more complex test configuration. Could be useful if you have to check more than one web application or in case sensitive info should be passed as arguments (passwords). Furthermore, using a config file is the only way to specify certain parameters.</p><p>Please see README.webapps for examples and file description.</p>
<p>(optional, string, no default)</p> <p><b>test20name</b></p>
<p>Name of the test within the test configuration file.</p><p>(optional, string, no default)</p> <p><b>external_monitor30_cmd</b></p>
<p>Command string to run which implements level 30 monitoring.</p><p>(optional, string, no default)</p> <p><b>options</b></p>
<p>Extra options to apply when starting nginx.</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 40s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 60s.</p>
<p><b>reload</b></p>
<p>Suggested minimum timeout: 40s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 30s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 10s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 30s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 45s. Suggested interval: 60s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 60s. Suggested interval: 61s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a nginx resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_nginx ocf:heartbeat:nginx \
  op monitor timeout=&quot;30s&quot; depth=&quot;0&quot; interval=&quot;10s&quot; \
  op monitor timeout=&quot;30s&quot; depth=&quot;10&quot; interval=&quot;30s&quot; \
  op monitor timeout=&quot;45s&quot; depth=&quot;20&quot; interval=&quot;60s&quot; \
  op monitor timeout=&quot;60s&quot; depth=&quot;30&quot; interval=&quot;61s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a nginx resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_nginx ocf:heartbeat:nginx \
  op monitor timeout=&quot;30s&quot; OCF_CHECK_LEVEL=&quot;0&quot; interval=&quot;10s&quot; \
  op monitor timeout=&quot;30s&quot; OCF_CHECK_LEVEL=&quot;10&quot; interval=&quot;30s&quot; \
  op monitor timeout=&quot;45s&quot; OCF_CHECK_LEVEL=&quot;20&quot; interval=&quot;60s&quot; \
  op monitor timeout=&quot;60s&quot; OCF_CHECK_LEVEL=&quot;30&quot; interval=&quot;61s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
