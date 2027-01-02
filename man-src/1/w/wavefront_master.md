---
title: "wavefront_master(1)"
name: "wavefront_master"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wavefront_master/"
description: "wavefront_master – executes Wavefront workflow in parallel on distributed systems"
---

<p><b>wavefront_master</b> - executes Wavefront workflow in parallel on distributed systems</p>
 <h2>SYNOPSIS</h2>
<pre><code>wavefront [options] &lt;command&gt; &lt;xsize&gt; &lt;ysize&gt; &lt;inputdata&gt; &lt;outputdata&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>wavefront_master</b> computes a two dimensional recurrence relation. You provide a function F (<b></b><i>&lt;command&gt;</i><b></b><i>) that accepts the left (x), right</i> <i>(y), and diagonal (d) values and initial values (</i><b></b><i>&lt;inputdata&gt;</i><b></b><i>) for</i> <i>the edges of the matrix. The output matrix, whose size is determined by</i> <i></i><b></b><i>&lt;xsize&gt;</i><b></b><i> and </i><b></b><i>&lt;ysize&gt;</i><b></b><i>, will be stored in a file specified</i> <i>by </i><b></b><i>&lt;outputdata&gt;</i><b></b><i>.</i></p>
<p><b>wavefront_master</b> uses the Work Queue system to distribute tasks among processors. After starting <b>wavefront_master</b>, you must start a number of <b>work_queue_worker(1)</b> processes on remote machines. The workers will then connect back to the master process and begin executing tasks.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -h,--help</b></dt> 
<dd>Show this help screen</dd> 
<dt><b> -v,--version</b></dt> 
<dd>Show version string</dd> 
<dt><b> -d,--debug=<i>&lt;subsystem&gt;</i></b></dt> 
<dd>Enable debugging for this subsystem. (Try -d all to start.)</dd> 
<dt><b> -N,--project-name=<i>&lt;project&gt;</i></b></dt> 
<dd>Set the project name to <i>&lt;project&gt;</i></dd> 
<dt><b> -N,--project-name=<i>&lt;project&gt;</i></b></dt> 
<dd>Set the project name to <i>&lt;project&gt;</i></dd> 
<dt><b> -o,--debug-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Write debugging output to this file. By default, debugging is sent to stderr (&quot;:stderr&quot;). You may specify logs to be sent to stdout (&quot;:stdout&quot;) instead.</dd> 
<dt><b> -p,--port=<i>&lt;port&gt;</i></b></dt> 
<dd>Port number for queue master to listen on.</dd> 
<dt><b> -P,--priority=<i>&lt;num&gt;</i></b></dt> 
<dd>Priority. Higher the value, higher the priority.</dd> 
<dt><b> -Z,--port-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Select port at random and write it to this file. (default is disabled)</dd> 
<dt><b> --work-queue-preferred-connection=<i>&lt;connection&gt;</i></b></dt> 
<dd>Indicate preferred connection. Chose one of by_ip or by_hostname. (default is by_ip)   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>Suppose you have a program named function that you want to use in the Wavefont workflow computation. The program function, when invoked as function a b c, should do some computations on files a, b and c and produce some output on the standard output.</p>
<p>Before running <b>wavefront_master</b>, you need to create a file, say input.data, that lists initial values of the matrix (values on the left and bottom edges), one per line:</p>

<dl> 
 
<dd> <pre> 0	0	value.0.0
 0	1	value.0.1
 ...
 0	n	value.0.n
 1	0	value.1.0
 2	0	value.2.0
 ...
 n	0	value.n.0</pre> </dd>
</dl>
<p>To run a Wavefront workflow sequentially, start a single <b>work_queue_worker(1)</b> process in the background. Then, invoke <b>wavefront_master</b>. The following example computes a 10 by 10 Wavefront matrix:</p>

<dl> 
 
<dd> <pre> % work_queue_worker localhost 9123 &amp;
 % wavefront_master function 10 10 input.data output.data</pre> </dd>
</dl>
<p>The framework will carry out the computations in the order of dependencies, and print the results one by one (note that the first two columns are X and Y indices in the resulting matrix) in the specified output file. Below is an example of what the output file - output.data would look like:</p>

<dl> 
 
<dd> <pre> 1	1	value.1.1
 1	2	value.1.2
 1	3	value.1.3
 ...</pre> </dd>
</dl>
<p>To speed up the process, run more <b>work_queue_worker(1)</b> processes on other machines, or use <b>condor_submit_workers(1)</b> or <b>uge_submit_workers(1)</b> to start hundreds of workers in your local batch system.</p>
<p>The following is an example of adding more workers to execute a Wavefront workflow. Suppose your <b>wavefront_master</b> is running on a machine named barney.nd.edu. If you have access to login to other machines, you could simply start worker processes on each one, like this:</p>

<dl> 
 
<dd> <pre> % work_queue_worker barney.nd.edu 9123</pre> </dd>
</dl>
<p>If you have access to a batch system like Condor, you can submit multiple workers at once:</p>

<dl> 
 
<dd> <pre> % condor_submit_workers barney.nd.edu 9123 10
 Submitting job(s)..........
 Logging submit event(s)..........
 10 job(s) submitted to cluster 298.</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li>The Cooperative Computing Tools (<b>&quot;http://ccl.cse.nd.edu/software/manuals&quot;</b>)</li> <li>Wavefront User Manual (<b>&quot;http://ccl.cse.nd.edu/software/manuals/wavefront.html&quot;</b>)</li> <li>Work Queue User Manual (<b>&quot;http://ccl.cse.nd.edu/software/manuals/workqueue.html&quot;</b>)</li> <li><b>work_queue_worker(1)</b></li> <li><b>condor_submit_workers(1)</b></li> <li><b>uge_submit_workers(1)</b>    </li>
</ul>
