---
title: "doveadm-service-status(1)"
name: "doveadm-service-status"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-service-status/"
description: "doveadm-service-status – Show information about dovecot services"
---

<p><b>doveadm-service-status</b> - Show information about dovecot services</p> <h2>SYNOPSIS</h2>
<pre><code>doveadm [GLOBAL OPTIONS] service status
    [service [...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>doveadm service status</b> produces a table with a line for each service, containing the following details:</p>
<p><i>name</i></p> <p>the name of the service</p> 

<p><i>process_count</i></p> <p>the number of processes actually running for the service</p> 

<p><i>process_avail</i></p> <p>the number of additional processes that can be spawned for the service</p> 

<p><i>process_limit</i></p> <p>the maximum number of processes that can be active for the service</p> 

<p><i>client_limit</i></p> <p>the maximum number of connections that the service will handle simultaneously</p> 

<p><i>throttle_secs</i></p> <p>seconds to wait before launching another process when processes are dying unexpectedly early for the service</p> 

<p><i>exit_failure_last</i></p> <p>timestamp when the last process was terminated abnormally for the service</p> 

<p><i>exit_failures_in_sec</i></p> <p>number of abnormally terminated processes for the service in the last second</p> 

<p><i>last_drop_warning</i></p> <p>timestamp when the last time a &quot;dropping client connections&quot; warning was logged</p> 

<p><i>listen_pending</i></p> <p>if the master process is queuing connections that need to be dispatched</p> 

<p><i>listening</i></p> <p>if service is listening</p> 

<p><i>doveadm_stop</i></p> <p>if the service has been stopped by <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p> 

<p><i>process_total</i></p> <p>the total number of processes forked for the service since the service start.</p> 
 <h2>GLOBAL OPTIONS</h2>
<p>Global <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) <i>options</i>:</p>
<p><b>-D</b></p> <p>Enables <i>verbosity</i> and debug messages.</p> 

<p><b>-O</b></p> <p>Do not read any config file, just use defaults. The <b>dovecot_storage_version</b> setting defaults to the latest version, but can be overridden with <b>-o</b>.</p> 

<p><b>-k</b></p> <p>Preserve entire environment for doveadm, not just <b>import_environment</b> setting.</p> 

<p><b>-v</b></p> <p>Enables verbosity, including progress counter.</p> 

<p><b>-i</b> <i>instance-name</i></p> <p>If using multiple Dovecot instances, choose the config file based on this instance name.</p>
<p>See <b>instance_name</b> setting for more information.</p> 

<p><b>-c</b> <i>config-file</i></p> <p>Read configuration from the given <i>config-file</i>. By default it first reads config socket, and then falls back to <i>/etc/dovecot/dovecot.conf</i>. You can also point this to config socket of some instance running compatible version.</p> 

<p><b>-o</b> <i>setting</i><b>=</b><i>value</i></p> <p>Overrides the configuration <i>setting</i> from <i>/etc/dovecot/dovecot.conf</i> and from the userdb with the given <i>value</i>. In order to override multiple settings, the <b>-o</b> option may be specified multiple times.</p> 

<p><b>-f</b> <i>formatter</i></p> <p>Specifies the <i>formatter</i> for formatting the output. Supported formatters are:</p>
<p><b>flow</b></p> <p>prints each line with <i>key</i><b>=</b><i>value</i> pairs.</p> 
<p><b>json</b></p> <p>prints a JSON array of JSON objects.</p> 
<p><b>pager</b></p> <p>prints each <i>key</i>: <i>value</i> pair on its own line and separates records with form feed character (<b>^L</b>).</p> 
<p><b>tab</b></p> <p>prints a table header followed by tab separated value lines.</p> 
<p><b>table</b></p> <p>prints a table header followed by adjusted value lines.</p> 

 <h2>ARGUMENTS</h2>
<p><i>service</i> (optional)</p> <p>Filters the list according to the specified service or services. By default, all dovecot services are listed.</p> 
 <h2>EXAMPLES</h2> <pre>doveadm service status</pre>  <pre>name: imap-login
process_count: 0
process_avail: 0
process_limit: 1
client_limit: 1000
throttle_secs: 0
exit_failure_last: 0
exit_failures_in_sec: 0
last_drop_warning: 0
listen_pending: n
listening: y
doveadm_stop: n
process_total: 0</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1), doveadm-process-status(1)</p>
