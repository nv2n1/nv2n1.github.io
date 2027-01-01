---
title: "pcsd(8)"
name: "pcsd"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pcsd/"
description: "pcsd – pacemaker/corosync configuration system daemon"
---

<p>pcsd – pacemaker/corosync configuration system daemon</p>
 <h2>SYNOPSIS</h2>
<pre><code>pcsd
pcsd --version [--full]</code></pre><h2>DESCRIPTION</h2>
<p>Daemon for controlling and configuring pacemaker/corosync clusters via pcs.</p>

<dl> 
<dt><b>--version</b></dt> 
<dd>Print pcsd version information. List pcsd capabilities if <b>--full</b> is specified.  </dd>
</dl> <h2>ENVIRONMENT</h2> <h3>Network and SSL/TLS Settings</h3>
<dl> 
<dt><b>PCSD_BIND_ADDR=&lt;string&gt;</b></dt> 
<dd>List of IP addresses pcsd should bind to delimited by ',' character.</dd> 
<dt><b>PCSD_PORT=&lt;string&gt;</b></dt> 
<dd>Port on which pcsd should be available.</dd> 
<dt><b>PCSD_SSL_OPTIONS=&lt;string&gt;</b></dt> 
<dd>SSL/TLS options delimited by ',' character. This is usually used to set SSL/TLS protocols accepted by pcsd. List of valid options can be obtained by running: ruby -e 'require &quot;openssl&quot;; puts OpenSSL::SSL.constants.grep /^OP_/'</dd> 
<dt><b>PCSD_SSL_CIPHERS=&lt;string&gt;</b></dt> 
<dd>SSL/TLS ciphers accepted by pcsd.  </dd>
</dl> <h3>Web UI Settings</h3>
<dl> 
<dt><b>PCSD_SESSION_LIFETIME=&lt;integer&gt;</b></dt> 
<dd>Web UI session lifetime in seconds.  </dd>
</dl> <h3>Proxy Settings</h3>
<p>See ENVIRONMENT section in <a href="/docs/linux/man/1-curl/">curl</a>(1) man page for more details.</p>
<dl> 
<dt><b>https_proxy=&lt;string&gt;, HTTPS_PROXY=&lt;string&gt;</b></dt> 
<dd>Proxy server address for node to node communication.</dd> 
<dt><b>all_proxy=&lt;string&gt;, ALL_PROXY=&lt;string&gt;</b></dt> 
<dd>Proxy server address for node to node communication.</dd> 
<dt><b>no_proxy=&lt;string&gt;, NO_PROXY=&lt;string&gt;</b></dt> 
<dd>List of hostnames for which proxy is not used.  </dd>
</dl> <h3>Miscellaneous Settings</h3>
<dl> 
<dt><b>PCSD_DEBUG=&lt;boolean&gt;</b></dt> 
<dd>Set to <b>true</b> for advanced pcsd debugging information.</dd> 
<dt><b>PCSD_RESTART_AFTER_REQUESTS=&lt;integer&gt;</b></dt> 
<dd>Number of requests after which the Ruby server will be restarted to reduce memory footprint. To disable restarts, set 0, other numbers lower than 50 are interpreted as 50. Invalid values are ignored and the default (200) is set instead.  </dd>
</dl> <h2>FILES</h2>
<p>All files described in this section are located in <b>/var/lib/pcsd/</b>. They are not meant to be edited manually unless said otherwise.</p>
 <h3>cfgsync_ctl</h3>
<p>This JSON file controls pcsd and cluster configuration files synchronization across cluster nodes which pcsd is doing automatically in the background. This file can be safely edited manually. <br/> Example: <br/> { <br/> &quot;file_backup_count&quot;: 50, <br/> &quot;thread_disabled&quot;: false, <br/> &quot;thread_interval&quot;: 600, <br/> &quot;thread_interval_previous_not_connected&quot;: 60, <br/> &quot;thread_paused_until&quot;: 1487780453 <br/> }</p>

<dl> 
<dt><b>file_backup_count</b></dt> 
<dd>How many backup files should be kept for each synchronized file.</dd> 
<dt><b>thread_disabled</b></dt> 
<dd>Set this to <b>true</b> to completely disable the synchronization.</dd> 
<dt><b>thread_interval</b></dt> 
<dd>How often in seconds should pcsd ask other nodes if the synchronized files have changed.</dd> 
<dt><b>thread_interval_previous_not_connected</b></dt> 
<dd>How often in seconds should pcsd ask other nodes if the synchronized files have changed if during the previous attempt pcsd was unable to connect to at least two nodes.</dd> 
<dt><b>thread_paused_until</b></dt> 
<dd>Disable the synchronization until the set unix timestamp.  </dd>
</dl> <h3>known-hosts</h3>
<p>This JSON file stores information about hosts known to the local pcsd which are used to login to remote instances of pcsd. Stored information include host addresses, pcsd ports and authentication tokens.</p>
 <h3>pcs_settings.conf</h3>
<p>This JSON file contains web UI and cluster configuration such as clusters managed from web UI and cluster permissions.</p>
 <h3>pcs_users.conf</h3>
<p>This JSON file stores authentication tokens accepted by local instance of pcsd.</p>
 <h3>pcsd.cookiesecret</h3>
<p>Web UI cookie secret.</p>
 <h3>pcsd.crt, pcsd.key</h3>
<p>These files contain pcsd server certificate and private key.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8) <b>pcs_snmp_agent</b>(8)</p>
<p><b><a href="/docs/linux/man/1-curl/">curl</a></b>(1)</p>
