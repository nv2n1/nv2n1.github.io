---
title: "nq(1)"
name: "nq"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nq/"
description: "nq – job queue utility"
---

<p><code>nq</code> – job queue utility</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>nq</code></td> <td>[<code>-c</code>] [<code>-q</code>] <var>command line ...</var></td> </tr>
</table><table> <tr> <td><code>nq</code></td> <td><code>-t</code> <var>job id ...</var></td> </tr>
</table><table> <tr> <td><code>nq</code></td> <td><code>-w</code> <var>job id ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>nq</code> utility provides a very lightweight queuing system without requiring setup, maintenance, supervision or any long-running processes.</p>
<p>Job order is enforced by a timestamp <code>nq</code> gets immediately when started. Synchronization happens on file-system level. Timer resolution is milliseconds. No sub-second file system time stamps are required. Polling is not used. Exclusive execution is maintained strictly.</p>
<p>You enqueue(!) new jobs into the queue by running</p>

<p><code>nq <var>command line ...</var></code></p>
<p>The job id (a file name relative to <code>NQDIR</code>, which defaults to the current directory) is output (unless suppressed using <code>-q</code>) and <code>nq</code> detaches from the terminal immediately, running the job in the background. Standard output and standard error are redirected into the job id file. nqtail(1) can be used to conveniently watch the log files.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-c</code></dt> 
<dd>Clean up job id file when process exited with status 0.</dd> 
<dt><code>-q</code></dt> 
<dd>Suppress output of the job id after spawning new job.</dd> 
<dt><code>-t</code></dt> 
<dd>Enter <i>test mode</i>: exit with status 0 when <i>all</i> of the listed job ids are already done, else with status 1.</dd> 
<dt><code>-w</code></dt> 
<dd>Enter <i>waiting mode</i>: wait in the foreground until <i>all</i> listed job ids are done.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>NQDIR</code></dt> 
<dd>Directory where lock files/job output resides. Each <code>NQDIR</code> can be considered a separate queue. The current working directory is used when <code>NQDIR</code> is unset. <code>NQDIR</code> is created if needed.</dd> 
<dt><code>NQDONEDIR</code></dt> 
<dd>When set, specifies a directory (must be on the same file system as <code>NQDIR</code>) where lock files/job output is moved to after successful execution of the job. <p>Ignored when <code>-c</code> is used.</p> </dd> 
<dt><code>NQFAILDIR</code></dt> 
<dd>When set, specifies a directory (must be on the same file system as <code>NQDIR</code>) where lock files/job output is moved to after unsuccessful execution of the job.</dd> 
<dt><code>NQJOBID</code></dt> 
<dd>The job id of the currently running job, exposed to the job itself.</dd>
</dl> <h2>FILES</h2>
<p><code>nq</code> expects to control all files in <code>NQDIR</code> (respectively .) which start with “<code>,</code>” or “<code>.,</code>”. These files are created according to the following scheme:</p>

<p><code>,hexadecimal-time-stamp.pid</code></p> <h2>EXIT STATUS</h2>
<p>The <code>nq</code> utility exits 0 on success, and &gt;0 if an error occurs; unless <i>test mode</i> is used, in which case exit status 1 means there is a job running.</p>
<p>On fatal errors, exit codes 111 and 222 are used.</p> <h2>EXAMPLES</h2>
<p>Build <a href="/docs/linux/man/1-make/">make</a>(1) targets <code>clean</code>, <code>depends</code>, <code>all</code>, without occupying the terminal:</p> <pre>% nq make clean
% nq make depends
% nq make all
% nqtail
... look at output, can interrupt with C-c any time
without stopping the build ...</pre> <p>Simple download queue, accessible from multiple terminals:</p> <pre>% alias qget='NQDIR=/tmp/downloads nq wget'
% alias qwait='NQDIR=/tmp/downloads nqtail -q'
window1% qget http://mymirror/big1.iso
window2% qget http://mymirror/big2.iso
window3% qget http://mymirror/big3.iso
% qwait
... wait for all downloads to finish ...</pre> <p>As <a href="/docs/linux/man/1-nohup/">nohup</a>(1) replacement (The benchmark will run in background, every run gets a different output file, and the command line you ran is logged too.):</p> <pre>% ssh remote
remote% nq ./run-benchmark
,14f6f3034f8.17035
remote% ^D
% ssh remote
remote% nqtail
... see output, nqtail exits when job finished ...</pre> <h2>TRICKS</h2>
<p>The &quot;file extension&quot; of the log file is actually the PID of the job. <code>nq</code> runs all jobs in a separate process group, so you can kill an entire job process tree at once using <a href="/docs/linux/man/1-kill/">kill</a>(1) with a negative PID. Before the job is started, it is the PID of <code>nq</code>, so you can cancel a queued job by killing it as well.</p>
<p>Thanks to the initial <code>exec</code> line in the log files, you can resubmit a job by executing it as a shell command file, i.e. running</p>

<p><code>sh <i>job id</i></code></p>
<p>Creating <code>nq</code> wrappers setting <code>NQDIR</code> to provide different queues for different purposes is encouraged.</p> <h2>INTERNALS</h2>
<p>Enforcing job order works like this:</p>
<ul> <li>every job has an output file locked using <a href="/docs/linux/man/2-flock/">flock</a>(2) and named according to FILES.</li> <li>every job starts only after all earlier flocked files are unlocked.</li> <li>the lock is released by the kernel after the job terminates.</li>
</ul> <h2>ASSUMPTIONS</h2>
<p><code>nq</code> will only work correctly when:</p>
<ul> <li><code>NQDIR</code> (respectively .) is writable.</li> <li><a href="/docs/linux/man/2-flock/">flock</a>(2) works correctly in <code>NQDIR</code> (respectively .).</li> <li><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a>(2) behaves monotonic (using <code>CLOCK_MONOTONIC</code> would create confusing file names after reboot).</li> <li>No other programs put files matching <code>,*</code> into <code>NQDIR</code> (respectively .).</li>
</ul> <h2>SEE ALSO</h2>
<p>nqtail(1), nqterm(1).</p>
<p>Alternatives to the <code>nq</code> system include <a href="/docs/linux/man/1-batch/">batch</a>(1), <a href="/docs/linux/man/1-qsub/">qsub</a>(1), schedule(1), srun(1), and <a href="/docs/linux/man/1-ts/">ts</a>(1).</p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>CAVEATS</h2>
<p>All reliable queue status information is in main memory only, which makes restarting a job queue after a reboot difficult.</p> <h2>LICENSE</h2>
<p><code>nq</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
