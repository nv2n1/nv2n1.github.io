---
title: "condor_submit_workers(1)"
name: "condor_submit_workers"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_submit_workers/"
description: "condor_submit_workers – submit work_queue_worker to the Condor grid."
---

<p><b>condor_submit_workers</b> - submit work_queue_worker to the Condor grid.</p>
 <h2>SYNOPSIS</h2>
<p>condor_submit_workers [options] &lt;servername&gt; &lt;port&gt; &lt;num-workers&gt;</p><p>or</p><p>condor_submit_workers [options] --manager-name &lt;name&gt; &lt;num-workers&gt;</p><h2>DESCRIPTION</h2>
<p>condor_submit_workers schedules the execution of <b>work_queue_worker(1)</b> on a grid managed by Condor through its job submission interface, condor_submit. The number of <b>work_queue_worker</b> scheduled and run is given by the <b>num-workers</b> argument.</p>
<p>The <b>servername</b> and <b>port</b> arguments specify the hostname and port number of the manager for the work_queue_worker to connect. Alternatively, this information can be obtained from the catalog server by specifying the name of the work queue using the --manager-name parameter.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -M,--manager-name=<i>&lt;name&gt;</i></b></dt> 
<dd>Name of the preferred manager for worker.</dd> 
<dt><b> -C,--catalog=<i>&lt;catalog&gt;</i></b></dt> 
<dd>Set catalog server to <i>&lt;catalog&gt;</i>. <i>&lt;catalog&gt;</i> format: HOSTNAME:PORT.</dd> 
<dt><b> -C,--catalog=<i>&lt;catalog&gt;</i></b></dt> 
<dd>Set catalog server to <i>&lt;catalog&gt;</i>. <i>&lt;catalog&gt;</i> format: HOSTNAME:PORT.</dd> 
<dt><b> -t,--timeout=<i>&lt;time&gt;</i></b></dt> 
<dd>Abort after this amount of idle time (default=900s).</dd> 
<dt><b> -d,--debug=<i>&lt;subsystem&gt;</i></b></dt> 
<dd>Enable debugging on worker for this subsystem (try -d all to start).</dd> 
<dt><b> -w,--tcp-window-size=<i>&lt;size&gt;</i></b></dt> 
<dd>Set TCP window size</dd> 
<dt><b> -i,--min-backoff=<i>&lt;time&gt;</i></b></dt> 
<dd>Set initial value for backoff interval when worker fails to connect to a manager. (default=1s)</dd> 
<dt><b> -b,--max-backoff=<i>&lt;time&gt;</i></b></dt> 
<dd>Set maxmimum value for backoff interval when worker fails to connect to a manager. (default=60s)</dd> 
<dt><b> -z,--disk-threshold=<i>&lt;size&gt;</i></b></dt> 
<dd>Set available disk space threshold (in MB). When exceeded worker will clean up and reconnect. (default=100MB)</dd> 
<dt><b> -A,--arch=<i>&lt;arch&gt;</i></b></dt> 
<dd>Set architecture string for the worker to report to manager instead of the value in uname.</dd> 
<dt><b> -O,--os=<i>&lt;os&gt;</i></b></dt> 
<dd>Set operating system string for the worker to report to manager instead of the value in uname.</dd> 
<dt><b> -s,--workdir=<i>&lt;path&gt;</i></b></dt> 
<dd>Set the location for creating the working directory of the worker.</dd> 
<dt><b> -P,--password=<i>&lt;file&gt;</i></b></dt> 
<dd>Password file to authenticate workers to manager.</dd> 
<dt><b> -E,--worker-options=<i>&lt;str&gt;</i></b></dt> 
<dd>Extra options passed to work_queue_worker  </dd> 
<dt><b> --cores=<i>&lt;cores&gt;</i></b></dt> 
<dd>Set the number of cores each worker should use (0=auto). (default=1)</dd> 
<dt><b> --memory=<i>&lt;size&gt;</i></b></dt> 
<dd>Manually set the amonut of memory (in MB) reported by this worker.</dd> 
<dt><b> --disk=<i>&lt;size&gt;</i></b></dt> 
<dd>Manually set the amount of disk (in MB) reported by this worker.</dd> 
<dt><b> --scratch-dir=<i>&lt;path&gt;</i></b></dt> 
<dd>Set the scratch directory location created on the local machine. (default=/tmp/${USER}-workers)</dd> 
<dt><b> -r,--requirements=<i>&lt;reqs&gt;</i></b></dt> 
<dd>Condor requirements expression.</dd> 
<dt><b> --class-ad=<i>&lt;ad&gt;</i></b></dt> 
<dd>Extra condor class ad. May be specified multiple times.</dd> 
<dt><b> --autosize</b></dt> 
<dd>Condor will automatically size the worker to the slot.</dd> 
<dt><b> --docker-universe=<i>&lt;image&gt;</i></b></dt> 
<dd>Run worker inside <i>&lt;image&gt;</i> using condor's docker universe</dd> 
<dt><b> --docker-universe=<i>&lt;image&gt;</i></b></dt> 
<dd>Run worker inside <i>&lt;image&gt;</i> using condor's docker universe  </dd> 
<dt><b> -h,--help</b></dt> 
<dd>Show help message.     </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>Submit 10 worker instances to run on Condor and connect to a specific manager:</p>

<dl> 
 
<dd> <pre>condor_submit_workers manager.somewhere.edu 9123 10</pre> </dd>
</dl>
<p>Submit 10 work_queue_worker instances to run on Condor in auto mode with their preferred project name set to Project_A and abort timeout set to 3600 seconds:</p>

<dl> 
 
<dd> <pre>condor_submit_workers -a -t 3600 -M Project_A 10</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>
<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Work Queue User Manual</b></li> <li><b>work_queue_worker(1)</b> <b>work_queue_status(1)</b> <b>work_queue_factory(1)</b> <b>condor_submit_workers(1)</b> <b>uge_submit_workers(1)</b> <b>torque_submit_workers(1)</b>    </li>
</ul>
