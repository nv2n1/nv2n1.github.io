---
title: "work_queue_factory(1)"
name: "work_queue_factory"
section: "1"
letter: "w"
url: "/docs/linux/man/1-work_queue_factory/"
description: "work_queue_factory – maintain a pool of Work Queue workers on a batch system."
---

<p><b>work_queue_factory</b> - maintain a pool of Work Queue workers on a batch system.</p>
 <h2>SYNOPSIS</h2>
<pre><code>work_queue_factory -M &lt;project-name&gt; -T &lt;batch-type&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>work_queue_factory</b> submits and maintains a number of <b>work_queue_worker(1)</b> processes on various batch systems, such as Condor and UGE. All the workers managed by a <b>work_queue_factory</b> process will be directed to work for a specific manager, or any set of managers matching a given project name. <b>work_queue_factory</b> will automatically determine the correct number of workers to have running, based on criteria set on the command line. The decision on how many workers to run is reconsidered once per minute.</p>
<p>By default, <b>work_queue_factory</b> will run as many workers as the indicated managers have tasks ready to run. If there are multiple managers, then enough workers will be started to satisfy their collective needs. For example, if there are two managers with the same project name, each with 10 tasks to run, then <b>work_queue_factory</b> will start a total of 20 workers.</p>
<p>If the number of needed workers increases, <b>work_queue_factory</b> will submit more workers to meet the desired need. However, it will not run more than a fixed maximum number of workers, given by the -W option.</p>
<p>If the need for workers drops, <b>work_queue_factory</b> does not remove them immediately, but waits to them to exit on their own. (This happens when the worker has been idle for a certain time.) A minimum number of workers will be maintained, given by the -w option.</p>
<p>If given the -c option, then <b>work_queue_factory</b> will consider the capacity reported by each manager. The capacity is the estimated number of workers that the manager thinks it can handle, based on the task execution and data transfer times currently observed at the manager. With the -c option on, <b>work_queue_factory</b> will consider the manager's capacity to be the maximum number of workers to run.</p>
<p>If <b>work_queue_factory</b> receives a terminating signal, it will attempt to remove all running workers before exiting.</p>
 <h2>OPTIONS</h2>
<p>General options:</p>

<dl> 
<dt><b> -T,--batch-type=<i>&lt;type&gt;</i></b></dt> 
<dd>Batch system type (required). One of: local, wq, vine, condor, uge, pbs, lsf, torque, moab, slurm, amazon, k8s, dryrun</dd> 
<dt><b> -C,--config-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Use configuration file <i>&lt;file&gt;</i>.</dd> 
<dt><b> -M,--manager-name=<i>&lt;project&gt;</i></b></dt> 
<dd>Project name of managers to server, can be regex</dd> 
<dt><b> -F,--foremen-name=<i>&lt;project&gt;</i></b></dt> 
<dd>Foremen to serve, can be a regular expression.</dd> 
<dt><b> --catalog=<i>&lt;host:port&gt;</i></b></dt> 
<dd>Catalog server to query for managers.</dd> 
<dt><b> -P,--password=<i>&lt;pwdfile&gt;</i></b></dt> 
<dd>Password file for workers to authenticate.</dd> 
<dt><b> -S,--scratch-dir=<i>&lt;dir&gt;</i></b></dt> 
<dd>Use this scratch dir for factory. Default is /tmp/wq-factory-$UID. Also configurable through environment variables <b>CCTOOLS_TEMP</b> or <b>TMPDIR</b></dd> 
<dt><b> --run-factory-as-manager</b></dt> 
<dd>Force factory to run itself as a manager.</dd> 
<dt><b> --parent-death</b></dt> 
<dd>Exit if parent process dies.</dd> 
<dt><b> -d,--debug=<i>&lt;subsystem&gt;</i></b></dt> 
<dd>Enable debugging for this subsystem.</dd> 
<dt><b> -o,--debug-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Send debugging to this file.</dd> 
<dt><b> -O,--debug-file-size=<i>&lt;mb&gt;</i></b></dt> 
<dd>Specify the size of the debug file.</dd> 
<dt><b> -v,--version</b></dt> 
<dd>Show the version string.</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Show this screen.  <p>Concurrent control options:</p>  </dd> 
<dt><b> -w,--min-workers=<i>&lt;n&gt;</i></b></dt> 
<dd>Minimum workers running (default=5).</dd> 
<dt><b> -W,--max-workers=<i>&lt;n&gt;</i></b></dt> 
<dd>Maximum workers running (default=100).</dd> 
<dt><b> --workers-per-cycle=<i>&lt;n&gt;</i></b></dt> 
<dd>Max number of new workers per 30s (default=5)</dd> 
<dt><b> -t,--timeout=<i>&lt;time&gt;</i></b></dt> 
<dd>Workers abort after idle time (default=300).</dd> 
<dt><b> --factory-timeout=<i>&lt;n&gt;</i></b></dt> 
<dd>Exit after no manager seen in <i>&lt;n&gt;</i> seconds.</dd> 
<dt><b> --tasks-per-worker=<i>&lt;n&gt;</i></b></dt> 
<dd>Average tasks per worker (default=one per core).</dd> 
<dt><b> -c,--capacity=<i>&lt;cap&gt;</i></b></dt> 
<dd>Use worker capacity reported by managers.  <p>Resource management options:</p> </dd> 
<dt><b> --cores=<i>&lt;n&gt;</i></b></dt> 
<dd> <p> <br/> Set the number of cores requested per worker.</p> </dd> 
<dt><b> --gpus=<i>&lt;n&gt;</i></b></dt> 
<dd> <p> <br/> Set the number of GPUs requested per worker.</p> </dd> 
<dt><b> --memory=<i>&lt;mb&gt;</i></b></dt> 
<dd> <p> <br/> Set the amount of memory (in MB) per worker.</p> </dd> 
<dt><b> --disk=<i>&lt;mb&gt;</i></b></dt> 
<dd> <p> <br/> Set the amount of disk (in MB) per worker.</p> </dd> 
<dt><b> --autosize</b></dt> 
<dd> <p> <br/> Autosize worker to slot (Condor, Mesos, K8S).</p>  <p>Worker environment options:</p> </dd> 
<dt><b> --env=<i>&lt;variable=value&gt;</i></b></dt> 
<dd> <p> <br/> Environment variable to add to worker.</p> </dd> 
<dt><b> -E,--extra-options=<i>&lt;options&gt;</i></b></dt> 
<dd> <p> <br/> Extra options to give to worker.</p> </dd> 
<dt><b> --worker-binary=<i>&lt;file&gt;</i></b></dt> 
<dd> <p> <br/> Alternate binary instead of work_queue_worker.</p> </dd> 
<dt><b> --wrapper=<i>&lt;cmd&gt;</i></b></dt> 
<dd> <p> <br/> Wrap factory with this command prefix.</p> </dd> 
<dt><b> --wrapper-input=<i>&lt;file&gt;</i></b></dt> 
<dd>Add this input file needed by the wrapper.</dd> 
<dt><b> --python-env=<i>&lt;file.tar.gz&gt;</i></b></dt> 
<dd>Run each worker inside this python environment.  <p>Options specific to batch systems:</p> </dd> 
<dt><b> -B,--batch-options=<i>&lt;options&gt;</i></b></dt> 
<dd>Generic batch system options.</dd> 
<dt><b> --amazon-config=<i>&lt;cfg&gt;</i></b></dt> 
<dd>Specify Amazon config file.</dd> 
<dt><b> --condor-requirements=<i>&lt;reqs&gt;</i></b></dt> 
<dd>Set requirements for the workers as Condor jobs.   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>Suppose you have a Work Queue manager with a project name of &quot;barney&quot;. To maintain workers for barney, do this:</p>

<dl> 
 
<dd> <pre>work_queue_factory -T condor -M barney</pre> </dd>
</dl>
<p>To maintain a maximum of 100 workers on an UGE batch system, do this:</p>

<dl> 
 
<dd> <pre>work_queue_factory -T uge -M barney -W 100</pre> </dd>
</dl>
<p>To start workers such that the workers exit after 5 minutes (300s) of idleness:</p>

<dl> 
 
<dd> <pre>work_queue_factory -T condor -M barney -t 300</pre> </dd>
</dl>
<p>If you want to start workers that match any project that begins with barney, use a regular expression:</p>

<dl> 
 
<dd> <pre>work_queue_factory -T condor -M &quot;barney.*&quot; -t 300</pre> </dd>
</dl>
<p>If running on condor, you may manually specify condor requirements:</p>

<dl> 
 
<dd> <pre>work_queue_factory -T condor -M barney --condor-requirements 'MachineGroup == &quot;disc&quot;' --condor-requirements 'has_matlab == true'</pre> </dd>
</dl>
<p>Repeated uses of condor-requirements are and-ed together. The previous example will produce a statement equivalent to:</p>
<p>requirements = ((MachineGroup == &quot;disc&quot;) &amp;&amp; (has_matlab == true))</p>
<p>Use the configuration file <b>my_conf</b>:</p>

<dl> 
 
<dd> <pre>work_queue_factory -Cmy_conf</pre> </dd>
</dl>
<p><b>my_conf</b> should be a proper JSON document, as:</p>
<dl> 
 
<dd> <pre>{
        &quot;manager-name&quot;: &quot;my_manager.*&quot;,
        &quot;max-workers&quot;: 100,
        &quot;min-workers&quot;: 0
}</pre> </dd>
</dl>
<p>Valid configuration fields are:</p>

<dl> 
 
<dd> <pre>manager-name
foremen-name
min-workers
max-workers
workers-per-cycle
task-per-worker
timeout
worker-extra-options
condor-requirements
cores
memory
disk</pre> </dd>
</dl> <h2>KNOWN BUGS</h2>
<p>The capacity measurement currently assumes single-core tasks running on single-core workers, and behaves unexpectedly with multi-core tasks or multi-core workers.</p>
 <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Work Queue User Manual</b></li> <li><b>work_queue_worker(1)</b> <b>work_queue_status(1)</b> <b>work_queue_factory(1)</b> <b>condor_submit_workers(1)</b> <b>uge_submit_workers(1)</b> <b>torque_submit_workers(1)</b>    </li>
</ul>
