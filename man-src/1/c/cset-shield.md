---
title: "cset-shield(1)"
name: "cset-shield"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cset-shield/"
description: "cset-shield – cpuset supercommand which implements cpu shielding"
---

<p>cset-shield – cpuset supercommand which implements cpu shielding</p> <h2>SYNOPSIS</h2>
<pre><code>cset [cset options] shield [shield options] [args]
cset shield --help
cset shield
cset shield --cpu 1-7
cset shield --cpu 1-7 --kthread=on
cset shield --exec /opt/software/myapp/doit --my_opt1 --my_opt2
cset shield --user appuser --exec run_benchmark.sh
cset shield --shield --pid 1024,2048,5000-1000
cset shield --unshield --pid 6000-8500
cset shield --kthread=off
cset shield --kthread=on
cset shield --shield bash</code></pre><h2>OPTIONS</h2>
<p>-h, --help</p>
<p>prints the list of options for this command</p>
<p>-c CPUSPEC, --cpu=CPUSPEC</p>
<p>modifies or initializes the shield cpusets</p>
<p>-r, --reset</p>
<p>destroys the shield</p>
<p>-e, --exec</p>
<p>executes args in the shield</p>
<p>--user=USER</p>
<p>use this USER for --exec (id or name)</p>
<p>--group=GROUP</p>
<p>use this GROUP for --exec (id or name)</p>
<p>-s, --shield</p>
<p>shield PIDSPEC specified with -p/--pid of processes or threads</p>
<p>-u, --unshield</p>
<p>remove PIDSPEC specified with -p/--pid of processes or threads from the shield, the tasks keep running in the unshielded cpuset</p>
<p>--threads</p>
<p>if specified, any processes found in the PIDSPEC to have multiple threads will automatically have all their threads added to the PIDSPEC (use to shield or unshield all related threads)</p>
<p>-k on|off, --kthread=on|off</p>
<p>shield from unbound interrupt threads as well</p>
<p>-f, --force</p>
<p>force operation, use with care</p>
<p>-v, --verbose</p>
<p>prints more detailed output, additive</p>
<p>--sysset=SYSSET</p>
<p>optionally specify system cpuset name</p>
<p>--userset=USERSET</p>
<p>optionally specify user cpuset name</p> <h2>DESCRIPTION</h2>
<p>This is a supercommand that creates basic cpu shielding. The normal cset commands can of course be used to create this basic shield, but the shield command combines many such commands to create and manage a common type of cpu shielding setup.</p>
<p>The concept of shielding implies at minimum three cpusets, for example: root, user and system. The root cpuset always exists in all implementations of cpusets and contains all available CPUs on the machine. The system cpuset is so named because normal system tasks are made to run on it. The user cpuset is so named because that is the &quot;shielded&quot; cpuset on which you would run your tasks of interest.</p>
<p>Usually, CPU zero would be in the system set and the rest of the CPUs would be in the user set. After creation of the cpusets, all processes running in the root cpuset are moved to the system cpuset. Thus any new processes or threads spawned from these processes will also run the system cpuset.</p>
<p>If the optional --kthread=on option is given to the shield command, then all kernel threads (with exception of the per-CPU bound interrupt kernel threads) are also moved to the system set.</p>
<p>One executes processes on the shielded user cpuset with the --exec subcommand or moves processes or threads to the shielded cpuset with the --shield subcommand with a --pid option.</p>

<p><br/>
<b>Note</b>
<br/>
You do not need to specify which cpuset a process or thread is running in initially when using the --shield subcommand.</p><p>To create a shield, you would execute the shield command with the --cpu option that specifies CPUSPEC argument that assigns CPUs to be under the shield (this means assigned to the user cpuset, all other cpus will be assigned to the system set).</p><p>For example:</p>
<p><b># cset shield --cpu=1-3</b></p>
<p>On a 4-way machine, this command will dedicate the first processor, CPU0, for the system set (unshielded) and the last three processors, CPU1, CPU2, CPU3, for the user set (shielded).</p>
<p>The CPUSPEC will accept a comma separated list of CPUs and inclusive range specifications. For example, --cpu=1,3,5-7 will assign CPU1, CPU3, CPU5, CPU6, and CPU7 to the user (or shielded) cpuset and the inverse of that to the system (or unshielded) cpuset.</p>
<p>If you do not like the names &quot;system&quot; and &quot;user&quot; for the unshielded and shielded sets respectively, or if those names are used already, then use the --sysset and --userset options.</p>
<p>For example:</p>
<p><b># cset shield --sysset=free --userset=cage --cpu=2,3 --kthread=on</b></p>
<p>The above command will use the name &quot;free&quot; for the unshielded system cpuset, the name &quot;cage&quot; for the shielded user cpuset, initialize these cpusets and dedicate CPU0 and CPU1 to the &quot;free&quot; set and (on a 4-way machine) dedicate CPU2 and CPU3 to the &quot;cage&quot; set. Further, the command moves all processes and threads, including kernel threads from the root cpuset to the &quot;free&quot; cpuset.</p>

<p><br/>
<b>Note</b>
<br/>
If you do use the --sysset/--userset options, then you must continue to use those for every invocation of the shield supercommand.</p><p>After initialization, you can run the process of interest on the shielded cpuset with the --exec subcommand, or move processes or threads already running to the shielded cpuset with the --shield subcommand and the --pid option.</p><p>Note that if your execed command takes options, then use the traditional &quot;--&quot; marker to separate cset’s options from your command’s options.</p>
<p>For example:</p>
<p><b># cset shield --exec — ls -l</b></p>
<p>This command will execute &quot;ls -l&quot; inside the shield.</p>
<p>The PIDSPEC argument taken for the --pid (or -p) option is a comma separated list of PIDs or TIDs. The list can also include brackets of PIDs or TIDs that are inclusive of the endpoints.</p>
<p>For example:</p>

 <pre>1,2,5               Means processes 1, 2 and 5
1,2,600-700         Means processes 1, 2 and from 600 to 700</pre> <p><b># cset shield --shield --pid=50-65</b></p>
<p>The above command moves all processes and threads with PID or TID in the range 50-65 inclusive, from the system cpuset into the shielded user cpuset. If they are running in the root cpuset, you must use the --force option to actually move them into the shield.</p>

<p><br/>
<b>Note</b>
<br/>
The range of PIDs or TIDs does not need to have every position populated. In other words, for the example above, if there is only one process, say PID 57, in the range of 50-65, then only that process will be moved.</p><p>The --unshield (or -u) subcommand will remove the specified processes or threads from the shielded cpuset and move them into the unshielded (or system) cpuset. This command is also used in conjunction with a -p/--pid option that specifies a PIDSPEC argument, the same as for the --shield subcommand.</p><p>Both the --shield and the --unshield commands will also finally output the number of tasks running in the shield and out of the shield if you do not specify a PIDSPEC with --pid. By specifying also a --verbose in addition, then you will get a listing of every task that is running in either the shield or out of the shield.</p>
<p>Using no subcommand, ie. only &quot;cset shield&quot;, will output the status of both shield and non-shield. Tasks will be listed if --verbose is used.</p>
<p>You can adjust which CPUs are in the shielded cpuset by issuing the --cpu subcommand again anytime after the shield has been initialized.</p>
<p>For example if the original shield contained CPU0 and CPU1 in the system set and CPU2 and CPU3 in the user set, if you then issue the following command:</p>
<p><b># cset shield --cpu=1,2,3</b></p>
<p>then that command will move CPU1 into the shielded &quot;user&quot; cpuset. Any processes or threads that were running on CPU1 that belonged to the unshielded &quot;system&quot; cpuset are migrated to CPU0 by the system.</p>
<p>The --reset subcommand will in essence destroy the shield. For example, if there was a shield on a 4-way machine with CPU0 in system and CPUs 1-3 in user with processes running on the user cpuset (i.e. in the shield), and a --reset subcommand was issued, then all processes running in both system and user cpusets would be migrated to the root cpuset (which has access to all CPUs and never goes away), after which both system and user cpusets would be destroyed.</p>

<p><br/>
<b>Note</b>
<br/>
Even though you can mix general usage of cpusets with the shielding concepts described here, you generally will not want to. For more complex shielding or usage scenarios, one would generally use the normal cpuset commands (i.e. cset set and proc) directly.</p> <h2>LICENSE</h2>
<p>Cpuset is licensed under the GNU GPL V2 only.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008-2011 Novell Inc.</p> <h2>AUTHOR</h2>
<p>Written by Alex Tsariounov &lt;tsariounov@gmail.com&gt;.</p> <h2>SEE ALSO</h2>
<p>cset(1), cset-set(1), cset-proc(1)</p>
<p>/usr/share/doc/packages/cpuset/html/tutorial.html</p>
<p><a href="/docs/linux/man/1-taskset/">taskset</a>(1), <a href="/docs/linux/man/1-chrt/">chrt</a>(1)</p>
<p>/usr/src/linux/Documentation/cpusets.txt</p> <h2>AUTHOR</h2>
<p><b>Alex Tsariounov</b> &lt;tsariounov@gmail.com&gt;</p>
<p>Author.</p>
