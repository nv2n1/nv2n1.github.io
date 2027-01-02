---
title: "work_queue_worker(1)"
name: "work_queue_worker"
section: "1"
letter: "w"
url: "/docs/linux/man/1-work_queue_worker/"
description: "work_queue_worker – worker process for executing tasks dispatched through Work Queue"
---

<p><b>work_queue_worker</b> - worker process for executing tasks dispatched through Work Queue</p>
 <h2>SYNOPSIS</h2>
<p>work_queue_worker [options] &lt;manager_host&gt; &lt;manager_port&gt;</p><p>work_queue_worker [options] &lt;manager_host:manager_port]&gt;</p><pre><code>work_queue_worker [options] "&lt;manager_host:manager_port;[manager_host:manager_port;manager_host:manager_port;...]&gt;)</code></pre><p>work_queue_worker [options] -M &lt;projectname&gt;</p><h2>DESCRIPTION</h2>
<p><b>work_queue_worker</b> is the worker process for executing tasks dispatched from a manager application built using the <b>Work Queue</b> API. <b>work_queue_worker</b> connects to the manager application, accepts, runs, and returns tasks dispatched to it.</p>

<p>The <b>managerhost</b> and <b>port</b> arguments specify the hostname and port number of the manager application for work_queue_worker to connect. Several managerhosts and ports may be specified, separated with a semicolon (;), with the worker connecting to any of the managers specified (When specifying multiple managers, remember to escape the ; from shell interpretation, for example, using quotes.)</p>
<p>Alternatevely, the manager may be specified by name, using the <b>-M</b> option.</p>

<p><b>work_queue_worker</b> can be run locally or deployed remotely on any of the grid or cloud computing environments such as UGE, PBS, SLURM, and HTCondor using <b>uge_submit_workers(1)</b>, <b>pbs_submit_workers(1)</b>, <b>slurm_submit_workers()</b>, and <b>condor_submit_workers(1)</b> respectively.</p>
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
<dt><b> --foreman</b></dt> 
<dd>Enable foreman mode.</dd> 
<dt><b> -f,--foreman-name=<i>&lt;name&gt;</i></b></dt> 
<dd>Set the project name of this foreman to <i>&lt;project&gt;</i>. Implies --foreman.</dd> 
<dt><b> --foreman-port=<i>&lt;port[:highport]&gt;</i></b></dt> 
<dd>Set the port for the foreman to listen on. If <i>&lt;highport&gt;</i> is specified the port is chosen from between <i>&lt;port&gt;</i> and <i>&lt;highport&gt;</i>. Implies --foreman.</dd> 
<dt><b> -Z,--foreman-port-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Select port to listen to at random and write to this file. Implies --foreman.</dd> 
<dt><b> -F,--fast-abort=<i>&lt;mult&gt;</i></b></dt> 
<dd>Set the fast abort multiplier for foreman (default=disabled).</dd> 
<dt><b> --specify-log=<i>&lt;logfile&gt;</i></b></dt> 
<dd>Send statistics about foreman to this file.</dd> 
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
<dt><b> -s,--workdir=<i>&lt;path&gt;</i></b></dt> 
<dd>Set the location where the worker should create its working directory. (default=/tmp). Also configurable through environment variables <b>CCTOOLS_TEMP</b> or <b>TMPDIR</b>.</dd> 
<dt><b> --bandwidth=<i>&lt;mbps&gt;</i></b></dt> 
<dd>Set the maximum bandwidth the foreman will consume in Mbps. (default=unlimited)</dd> 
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
<dd>When using -M, override manager preference to resolve its address. One of by_ip, by_hostname, or by_apparent_ip. Default is set by manager.   </dd>
</dl> <h2>FOREMAN MODE</h2>
<p><b>work_queue_worker</b> can also be run in <b>foreman</b> mode, in which it connects to a manager as a worker while acting as a manager itself. Any tasks the foreman receives from its manager are sent to its subordinate worker processes.</p>

<p><b>Foreman</b> mode is enabled by either specifying a port to listen on using the <b>--foreman --foreman-port </b><i>&lt;port&gt;</i><b></b><i> option or by</i> <i>setting the mode directly with the </i><b>--foreman --foreman-name </b><i>&lt;foreman_name&gt;</i><b></b><i></i> <i>option. The foreman works for the manager specified with the with the </i><b>-M </b><i>&lt;project name&gt;</i><b></b><i> flag.</i></p>
 <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>To run <b>work_queue_worker</b> to join a specific manager process running on host manager.somewhere.edu port 9123:</p>
<dl> 
 
<dd> <pre>% work_queue_worker manager.somewhere.edu 9123</pre> </dd>
</dl>
<p>To run <b>work_queue_worker</b> in auto mode with debugging turned on for all subsystems and to accept tasks only from a manager application with project name set to project_A:</p>
<dl> 
 
<dd> <pre>% work_queue_worker -a -d all -M project_A</pre> </dd>
</dl>
<p>To run <b>work_queue_worker</b> as a foreman working for project_A and advertising itself as foreman_A1:</p>
<dl> 
 
<dd> <pre>% work_queue_worker --foreman -M project_A -f foreman_A1</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Work Queue User Manual</b></li> <li><b>work_queue_worker(1)</b> <b>work_queue_status(1)</b> <b>work_queue_factory(1)</b> <b>condor_submit_workers(1)</b> <b>uge_submit_workers(1)</b> <b>torque_submit_workers(1)</b>    </li>
</ul>
