---
title: "vine_submit_workers(1)"
name: "vine_submit_workers"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vine_submit_workers/"
description: "vine_submit_workers – submit vine_worker to the Condor, Slurm, or UGE batch systems."
---

<p><b>vine_submit_workers</b> - submit vine_worker to the Condor, Slurm, or UGE batch systems.</p>
 <h2>SYNOPSIS</h2>
<p>vine_submit_workers [batch options] [worker options] [batch specific options] &lt;servername&gt; &lt;port&gt; &lt;num-workers&gt;</p><p>or</p><p>vine_submit_workers [batch options] [worker options] --manager-name &lt;name&gt; [batch specific options] &lt;num-workers&gt;</p><h2>DESCRIPTION</h2>
<p>vine_submit_workers schedules the execution of <b>vine_worker(1)</b> on Condor, Slurm, or UGE through their respective job submission interfaces. The number of <b>vine_worker</b> scheduled and run is given by the <b>num-workers</b> argument.</p>
<p>The <b>servername</b> and <b>port</b> arguments specify the hostname and port number of the manager for the vine_worker to connect. Alternatively, this information can be obtained from the catalog server by specifying the name of the TaskVine manager using the --manager-name parameter.</p>
 <h2>BATCH OPTIONS</h2>
<dl> 
<dt><b> -T,--batch-type=<i>&lt;batch&gt;</i></b></dt> 
<dd>Name of the batch system to submit workers. Out of (condor, slurm, uge).   </dd>
</dl> <h2>WORKER OPTIONS</h2>
<dl> 
<dt><b> -M,--manager-name=<i>&lt;name&gt;</i></b></dt> 
<dd>Name of the preferred manager for worker.</dd> 
<dt><b> -N,--name=<i>&lt;name&gt;</i></b></dt> 
<dd>Same as -M (backwards compatibility).</dd> 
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
<dt><b> -P,--password=<i>&lt;pwfile&gt;</i></b></dt> 
<dd>Password file to authenticate workers to manager.</dd> 
<dt><b> -ssl,--=<i>&lt;&gt;</i></b></dt> 
<dd>Use ssl to communicate with manager.</dd> 
<dt><b> --cores=<i>&lt;cores&gt;</i></b></dt> 
<dd>Set the number of cores each worker should use (0=auto). (default=1)</dd> 
<dt><b> --memory=<i>&lt;size&gt;</i></b></dt> 
<dd>Manually set the amonut of memory (in MB) reported by this worker.</dd> 
<dt><b> --disk=<i>&lt;size&gt;</i></b></dt> 
<dd>Manually set the amount of disk (in MB) reported by this worker.</dd> 
<dt><b> --scratch-dir=<i>&lt;path&gt;</i></b></dt> 
<dd>Set the scratch directory location created on the local machine. (default=/tmp/${USER}-workers)</dd> 
<dt><b> -E,--worker-options=<i>&lt;str&gt;</i></b></dt> 
<dd>Extra options passed to vine_worker</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Show help message.   </dd>
</dl>  <h2>CONDOR</h2>
<dl> 
<dt><b> -r,--requirements=<i>&lt;reqs&gt;</i></b></dt> 
<dd>Condor requirements expression.</dd> 
<dt><b> --class-ad=<i>&lt;ad&gt;</i></b></dt> 
<dd>Extra condor class ad. May be specified multiple times.</dd> 
<dt><b> --autosize</b></dt> 
<dd>Condor will automatically size the worker to the slot.</dd> 
<dt><b> --docker-universe=<i>&lt;image&gt;</i></b></dt> 
<dd>Run worker inside <i>&lt;image&gt;</i> using condor's docker universe  </dd>
</dl> <h2>SLURM</h2>
<dl> 
<dt><b> -j,--=<i>&lt;&gt;</i></b></dt> 
<dd>Use job array to submit workers.</dd> 
<dt><b> -p,--parameters=<i>&lt;&gt;</i></b></dt> 
<dd>SLURM sbatch parameters.  </dd>
</dl> <h2>UGE</h2>
<dl> 
<dt><b> -j,--=<i>&lt;&gt;</i></b></dt> 
<dd>Use job array to submit workers.</dd> 
<dt><b> -p,--parameters=<i>&lt;&gt;</i></b></dt> 
<dd>UGE qsub parameters.   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>Submit 10 worker instances to run on Condor and connect to a specific manager:</p>

<dl> 
 
<dd> <pre>vine_submit_workers -T condor manager.somewhere.edu 9123 10</pre> </dd>
</dl>
<p>Submit 10 vine_worker instances to run on Condor in auto mode with their preferred project name set to Project_A and abort timeout set to 3600 seconds:</p>

<dl> 
 
<dd> <pre>vine_submit_workers -T condor -a -t 3600 -M Project_A 10</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>
<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>TaskVine User Manual</b></li> <li><b>vine_worker(1)</b> <b>vine_status(1)</b> <b>vine_factory(1)</b> <b>vine_graph_log(1)</b>    </li>
</ul>
