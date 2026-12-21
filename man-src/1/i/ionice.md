---

title: "ionice(1)"
name: "ionice"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ionice/"
description: "ionice – set or get process I/O scheduling class and priority"
---

<p>ionice – set or get process I/O scheduling class and priority</p> <h2>SYNOPSIS</h2>
<p>ionice [-c class] [-n level] [-t] -p PID</p><p>ionice [-c class] [-n level] [-t] -P PGID</p><p>ionice [-c class] [-n level] [-t] -u UID</p><p>ionice [-c class] [-n level] [-t] command [argument] ...</p><h2>DESCRIPTION</h2>
<p>This program sets or gets the I/O scheduling class and priority for a program. If no arguments or just <b>-p</b> is given, <b>ionice</b> will query the current I/O scheduling class and priority for that process.</p>
<p>When <i>command</i> is given, <b>ionice</b> will run this command with the given arguments. If no <i>class</i> is specified, then <i>command</i> will be executed with the &quot;best-effort&quot; scheduling class. The default priority level is 4.</p>
<p>As of this writing, a process can be in one of three scheduling classes:</p>
<p><b>Idle</b></p>
<p>A program running with idle I/O priority will only get disk time when no other program has asked for disk I/O for a defined grace period. The impact of an idle I/O process on normal system activity should be zero. This scheduling class does not take a priority argument. Presently, this scheduling class is permitted for an ordinary user (since kernel 2.6.25).</p>
<p><b>Best-effort</b></p>
<p>This is the effective scheduling class for any process that has not asked for a specific I/O priority. This class takes a priority argument from <i>0-7</i>, with a lower number being higher priority. Programs running at the same best-effort priority are served in a round-robin fashion.</p><p>Note that before kernel 2.6.26 a process that has not asked for an I/O priority formally uses &quot;<b>none</b>&quot; as scheduling class, but the I/O scheduler will treat such processes as if it were in the best-effort class. The priority within the best-effort class will be dynamically derived from the CPU nice level of the process: io_priority = (cpu_nice + 20) / 5.</p>
<p>For kernels after 2.6.26 with the CFQ I/O scheduler, a process that has not asked for an I/O priority inherits its CPU scheduling class. The I/O priority is derived from the CPU nice level of the process (same as before kernel 2.6.26).</p> <p><b>Realtime</b></p>
<p>The RT scheduling class is given first access to the disk, regardless of what else is going on in the system. Thus the RT class needs to be used with some care, as it can starve other processes. As with the best-effort class, 8 priority levels are defined denoting how big a time slice a given process will receive on each scheduling window. This scheduling class is not permitted for an ordinary (i.e., non-root) user.</p> <h2>OPTIONS</h2>
<p><b>-c</b>, <b>--class</b> <i>class</i></p>
<p>Specify the name or number of the scheduling class to use; 0 for none, 1 for realtime, 2 for best-effort, 3 for idle.</p>
<p><b>-n</b>, <b>--classdata</b> <i>level</i></p>
<p>Specify the scheduling class data. This only has an effect if the class accepts an argument. For realtime and best-effort, <i>0-7</i> are valid data (priority levels), and 0 represents the highest priority level.</p>
<p><b>-p</b>, <b>--pid</b> <i>PID</i>...</p>
<p>Specify the process IDs of running processes for which to get or set the scheduling parameters.</p>
<p><b>-P</b>, <b>--pgid</b> <i>PGID</i>...</p>
<p>Specify the process group IDs of running processes for which to get or set the scheduling parameters.</p>
<p><b>-t</b>, <b>--ignore</b></p>
<p>Ignore failure to set the requested priority. If <i>command</i> was specified, run it even in case it was not possible to set the desired scheduling priority, which can happen due to insufficient privileges or an old kernel version.</p>
<p><b>-u</b>, <b>--uid</b> <i>UID</i>...</p>
<p>Specify the user IDs of running processes for which to get or set the scheduling parameters.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>NOTES</h2>
<p>Linux supports I/O scheduling priorities and classes since 2.6.13 with the CFQ I/O scheduler.</p> <h2>EXAMPLES</h2>
<p>•# <b>ionice</b> -c 3 -p 89</p>
<p>Sets process with PID 89 as an idle I/O process.</p>

<p>•# <b>ionice</b> -c 2 -n 0 bash</p>
<p>Runs 'bash' as a best-effort program with highest priority.</p>

<p>•# <b>ionice</b> -p 89 91</p>
<p>Prints the class and priority of the processes with PID 89 and 91.</p> <h2>AUTHORS</h2>
<p><i>Jens Axboe</i> &lt;jens@axboe.dk&gt;, <i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioprio_set/">ioprio_set</a></b>(2)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>ionice</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
