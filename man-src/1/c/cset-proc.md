---
title: "cset-proc(1)"
name: "cset-proc"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cset-proc/"
description: "cset-proc – manage processes running in cpusets"
---

<p>cset-proc – manage processes running in cpusets</p> <h2>SYNOPSIS</h2>
<pre><code>cset [cset options] proc [proc options] [args]
cset proc --help
cset proc
cset proc my_set my_other_set
cset proc --list --set my_set
cset proc --exec my_set /opt/software/my_code --my_opt_1
cset proc --set my_set --exec /opt/software/my_code --my_opt_1
cset proc --move 2442,3000-3200 my_set
cset proc --move --pid=2442,3000-3200 --toset=my_set
cset proc --move --fromset=my_set_1 --toset=my_set_2
cset proc --move --pid=42 --fromset=/group1/myset --toset=/group2/yourset</code></pre><h2>OPTIONS</h2>
<p>-h, --help</p>
<p>prints the list of options for this command</p>
<p>-l, --list</p>
<p>list processes in the specified cpuset</p>
<p>-e, --exec</p>
<p>execute arguments in the specified cpuset</p>
<p>-u USER, --user=USER</p>
<p>use this USER to --exec (id or name)</p>
<p>-g GROUP, --group=GROUP</p>
<p>use this GROUP to --exec (id or name)</p>
<p>-m, --move</p>
<p>move specified tasks to specified cpuset; to move a PIDSPEC to a cpuset, use -m PIDSPEC cpuset; to move all tasks specify --fromset and --toset</p>
<p>-p PIDSPEC, --pid=PIDSPEC</p>
<p>specify pid or tid specification</p>
<p>--threads</p>
<p>if specified, any processes found in the PIDSPEC to have multiple threads will automatically have all their threads added to the PIDSPEC (use to move all related threads to a cpuset)</p>
<p>-s CPUSET, --set=CPUSET</p>
<p>specify name of immediate cpuset</p>
<p>-t TOSET, --toset=TOSET</p>
<p>specify name of destination cpuset</p>
<p>-f FROMSET, --fromset=FROMSET</p>
<p>specify name of origination cpuset</p>
<p>-k, --kthread</p>
<p>move, or include moving, unbound kernel threads</p>
<p>--force</p>
<p>force all processes and threads to be moved</p>
<p>-v, --verbose</p>
<p>prints more detailed output, additive</p> <h2>DESCRIPTION</h2>
<p>This command is used to run and manage arbitrary processes on specified cpusets. It is also used to move pre-existing processes and threads to specified cpusets. You may note there is no &quot;kill&quot; or &quot;destroy&quot; option — use the standard OS ^C or kill commands for that.</p>
<p>To list which tasks are running in a particular cpuset, use the --list command.</p>
<p>For example:</p>
<p><b># cset proc --list --set myset</b></p>
<p>This command will list all the tasks running in the cpuset called &quot;myset&quot;.</p>
<p>Processes are created by specifying the path to the executable and specifying the cpuset that the process is to be created in.</p>
<p>For example:</p>
<p><b># cset proc --set=blazing_cpuset --exec /usr/bin/fast_code</b></p>
<p>This command will execute the /usr/bin/fast_code program on the &quot;blazing_cpuset&quot; cpuset.</p>
<p>Note that if your command takes options, then use the traditional &quot;--&quot; marker to separate cset’s options from your command’s options.</p>
<p>For example:</p>
<p><b># cset proc --set myset --exec — ls -l</b></p>
<p>This command will execute &quot;ls -l&quot; on the cpuset called &quot;myset&quot;.</p>
<p>The PIDSPEC argument taken for the move command is a comma separated list of PIDs or TIDs. The list can also include brackets of PIDs or TIDs (i.e. tasks) that are inclusive of the endpoints.</p>
<p>For example:</p>

 <pre>1,2,5         Means processes 1, 2 and 5
1,2,600-700   Means processes 1, 2 and from 600 to 700</pre> 

<p><br/>
<b>Note</b>
<br/>
The range of PIDs or TIDs does not need to have every position populated. In other words, for the example above, if there is only one process, say PID 57, in the range of 50-65, then only that process will be moved.</p><p>To move a PIDSPEC to a specific cpuset, you can either specify the PIDSPEC with --pid and the destination cpuset with --toset, or use the short hand and list the cpuset name after the PIDSPEC for the --move arguments.</p><p>The move command accepts multiple common calling methods. For example, the following commands are equivalent:</p>
<p><b># cset proc --move 2442,3000-3200 reserved_set</b></p>
<p><b># cset proc --move --pid=2442,3000-3200 --toset=reserved_set</b></p>
<p>These commands move the tasks defined as 2442 and any running task between 3000 and 3200 inclusive of the ends to the cpuset called &quot;reserved_set&quot;.</p>
<p>Specifying the --fromset is not necessary since the tasks will be moved to the destination cpuset no matter which cpuset they are currently running on.</p>

<p><br/>
<b>Note</b>
<br/>
However, if you do specify a cpuset with the --fromset option, then only those tasks that are both in the PIDSPEC <b>and</b> are running in the cpuset specified by --fromset will be moved. I.e., if there is a task running on the system but not in --fromset that is in PIDSPEC, it will not be moved.</p><p>If the --threads switch is used, then the proc command will gather any threads of belonging to any processes or threads that are specified in the PIDSPEC and move them. This provides an easy way to move all related threads: just pick one TID from the set and use the --threads option.</p><p>To move all userspace tasks from one cpuset to another, you need to specify the source and destination cpuset by name.</p>
<p>For example:</p>
<p><b># cset proc --move --fromset=comp1 --toset=comp42</b></p>
<p>This command specifies that all processes and threads running on cpuset &quot;comp1&quot; be moved to cpuset &quot;comp42&quot;.</p>

<p><br/>
<b>Note</b>
<br/>
This move command will not move kernel threads unless the -k/--kthread switch is specified. If it is, then all unbound kernel threads will be added to the move. Unbound kernel threads are those that can run on any CPU. If you <b>also specify</b> the --force switch, then all tasks, kernel or not, bound or not, will be moved.</p> 
<p><br/>
<b>Caution</b>
<br/>
Please be cautious with the --force switch, since moving a kernel thread that is bound to a specific CPU to a cpuset that does not include that CPU can cause a system hang.</p><p>You must specify unique cpuset names for the both exec and move commands. If a simple name passed to the --fromset, --toset and --set parameters is unique on the system then that command executes. However, if there are multiple cpusets by that name, then you will need to specify which one you mean with a full path rooted at the base cpuset tree.</p><p>For example, suppose you have the following cpuset tree:</p>

 <pre>/cpusets
  /group1
    /myset
    /yourset
  /group2
    /myset
    /yourset</pre> <p>Then, to move a process from myset in group1 to yourset in group2, you would have to issue the following command:</p>
<p># cset proc --move --pid=50 --fromset=/group1/myset --toset=/group2/yourset</p>
<p>You do not have to worry about where in the Linux filesystem the cpuset filesystem is mounted. The cset command takes care of that. Any cpusets that are specified by path (such as above), are done with respect to the root of the cpuset filesystem.</p> <h2>LICENSE</h2>
<p>Cpuset is licensed under the GNU GPL V2 only.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008-2011 Novell Inc.</p> <h2>AUTHOR</h2>
<p>Written by Alex Tsariounov &lt;tsariounov@gmail.com&gt;.</p> <h2>SEE ALSO</h2>
<p>cset(1), cset-set(1), cset-shield(1)</p>
<p>/usr/share/doc/packages/cpuset/html/tutorial.html</p>
<p><a href="/docs/linux/man/1-taskset/">taskset</a>(1), <a href="/docs/linux/man/1-chrt/">chrt</a>(1)</p>
<p>/usr/src/linux/Documentation/cpusets.txt</p> <h2>AUTHOR</h2>
<p><b>Alex Tsariounov</b> &lt;tsariounov@gmail.com&gt;</p>
<p>Author.</p>
