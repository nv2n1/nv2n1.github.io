---
title: "vine_worker(1)"
name: "vine_worker"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vine_worker/"
description: "vine_worker – worker process for executing tasks dispatched through TaskVine"
---

<p><b>vine_worker</b> - worker process for executing tasks dispatched through TaskVine</p>
 <h2>SYNOPSIS</h2>
<p>vine_worker [options] &lt;manager_host&gt; &lt;manager_port&gt;</p><p>vine_worker [options] &lt;manager_host:manager_port]&gt;</p><pre><code>vine_worker [options] "&lt;manager_host:manager_port;[manager_host:port;manager_host:port;...]&gt;)</code></pre><p>vine_worker [options] -M &lt;projectname&gt;</p><h2>DESCRIPTION</h2>
<p><b>vine_worker</b> is the worker process for executing tasks dispatched from a manager application built using the <b>TaskVine</b> API. <b>vine_worker</b> connects to the manager application, accepts, runs, and returns tasks dispatched to it. <b>vine_worker</b> caches data obtained from external services and output from recently computed tasks and maintains it on disk to accelerate future applications.</p>

<p>The <b>managerhost</b> and <b>port</b> arguments specify the hostname and port number of the manager application for vine_worker to connect. Several managerhosts and ports may be specified, separated with a semicolon (;), with the worker connecting to any of the managers specified (When specifying multiple managers, remember to escape the ; from shell interpretation, for example, using quotes.)</p>
<p>Alternatevely, the manager may be specified by name, using the <b>-M</b> option.</p>

<p><b>vine_worker</b> can be run locally or deployed remotely on any of the grid or cloud computing environments such as UGE, PBS, SLURM, and HTCondor using <b>vine_submit_workers(1)</b> or <b>vine_factory(1)</b>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -v,--version</b></dt> 
<dd>Show version string.</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Show this help message.</dd> 
<dt><b> -M,--manager-name=<i>&lt;name&gt;</i></b></dt> 
<dd>Set the name of the project this worker should work for. A worker can have multiple projects.</dd> 
<dt><b> -C,--catalog=<i>&lt;catalog&gt;</i></b></dt> 
<dd>Set catalog server to <i>&lt;catalog&gt;</i>. Format: HOSTNAME:PORT</dd> 
<dt><b> -d,--debug=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable debugging for the given subsystem. Try -d all as a start.</dd> 
<dt><b> -o,--debug-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Write debugging output to this file. By default, debugging is sent to stderr (&quot;:stderr&quot;). You may specify logs to be sent to stdout (&quot;:stdout&quot;) instead.</dd> 
<dt><b> --debug-max-rotate=<i>&lt;bytes&gt;</i></b></dt> 
<dd>Set the maximum file size of the debug log. If the log exceeds this size, it is renamed to &quot;filename.old&quot; and a new logfile is opened. (default=10M. 0 disables)</dd> 
<dt><b> --debug-release-reset</b></dt> 
<dd>Debug file will be closed, renamed, and a new one opened after being released from a manager.</dd> 
<dt><b> -P,--password=<i>&lt;pwfile&gt;</i></b></dt> 
<dd>Password file for authenticating to the manager.</dd> 
<dt><b> -t,--timeout=<i>&lt;time&gt;</i></b></dt> 
<dd>Abort after this amount of idle time. (default=900s)</dd> 
<dt><b> --parent-death</b></dt> 
<dd>Exit if parent process dies.</dd> 
<dt><b> -w,--tcp-window-size=<i>&lt;size&gt;</i></b></dt> 
<dd>Set TCP window size.</dd> 
<dt><b> -i,--min-backoff=<i>&lt;time&gt;</i></b></dt> 
<dd>Set initial value for backoff interval when worker fails to connect to a manager. (default=1s)</dd> 
<dt><b> -b,--max-backoff=<i>&lt;time&gt;</i></b></dt> 
<dd>Set maxmimum value for backoff interval when worker fails to connect to a manager. (default=60s)</dd> 
<dt><b> -A,--arch=<i>&lt;arch&gt;</i></b></dt> 
<dd>Set the architecture string the worker reports to its supervisor. (default=the value reported by uname)</dd> 
<dt><b> -O,--os=<i>&lt;os&gt;</i></b></dt> 
<dd>Set the operating system string the worker reports to its supervisor. (default=the value reported by uname)</dd> 
<dt><b> --workspace=<i>&lt;path&gt;</i></b></dt> 
<dd>Set the workspace directory where the worker keeps its cache, task sandboxes, performs data transfers, etc. By default, this directory is /tmp/worker-UID-PID and is deleted when the worker exits. OPTION_LONG(keep-workspace) Do not delete the contents of the workspace on worker exit. This permits the worker to restart at a later time and recover the contents of its cache directory.</dd> 
<dt><b> --cores=<i>&lt;n&gt;</i></b></dt> 
<dd>Set the number of cores this worker should use. Set it to 0 to have the worker use all of the available resources. (default=1)</dd> 
<dt><b> --gpus=<i>&lt;n&gt;</i></b></dt> 
<dd>Set the number of GPUs this worker should use. If less than 0 or not given, try to detect gpus available.</dd> 
<dt><b> --memory=<i>&lt;mb&gt;</i></b></dt> 
<dd>Manually set the amount of memory (in MB) reported by this worker.</dd> 
<dt><b> --disk=<i>&lt;mb&gt;</i></b></dt> 
<dd>Manually set the amount of disk space (in MB) reported by this worker.</dd> 
<dt><b> --wall-time=<i>&lt;s&gt;</i></b></dt> 
<dd>Set the maximum number of seconds the worker may be active.</dd> 
<dt><b> --feature=<i>&lt;feature&gt;</i></b></dt> 
<dd>Specifies a user-defined feature the worker provides (option can be repeated).</dd> 
<dt><b> --volatility=<i>&lt;chance&gt;</i></b></dt> 
<dd>Set the percent chance per minute that the worker will shut down (simulates worker failures, for testing only).</dd> 
<dt><b> --connection-mode=<i>&lt;mode&gt;</i></b></dt> 
<dd>When using -M, override manager preference to resolve its address. One of by_ip, by_hostname, or by_apparent_ip. Default is set by manager.</dd> 
<dt><b> --transfer-port=<i>&lt;port&gt;</i></b></dt> 
<dd>Listening port for worker-worker transfers. (default: any))</dd> 
<dt><b> --contact-hostport=<i>&lt;hostport&gt;</i></b></dt> 
<dd>Explicit contact host:port for worker-worker transfers, e.g., when routing is used. (default: :&lt;transfer_port&gt;)  </dd> 
<dt><b> --ssl</b></dt> 
<dd>Enable tls connection to manager (manager should support it).</dd> 
<dt><b> --tls-sni=<i>&lt;&gt;</i></b></dt> 
<dd>SNI domain name if different from manager hostname. Implies --ssl.    </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>To run <b>vine_worker</b> to join a specific manager process running on host manager.somewhere.edu port 9123:</p>
<dl> 
 
<dd> <pre>% vine_worker manager.somewhere.edu 9123</pre> </dd>
</dl>
<p>To run <b>vine_worker</b> in auto mode with debugging turned on for all subsystems and to accept tasks only from a manager application with project name set to project_A:</p>
<dl> 
 
<dd> <pre>% vine_worker -a -d all -M project_A</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>TaskVine User Manual</b></li> <li><b>vine_worker(1)</b> <b>vine_status(1)</b> <b>vine_factory(1)</b> <b>vine_graph_log(1)</b>    </li>
</ul>
