---

title: "pmdanginx(1)"
name: "pmdanginx"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdanginx/"
description: "pmdanginx – nginx performance metrics domain agent (PMDA)"
---

<p><b>pmdanginx</b> - nginx performance metrics domain agent (PMDA)</p> <h2>DESCRIPTION</h2>
<p><b>pmdanginx</b> is a Performance Metrics Domain Agent (PMDA) which exports performance metrics from <b><a href="/docs/linux/man/8-nginx/">nginx</a></b>(8) - an HTTP and reverse proxy server, a mail proxy server, and a generic TCP proxy server.</p> <h2>INSTALLATION</h2>
<p>This PMDA requires that the <b>nginx</b> stub_status module is active and available at <b>http://localhost/nginx_status</b>.</p>
<p>In order to enable this module, the &quot;server&quot; section of the <i>nginx.conf</i> configuration file should contain the following.</p>

<pre>location /nginx_status {
    stub_status on;
    access_log off;
    allow 127.0.0.1;
    allow ::1;
    deny all;
}</pre><p>Instrumentation availability can be verified using these commands (compile-time then run-time checks):</p>
 <pre># nginx -V 2&gt;&amp;1 | grep -o with-http_stub_status_module
# curl http://localhost/nginx_status</pre> <p>Install the nginx PMDA by using the Install script as root:</p>
 <pre># cd $PCP_PMDAS_DIR/nginx
# ./Install</pre> <p>To uninstall, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/nginx
# ./Remove</pre> <p><b>pmdanginx</b> is launched by <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) and should never be executed directly. The Install and Remove scripts notify <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMDAS_DIR/nginx/nginx.conf</b></dt> 
<dd>optional configuration file for <b>pmdanginx</b></dd> 
<dt><b>$PCP_PMDAS_DIR/nginx/Install</b></dt> 
<dd>installation script for the <b>pmdanginx</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/nginx/Remove</b></dt> 
<dd>undo installation script for the <b>pmdanginx</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/nginx.log</b></dt> 
<dd>default log file for error messages from <b>pmdanginx</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and <b><a href="/docs/linux/man/8-nginx/">nginx</a></b>(8).</p>
