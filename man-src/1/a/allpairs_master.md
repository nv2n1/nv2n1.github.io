---
title: "allpairs_master(1)"
name: "allpairs_master"
section: "1"
letter: "a"
url: "/docs/linux/man/1-allpairs_master/"
description: "allpairs_master – executes All-Pairs workflow in parallel on distributed systems"
---

<p><b>allpairs_master</b> - executes All-Pairs workflow in parallel on distributed systems</p>
 <h2>SYNOPSIS</h2>
<pre><code>allparis_master [options] &lt;set A&gt; &lt;set B&gt; &lt;compare function&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>allpairs_master</b> computes the Cartesian product of two sets (<b></b><i>&lt;set A&gt;</i><b></b><i> and </i><b></b><i>&lt;set B&gt;</i><b></b><i>), generating a matrix where each cell</i> <i>M[i,j] contains the output of the function F (</i><b></b><i>&lt;compare function&gt;</i><b></b><i>) on</i> <i>objects A[i] (an item in </i><b></b><i>&lt;set A&gt;</i><b></b><i>) and B[j] (an item in</i> <i></i><b></b><i>&lt;set B&gt;</i><b></b><i>). The resulting matrix is displayed on the standard output,</i> <i>one comparison result per line along with the associated X and Y indices.</i></p>
<p><b>allpairs_master</b> uses the Work Queue system to distribute tasks among processors. Each processor utilizes the <b>allpairs_multicore(1)</b> program to execute the tasks in parallel if multiple cores are present. After starting <b>allpairs_master</b>, you must start a number of <b>work_queue_worker(1)</b> processes on remote machines. The workers will then connect back to the master process and begin executing tasks.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -p,--port=<i>&lt;port&gt;</i></b></dt> 
<dd>The port that the master will be listening on.</dd> 
<dt><b> -e,--extra-args=<i>&lt;args&gt;</i></b></dt> 
<dd>Extra arguments to pass to the comparison function.</dd> 
<dt><b> -f,--input-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Extra input file needed by the comparison function. (may be given multiple times)</dd> 
<dt><b> -o,--debug-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Write debugging output to this file. By default, debugging is sent to stderr (&quot;:stderr&quot;). You may specify logs to be sent to stdout (&quot;:stdout&quot;) instead.</dd> 
<dt><b> -O,----output-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Write task output to this file (default to standard output)</dd> 
<dt><b> -t,--estimated-time=<i>&lt;seconds&gt;</i></b></dt> 
<dd>Estimated time to run one comparison. (default chosen at runtime)</dd> 
<dt><b> -x,--width=<i>&lt;item&gt;</i></b></dt> 
<dd>Width of one work unit, in items to compare. (default chosen at runtime)</dd> 
<dt><b> -y,--height=<i>&lt;items&gt;</i></b></dt> 
<dd>Height of one work unit, in items to compare. (default chosen at runtime)</dd> 
<dt><b> -N,--project-name=<i>&lt;project&gt;</i></b></dt> 
<dd>Report the master information to a catalog server with the project name - <i>&lt;project&gt;</i></dd> 
<dt><b> -P,--priority=<i>&lt;integer&gt;</i></b></dt> 
<dd>Priority. Higher the value, higher the priority.</dd> 
<dt><b> -d,--debug=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable debugging for this subsystem. (Try -d all to start.)</dd> 
<dt><b> -v,--version</b></dt> 
<dd>Show program version.</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Display this message.</dd> 
<dt><b> -Z,--port-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Select port at random and write it to this file. (default is disabled)</dd> 
<dt><b> --work-queue-preferred-connection=<i>&lt;connection&gt;</i></b></dt> 
<dd>Indicate preferred connection. Chose one of by_ip or by_hostname. (default is by_ip)   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>Let's suppose you have a whole lot of files that you want to compare all to each other, named a, b, c, and so on. Suppose that you also have a program named <b>compareit</b> that when invoked as compareit a b will compare files a and b and produce some output summarizing the difference between the two, like this:</p>

<dl> 
 
<dd> <pre> a b are 45 percent similar</pre> </dd>
</dl>
<p>To use the allpairs framework, create a file called set.list that lists each of your files, one per line:</p>

<dl> 
 
<dd> <pre> a
 b
 c
 ...</pre> </dd>
</dl>
<p>Because <b>allpairs_master</b> utilizes <b>allpairs_multicore(1)</b>, so please make sure <b>allpairs_multicore(1)</b> is in your PATH before you proceed.To run a All-Pairs workflow sequentially, start a single <b>work_queue_worker(1)</b> process in the background. Then, invoke <b>allpairs_master</b>.</p>

<dl> 
 
<dd> <pre> % work_queue_worker localhost 9123 &amp;
 % allpairs_master set.list set.list compareit</pre> </dd>
</dl>
<p>The framework will carry out all possible comparisons of the objects, and print the results one by one (note that the first two columns are X and Y indices in the resulting matrix):</p>

<dl> 
 
<dd> <pre> 1	1	a a are 100 percent similar
 1	2	a b are 45 percent similar
 1	3	a c are 37 percent similar
 ...</pre> </dd>
</dl>
<p>To speed up the process, run more <b>work_queue_worker(1)</b> processes on other machines, or use <b>condor_submit_workers(1)</b> or <b>uge_submit_workers(1)</b> to start hundreds of workers in your local batch system.</p>
<p>The following is an example of adding more workers to execute a All-Pairs workflow. Suppose your <b>allpairs_master</b> is running on a machine named barney.nd.edu. If you have access to login to other machines, you could simply start worker processes on each one, like this:</p>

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

<ul> <li>The Cooperative Computing Tools (<b>&quot;http://ccl.cse.nd.edu/software/manuals&quot;</b>)</li> <li>All-Pairs User Manual (<b>&quot;http://ccl.cse.nd.edu/software/manuals/allpairs.html&quot;</b>)</li> <li>Work Queue User Manual (<b>&quot;http://ccl.cse.nd.edu/software/manuals/workqueue.html&quot;</b>)</li> <li><b>work_queue_worker(1)</b></li> <li><b>condor_submit_workers(1)</b></li> <li><b>uge_submit_workers(1)</b></li> <li><b>allpairs_multicore(1)</b>    </li>
</ul>
