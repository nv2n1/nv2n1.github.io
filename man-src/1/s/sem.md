---
title: "sem(1)"
name: "sem"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sem/"
description: "sem – semaphore for executing shell command lines in parallel"
---

<p>sem – semaphore for executing shell command lines in parallel</p> <h2>SYNOPSIS</h2>
<pre><code>sem [--fg] [--id &lt;id&gt;] [--semaphoretimeout &lt;secs&gt;] [-j &lt;num&gt;] [--wait] command</code></pre><h2>DESCRIPTION</h2>
<p>GNU <b>sem</b> is an alias for GNU <b>parallel --semaphore</b>.</p>
<p>GNU <b>sem</b> acts as a counting semaphore. When GNU <b>sem</b> is called with command it starts the command in the background. When <i>num</i> number of commands are running in the background, GNU <b>sem</b> waits for one of these to complete before starting the command.</p>
<p>GNU <b>sem</b> does not read any arguments to build the command (no -a, :::, and ::::). It simply waits for a semaphore to become available and then runs the command given.</p>
<p>Before looking at the options you may want to check out the examples after the list of options. That will give you an idea of what GNU <b>sem</b> is capable of.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>command</i></dt> 
<dd>Command to execute. The command may be followed by arguments for the command.</dd> 
<dt><b>--bg</b></dt> 
<dd>Run command in background thus GNU <b>sem</b> will not wait for completion of the command before exiting. This is the default. <p>In toilet analogy: GNU <b>sem</b> waits for a toilet to be available, gives the toilet to a person, and exits immediately.</p> <p>See also: <b>--fg</b></p> </dd> 
<dt><b>--jobs</b> <i>N</i></dt> 
 
<dt><b>-j</b> <i>N</i></dt> 
 
<dt><b>--max-procs</b> <i>N</i></dt> 
 
<dt><b>-P</b> <i>N</i></dt> 
<dd>Run up to N commands in parallel. Default is 1 thus acting like a mutex. <p>In toilet analogy: <b>-j</b> is the number of toilets.</p> </dd> 
<dt><b>--jobs</b> <i>+N</i></dt> 
 
<dt><b>-j</b> <i>+N</i></dt> 
 
<dt><b>--max-procs</b> <i>+N</i></dt> 
 
<dt><b>-P</b> <i>+N</i></dt> 
<dd>Add N to the number of CPU cores. Run up to this many jobs in parallel. For compute intensive jobs <b>-j</b> +0 is useful as it will run number-of-cpu-cores jobs simultaneously.</dd> 
<dt><b>--jobs</b> <i>-N</i></dt> 
 
<dt><b>-j</b> <i>-N</i></dt> 
 
<dt><b>--max-procs</b> <i>-N</i></dt> 
 
<dt><b>-P</b> <i>-N</i></dt> 
<dd>Subtract N from the number of CPU cores. Run up to this many jobs in parallel. If the evaluated number is less than 1 then 1 will be used. See also <b>--use-cpus-instead-of-cores</b>.</dd> 
<dt><b>--jobs</b> <i>N</i>%</dt> 
 
<dt><b>-j</b> <i>N</i>%</dt> 
 
<dt><b>--max-procs</b> <i>N</i>%</dt> 
 
<dt><b>-P</b> <i>N</i>%</dt> 
<dd>Multiply N% with the number of CPU cores. Run up to this many jobs in parallel. If the evaluated number is less than 1 then 1 will be used. See also <b>--use-cpus-instead-of-cores</b>.</dd> 
<dt><b>--jobs</b> <i>procfile</i></dt> 
 
<dt><b>-j</b> <i>procfile</i></dt> 
 
<dt><b>--max-procs</b> <i>procfile</i></dt> 
 
<dt><b>-P</b> <i>procfile</i></dt> 
<dd>Read parameter from file. Use the content of <i>procfile</i> as parameter for <i>-j</i>. E.g. <i>procfile</i> could contain the string 100% or +2 or 10.</dd> 
<dt><b>--pipe</b></dt> 
<dd>Pass stdin (standard input) to <i>command</i>. <p>If <i>command</i> read from stdin (standard input), use <b>--pipe</b>.</p> </dd> 
<dt><b>--semaphorename</b> <i>name</i></dt> 
 
<dt><b>--id</b> <i>name</i></dt> 
<dd>Use <b>name</b> as the name of the semaphore. Default is the name of the controlling tty (output from <b>tty</b>). <p>The default normally works as expected when used interactively, but when used in a script <i>name</i> should be set. <i>$$</i> or <i>my_task_name</i> are often a good value.</p> <p>The semaphore is stored in ~/.parallel/semaphores/</p> <p>In toilet analogy the name corresponds to different types of toilets: e.g. male, female, customer, staff.</p> </dd> 
<dt><b>--fg</b></dt> 
<dd>Do not put command in background. <p>In toilet analogy: GNU <b>sem</b> waits for a toilet to be available, takes a person to the toilet, waits for the person to finish, and exits.</p> </dd> 
<dt><b>--semaphoretimeout</b> <i>secs</i></dt> 
 
<dt><b>--st</b> <i>secs</i></dt> 
<dd>If <i>secs</i> &gt; 0: If the semaphore is not released within <i>secs</i> seconds, take it anyway. <p>If <i>secs</i> &lt; 0: If the semaphore is not released within <i>secs</i> seconds, exit.</p> <p>In toilet analogy: <i>secs</i> &gt; 0: If no toilet becomes available within <i>secs</i> seconds, pee on the floor. <i>secs</i> &lt; 0: If no toilet becomes available within <i>secs</i> seconds, exit without doing anything.</p> </dd> 
<dt><b>--wait</b></dt> 
<dd>Wait for all commands to complete. <p>In toilet analogy: Wait until all toilets are empty, then exit.</p> </dd>
</dl> <h2>UNDERSTANDING A SEMAPHORE</h2>
<p>Try the following example:</p>

<pre>  sem -j 2 'sleep 1;echo 1 finished';   echo sem 1 exited
  sem -j 2 'sleep 2;echo 2 finished';   echo sem 2 exited
  sem -j 2 'sleep 3;echo 3 finished';   echo sem 3 exited
  sem -j 2 'sleep 4;echo 4 finished';   echo sem 4 exited
  sem --wait; echo sem --wait done
</pre>
<p>In toilet analogy this uses 2 toilets (<b>-j 2</b>). GNU <b>sem</b> takes '1' to a toilet, and exits immediately. While '1' is sleeping, another GNU <b>sem</b> takes '2' to a toilet, and exits immediately.</p>
<p>While '1' and '2' are sleeping, another GNU <b>sem</b> waits for a free toilet. When '1' finishes, a toilet becomes available, and this GNU <b>sem</b> stops waiting, and takes '3' to a toilet, and exits immediately.</p>
<p>While '2' and '3' are sleeping, another GNU <b>sem</b> waits for a free toilet. When '2' finishes, a toilet becomes available, and this GNU <b>sem</b> stops waiting, and takes '4' to a toilet, and exits immediately.</p>
<p>Finally another GNU <b>sem</b> waits for all toilets to become free.</p> <h2>EXAMPLE: Gzipping *.log</h2>
<p>Run one gzip process per CPU core. Block until a CPU core becomes available.</p>

<pre>  for i in *.log ; do
    echo $i
    sem -j+0 gzip $i &quot;;&quot; echo done
  done
  sem --wait
</pre> <h2>EXAMPLE: Protecting pod2html from itself</h2>
<p>pod2html creates two files: pod2htmd.tmp and pod2htmi.tmp which it does not clean up. It uses these two files for a short time. But if you run multiple pod2html in parallel (e.g. in a Makefile with make -j) there is a risk that two different instances of pod2html will write to the files at the same time:</p>

<pre>  # This may fail due to shared pod2htmd.tmp/pod2htmi.tmp files
  foo.html:
          pod2html foo.pod --outfile foo.html
  bar.html:
          pod2html bar.pod --outfile bar.html
  $ make -j foo.html bar.html
</pre>
<p>You need to protect pod2html from running twice at the same time. <b>sem</b> running as a mutex will make sure only one runs:</p>

<pre>  foo.html:
          sem --id pod2html pod2html foo.pod --outfile foo.html
  bar.html:
          sem --id pod2html pod2html bar.pod --outfile bar.html
  clean: foo.html bar.html
          sem --id pod2html --wait
          rm -f pod2htmd.tmp pod2htmi.tmp
  $ make -j foo.html bar.html clean
</pre> <h2>BUGS</h2>
<p>None known.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-parallel@gnu.org&gt;.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2010-2024 Ole Tange, http://ole.tange.dk and Free Software Foundation, Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or at your option any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h3>Documentation license I</h3>
<p>Permission is granted to copy, distribute and/or modify this documentation under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the file LICENSES/GFDL-1.3-or-later.txt.</p> <h3>Documentation license II</h3>
<p>You are free:</p>
<dl> 
<dt><b>to Share</b></dt> 
<dd>to copy, distribute and transmit the work</dd> 
<dt><b>to Remix</b></dt> 
<dd>to adapt the work</dd>
</dl>
<p>Under the following conditions:</p>
<dl> 
<dt><b>Attribution</b></dt> 
<dd>You must attribute the work in the manner specified by the author or licensor (but not in any way that suggests that they endorse you or your use of the work).</dd> 
<dt><b>Share Alike</b></dt> 
<dd>If you alter, transform, or build upon this work, you may distribute the resulting work only under the same, similar or a compatible license.</dd>
</dl>
<p>With the understanding that:</p>
<dl> 
<dt><b>Waiver</b></dt> 
<dd>Any of the above conditions can be waived if you get permission from the copyright holder.</dd> 
<dt><b>Public Domain</b></dt> 
<dd>Where the work or any of its elements is in the public domain under applicable law, that status is in no way affected by the license.</dd> 
<dt><b>Other Rights</b></dt> 
<dd>In no way are any of the following rights affected by the license:</dd>
</dl> <ul> <li>Your fair dealing or fair use rights, or other applicable copyright exceptions and limitations;</li> <li>The author's moral rights;</li> <li>Rights other persons may have either in the work itself or in how the work is used, such as publicity or privacy rights.</li>
</ul> 
<dl> 
<dt><b>Notice</b></dt> 
<dd>For any reuse or distribution, you must make clear to others the license terms of this work.</dd>
</dl>
<p>A copy of the full license is included in the file as LICENCES/CC-BY-SA-4.0.txt</p> <h2>DEPENDENCIES</h2>
<p>GNU <b>sem</b> uses Perl, and the Perl modules Getopt::Long, Symbol, Fcntl.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-parallel/">parallel</a></b>(1)</p>
