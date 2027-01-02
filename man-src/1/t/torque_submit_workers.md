---
title: "torque_submit_workers(1)"
name: "torque_submit_workers"
section: "1"
letter: "t"
url: "/docs/linux/man/1-torque_submit_workers/"
description: "torque_submit_workers – submit work_queue_worker to a Torque cluster."
---

<p><b>torque_submit_workers</b> - submit work_queue_worker to a Torque cluster.</p>
 <h2>SYNOPSIS</h2>
<pre><code>torque_submit_workers [options] &lt;servername&gt; &lt;port&gt; &lt;num-workers&gt;</code></pre><h2>DESCRIPTION</h2>
<p>torque_submit_workers schedules the execution of <b>work_queue_worker(1)</b> on the Torque batch system through its job submission interface, qsub. The number of <b>work_queue_worker</b> scheduled and run is given by the <b>num-workers</b> argument.</p>
<p>The <b>servername</b> and <b>port</b> arguments specify the hostname and port number of the manager for the work_queue_worker to connect. These two arguments become optional when the auto mode option is specified for work_queue_worker.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -M</b></dt> 
<dd>name)Name of the preferred manager for worker.</dd> 
<dt><b> -c <i>&lt;cores&gt;</i></b></dt> 
<dd>Set the number of cores each worker should use (0=auto). (default=1)</dd> 
<dt><b> -C <i>&lt;catalog&gt;</i></b></dt> 
<dd>Set catalog server for work_queue_worker to <i>&lt;catalog&gt;</i>. <i>&lt;catalog&gt;</i> format: HOSTNAME:PORT.</dd> 
<dt><b> -C <i>&lt;catalog&gt;</i></b></dt> 
<dd>Set catalog server for work_queue_worker to <i>&lt;catalog&gt;</i>. <i>&lt;catalog&gt;</i> format: HOSTNAME:PORT.</dd> 
<dt><b> -t <i>&lt;seconds&gt;</i></b></dt> 
<dd>Abort work_queue_worker after this amount of idle time (default=900s).</dd> 
<dt><b> -d <i>&lt;subsystem&gt;</i></b></dt> 
<dd>Enable debugging on worker for this subsystem (try -d all to start).</dd> 
<dt><b> -w <i>&lt;size&gt;</i></b></dt> 
<dd>Set TCP window size</dd> 
<dt><b> -i <i>&lt;time&gt;</i></b></dt> 
<dd>Set initial value for backoff interval when worker fails to connect to a manager. (default=1s)</dd> 
<dt><b> -b <i>&lt;time&gt;</i></b></dt> 
<dd>Set maxmimum value for backoff interval when worker fails to connect to a manager. (default=60s)</dd> 
<dt><b> -z <i>&lt;size&gt;</i></b></dt> 
<dd>Set available disk space threshold (in MB). When exceeded worker will clean up and reconnect. (default=100MB)</dd> 
<dt><b> -A <i>&lt;arch&gt;</i></b></dt> 
<dd>Set architecture string for the worker to report to manager instead of the value in uname.</dd> 
<dt><b> -O <i>&lt;os&gt;</i></b></dt> 
<dd>Set operating system string for the worker to report to manager instead of the value in uname.</dd> 
<dt><b> -s <i>&lt;path&gt;</i></b></dt> 
<dd>Set the location for creating the working directory of the worker.</dd> 
<dt><b> -j <i>&lt;&gt;</i></b></dt> 
<dd>Use job array to submit workers.</dd> 
<dt><b> -p <i>&lt;parameters&gt;</i></b></dt> 
<dd>Torque qsub parameters.</dd> 
<dt><b> --scratch-dir=<i>&lt;path&gt;</i></b></dt> 
<dd>Set the scratch directory location created on the local machine. (default=${USER}-workers)</dd> 
<dt><b> -h</b></dt> 
<dd>Show help message.   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>Submit 10 worker instances to run on Torque and connect to a specific manager:</p>

<dl> 
 
<dd> <pre>torque_submit_workers manager.somewhere.edu 9123 10</pre> </dd>
</dl>
<p>Submit 10 work_queue_worker instances to run on Torque in auto mode with their preferred project name set to Project_A and abort timeout set to 3600 seconds:</p>

<dl> 
 
<dd> <pre>torque_submit_workers -a -t 3600 -M Project_A 10</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>
<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Work Queue User Manual</b></li> <li><b>work_queue_worker(1)</b> <b>work_queue_status(1)</b> <b>work_queue_factory(1)</b> <b>condor_submit_workers(1)</b> <b>uge_submit_workers(1)</b> <b>torque_submit_workers(1)</b>    </li>
</ul>
