---
title: "work_queue_status(1)"
name: "work_queue_status"
section: "1"
letter: "w"
url: "/docs/linux/man/1-work_queue_status/"
description: "work_queue_status – display status of currently running Work Queue applications."
---

<p><b>work_queue_status</b> - display status of currently running Work Queue applications.</p>
 <h2>SYNOPSIS</h2>
<pre><code>work_queue_status [options] [manager] [port]</code></pre><h2>DESCRIPTION</h2>
<p><b>work_queue_status</b> displays the status of currently running Work Queue applications. When run with no options, it queries the global catalog server to list the currently running Work Queue managers. When given an address and a port, it queries a manager directly to obtain more detailed information about tasks and workers.</p>

<ul> <li>Hostname and port number of the application.</li> <li>Number of waiting tasks.</li> <li>Number of completed tasks.</li> <li>Number of connected workers.</li> <li>Number of tasks currently being executed.</li> <li>Timestamp of when there was last communication with the application.   </li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b> --where=<i>&lt;expr&gt;</i></b></dt> 
<dd>Show only Work Queue managers matching this expression.</dd> 
<dt><b> -Q,--statistics</b></dt> 
<dd>Show summary information about queues. (default)</dd> 
<dt><b> -M,--project-name=<i>&lt;name&gt;</i></b></dt> 
<dd>Filter results of -Q for managers matching <i>&lt;name&gt;</i>.</dd> 
<dt><b> -W,--workers</b></dt> 
<dd>Show details of all workers connected to the manager.</dd> 
<dt><b> -T,--tasks</b></dt> 
<dd>Show details of all tasks in the queue.</dd> 
<dt><b> -A,--able-workers</b></dt> 
<dd>List categories of the given manager, size of largest task, and workers that can run it.</dd> 
<dt><b> -R,--resources</b></dt> 
<dd>Show available resources for each manager.</dd> 
<dt><b> --capacity</b></dt> 
<dd>Show resource capacities for each manager.</dd> 
<dt><b> -l,--verbose</b></dt> 
<dd>Long output.</dd> 
<dt><b> -C,--catalog=<i>&lt;catalog&gt;</i></b></dt> 
<dd>Set catalog server to <i>&lt;catalog&gt;</i>. Format: HOSTNAME:PORT</dd> 
<dt><b> -C,--catalog=<i>&lt;catalog&gt;</i></b></dt> 
<dd>Set catalog server to <i>&lt;catalog&gt;</i>. Format: HOSTNAME:PORT</dd> 
<dt><b> -d,--debug=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable debugging for the given subsystem. Try -d all as a start.</dd> 
<dt><b> -t,--timeout=<i>&lt;time&gt;</i></b></dt> 
<dd>RPC timeout (default=300s).</dd> 
<dt><b> -o,--debug-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Send debugging to this file. (can also be :stderr, or :stdout)</dd> 
<dt><b> -O,--debug-rotate-max=<i>&lt;bytes&gt;</i></b></dt> 
<dd>Rotate debug file once it reaches this size.</dd> 
<dt><b> -v,--version</b></dt> 
<dd>Show work_queue_status version.</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Show this help message.   </dd>
</dl> <h2>EXAMPLES</h2>
<p>Without arguments, work_queue_status shows a summary of all of the projects currently reporting to the default catalog server. Waiting, running, and complete columns refer to number of tasks:</p>

<dl> 
 
<dd> <pre>$ work_queue_status
PROJECT            HOST                   PORT WAITING RUNNING COMPLETE WORKERS
shrimp             cclws16.cse.nd.edu     9001     963      37        2      33
crustacea          terra.solar.edu        9000       0    2310    32084     700</pre> </dd>
</dl>
<p>With the -R option, a summary of the resources available to each manager is shown:</p>

<dl> 
 
<dd> <pre>$ work_queue_status -R
MANAGER                         CORES      MEMORY          DISK
shrimp                         228        279300          932512
crustacea                      4200       4136784         9049985</pre> </dd>
</dl>
<p>With the --capacity option, a summary of the resource capacities for each manager is shown:</p>

<dl> 
 
<dd> <pre>$ work_queue_status --capacity
MANAGER                         TASKS      CORES      MEMORY          DISK
refine                         ???        ???        ???             ???
shrimp                         99120      99120      781362960       1307691584
crustacea                      318911     318911     326564864       326564864</pre> </dd>
</dl>
<p>Use the -W option to list the workers connected to a particular manager. Completed and running columns refer to numbers of tasks:</p>

<dl> 
 
<dd> <pre>$ work_queue_status -W cclws16.cse.nd.edu 9001
HOST                     ADDRESS          COMPLETED RUNNING
mccourt02.helios.nd.edu  10.176.48.102:40         0 4
cse-ws-23.cse.nd.edu     129.74.155.120:5         0 0
mccourt50.helios.nd.edu  10.176.63.50:560         4 4
dirt02.cse.nd.edu        129.74.20.156:58         4 4
cclvm03.virtual.crc.nd.e 129.74.246.235:3         0 0</pre> </dd>
</dl>
<p>With the -T option, a list of all the tasks submitted to the queue is shown:</p>

<dl> 
 
<dd> <pre>$ work_queue_status -T cclws16.cse.nd.edu 9001
ID       STATE    PRIORITY HOST                     COMMAND
1000     WAITING         0 ???                      ./rmapper-cs -M fast -M 50bp 1
999      WAITING         0 ???                      ./rmapper-cs -M fast -M 50bp 1
21       running         0 cse-ws-35.cse.nd.edu     ./rmapper-cs -M fast -M 50bp 3
20       running         0 cse-ws-35.cse.nd.edu     ./rmapper-cs -M fast -M 50bp 2
19       running         0 cse-ws-35.cse.nd.edu     ./rmapper-cs -M fast -M 50bp 2
18       running         0 cse-ws-35.cse.nd.edu     ./rmapper-cs -M fast -M 50bp 2</pre> </dd>
</dl>

<p>The -A option shows a summary of the resources observed per task category.</p>

<dl> 
 
<dd> <pre>$ work_queue_status -A cclws16.cse.nd.edu 9001
CATEGORY        RUNNING    WAITING  FIT-WORKERS  MAX-CORES MAX-MEMORY   MAX-DISK
analysis            216        784           54          4      ~1011      ~3502
merge                20         92           30         ~1      ~4021      21318
default               1         25           54         &gt;1       ~503       &gt;243</pre> </dd>
</dl>
<p>With the -A option:</p>

<ul> <li>Running and waiting correspond to number of tasks in the category.</li> <li>Fit-workers shows the number of connected workers able to run the largest task in the category.</li> <li>max-cores, max-memory, and max-disk show the corresponding largest value in the category.  <p>The value may have the following prefixes:</p>  </li> <li>No prefix. The maximum value was manually specified.</li> <li>~ All the task have run with at most this quantity of resources.</li> <li>＞ There is at least one task that has used more than this quantity of resources, but the maximum remains unknown.   <p>Finally, the -l option shows statistics of the queue in a JSON object:</p>  </li>
</ul>
<dl> 
 
<dd> <pre>$ work_queue_status -l cclws16.cse.nd.edu 9001
{&quot;categories&quot;:[{&quot;max_disk&quot;:&quot;3500&quot;,&quot;max_memory&quot;:&quot;1024&quot;,&quot;max_cores&quot;:&quot;1&quot;,...</pre> </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Work Queue User Manual</b></li> <li><b>work_queue_worker(1)</b> <b>work_queue_status(1)</b> <b>work_queue_factory(1)</b> <b>condor_submit_workers(1)</b> <b>uge_submit_workers(1)</b> <b>torque_submit_workers(1)</b>    </li>
</ul>
