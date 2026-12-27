---
title: "ocf_heartbeat_apache(7)"
name: "ocf_heartbeat_apache"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_apache/"
description: "ocf_heartbeat_apache – Manages an Apache Web server instance"
---

<p>ocf_heartbeat_apache – Manages an Apache Web server instance</p> <h2>SYNOPSIS</h2>
<pre><code>apache [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This is the resource agent for the Apache Web server. This resource agent operates both version 1.x and version 2.x Apache servers.</p>
<p>The start operation ends with a loop in which monitor is repeatedly called to make sure that the server started and that it is operational. Hence, if the monitor operation does not succeed within the start operation timeout, the apache resource will end with an error status.</p>
<p>The monitor operation by default loads the server status page which depends on the mod_status module and the corresponding configuration file (usually /etc/apache2/mod_status.conf). Make sure that the server status page works and that the access is allowed *only* from localhost (address 127.0.0.1). See the statusurl and testregex attributes for more details.</p>
<p>See also http://httpd.apache.org/</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>configfile</b></p>
<p>The full pathname of the Apache configuration file. This file is parsed to provide defaults for various other resource agent parameters.</p><p>(unique, optional, string, default &quot;/etc/httpd/conf/httpd.conf&quot;)</p> <p><b>httpd</b></p>
<p>The full pathname of the httpd binary (optional).</p><p>(optional, string, default &quot;/usr/sbin/httpd&quot;)</p> <p><b>port</b></p>
<p>A port number that we can probe for status information using the statusurl. This will default to the port number found in the configuration file, or 80, if none can be found in the configuration file.</p><p>(optional, integer, no default)</p> <p><b>statusurl</b></p>
<p>The URL to monitor (the apache server status page by default). If left unspecified, it will be inferred from the apache configuration file.</p><p>If you set this, make sure that it succeeds *only* from the localhost (127.0.0.1). Otherwise, it may happen that the cluster complains about the resource being active on multiple nodes.</p>
<p>(optional, string, no default)</p> <p><b>testregex</b></p>
<p>Regular expression to match in the output of statusurl. Case insensitive.</p><p>(optional, string, default &quot;exists, but impossible to show in a human readable format (try grep testregex)&quot;)</p> <p><b>client</b></p>
<p>Client to use to query to Apache. If not specified, the RA will try to find one on the system. Currently, wget and curl are supported. For example, you can set this parameter to &quot;curl&quot; if you prefer that to wget.</p><p>(optional, string, no default)</p> <p><b>testurl</b></p>
<p>URL to test. If it does not start with &quot;http&quot;, then it's considered to be relative to the Listen address.</p><p>(optional, string, no default)</p> <p><b>testregex10</b></p>
<p>Regular expression to match in the output of testurl. Case insensitive.</p><p>(optional, string, no default)</p> <p><b>testconffile</b></p>
<p>A file which contains test configuration. Could be useful if you have to check more than one web application or in case sensitive info should be passed as arguments (passwords). Furthermore, using a config file is the only way to specify certain parameters.</p><p>Please see README.webapps for examples and file description.</p>
<p>(optional, string, no default)</p> <p><b>testname</b></p>
<p>Name of the test within the test configuration file.</p><p>(optional, string, no default)</p> <p><b>options</b></p>
<p>Extra options to apply when starting apache. See man <a href="/docs/linux/man/8-httpd/">httpd</a>(8).</p><p>(optional, string, no default)</p> <p><b>envfiles</b></p>
<p>Files (one or more) which contain extra environment variables. If you want to prevent script from reading the default file, set this parameter to empty string.</p><p>(optional, string, default &quot;/etc/apache2/envvars&quot;)</p> <p><b>use_ipv6</b></p>
<p>We will try to detect if the URL (for monitor) is IPv6, but if that doesn't work set this to true to enforce IPv6.</p><p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 40s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 60s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 30s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a apache resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_apache ocf:heartbeat:apache \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a apache resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_apache ocf:heartbeat:apache \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
