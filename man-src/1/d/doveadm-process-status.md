---
title: "doveadm-process-status(1)"
name: "doveadm-process-status"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-process-status/"
description: "doveadm-process-status – Show information about dovecot processes"
---

<p><b>doveadm-process-status</b> - Show information about dovecot processes</p> <h2>SYNOPSIS</h2>
<pre><code>doveadm [GLOBAL OPTIONS] process status
    [service [...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>doveadm process status</b> produces a table with a line for each process, containing the following details:</p>
<p><i>name</i></p> <p>the name of the process</p> 

<p><i>pid</i></p> <p>the pid of the process</p> 

<p><i>available_count</i></p> <p>the number of further clients that can connect to the process</p> 

<p><i>total_count</i></p> <p>the number of connected clients</p> 

<p><i>idle_start</i></p> <p>timestamp when the process entered the idle status, 0 if active</p> 

<p><i>last_status_update</i></p> <p>timestamp of the latest update from the process</p> 

<p><i>last_kill_sent</i></p> <p>timestamp of the latest SIGINT signal sent to the process</p> 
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
<p><i>service</i> (optional)</p> <p>Filters the processes according to the specified service or services. By default, all dovecot processes are listed.</p> 
 <h2>EXAMPLES</h2> <pre>doveadm process status</pre>  <pre>name   pid    available_count total_count idle_start last_status_update last_kill_sent
stats  132400 999             5           0          1685365436         0
log    132356 971             29          0          1685352909         0
config 132357 999             6           0          1685365436         0
anvil  132355 1000            0           1685352908 1685352908         0</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1), doveadm-service-status(1)</p>
