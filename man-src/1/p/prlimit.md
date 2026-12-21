---

title: "prlimit(1)"
name: "prlimit"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prlimit/"
description: "prlimit – get and set process resource limits"
---

<p>prlimit – get and set process resource limits</p> <h2>SYNOPSIS</h2>
<p>prlimit [options] [--resource[=limits]] [--pid PID]</p><p>prlimit [options] [--resource[=limits]] command [argument...]</p><h2>DESCRIPTION</h2>
<p>Given a process ID and one or more resources, <b>prlimit</b> tries to retrieve and/or modify the limits.</p>
<p>When <i>command</i> is given, <b>prlimit</b> will run this command with the given arguments.</p>
<p>The <i>limits</i> parameter is composed of a soft and a hard value, separated by a colon (:), in order to modify the existing values. If no <i>limits</i> are given, <b>prlimit</b> will display the current values. If one of the values is not given, then the existing one will be used. To specify the unlimited or infinity limit (<b>RLIM_INFINITY</b>), the -1 or 'unlimited' string can be passed.</p>
<p>Because of the nature of limits, the soft limit must be lower or equal to the high limit (also called the ceiling). To see all available resource limits, refer to the <b>RESOURCE OPTIONS</b> section.</p>

<p>•<i>soft</i>:<i>hard</i> Specify both limits.</p>

<p>•<i>soft</i>: Specify only the soft limit.</p>

<p>•:<i>hard</i> Specify only the hard limit.</p>

<p>•<i>value</i> Specify both limits to the same value.</p> <h2>GENERAL OPTIONS</h2>
<p><b>--noheadings</b></p>
<p>Do not print a header line.</p>
<p><b>-o</b>, <b>--output</b> <i>list</i></p>
<p>Define the output columns to use. If no output arrangement is specified, then a default set is used. Use <b>--help</b> to get a list of all supported columns.</p>
<p><b>-p</b>, <b>--pid</b> <i>PID</i></p>
<p>Specify the process ID. Without this option (and without a <i>command</i>), the running process will be used.</p>
<p><b>--raw</b></p>
<p>Use the raw output format.</p>
<p><b>--verbose</b></p>
<p>Verbose mode.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>RESOURCE OPTIONS</h2>
<p><b>-c</b>, <b>--core</b>[<b>=</b><i>limits</i>]</p>
<p>Maximum size of a core file.</p>
<p><b>-d</b>, <b>--data</b>[<b>=</b><i>limits</i>]</p>
<p>Maximum data size.</p>
<p><b>-e</b>, <b>--nice</b>[<b>=</b><i>limits</i>]</p>
<p>Maximum nice priority allowed to raise.</p>
<p><b>-f</b>, <b>--fsize</b>[<b>=</b><i>limits</i>]</p>
<p>Maximum file size.</p>
<p><b>-i</b>, <b>--sigpending</b>[<b>=</b><i>limits</i>]</p>
<p>Maximum number of pending signals.</p>
<p><b>-l</b>, <b>--memlock</b>[<b>=</b><i>limits</i>]</p>
<p>Maximum locked-in-memory address space.</p>
<p><b>-m</b>, <b>--rss</b>[<b>=</b><i>limits</i>]</p>
<p>Maximum Resident Set Size (RSS).</p>
<p><b>-n</b>, <b>--nofile</b>[<b>=</b><i>limits</i>]</p>
<p>Maximum number of open files.</p>
<p><b>-q</b>, <b>--msgqueue</b>[<b>=</b><i>limits</i>]</p>
<p>Maximum number of bytes in POSIX message queues.</p>
<p><b>-r</b>, <b>--rtprio</b>[<b>=</b><i>limits</i>]</p>
<p>Maximum real-time priority.</p>
<p><b>-s</b>, <b>--stack</b>[<b>=</b><i>limits</i>]</p>
<p>Maximum size of the stack.</p>
<p><b>-t</b>, <b>--cpu</b>[<b>=</b><i>limits</i>]</p>
<p>CPU time, in seconds.</p>
<p><b>-u</b>, <b>--nproc</b>[<b>=</b><i>limits</i>]</p>
<p>Maximum number of processes.</p>
<p><b>-v</b>, <b>--as</b>[<b>=</b><i>limits</i>]</p>
<p>Address space limit.</p>
<p><b>-x</b>, <b>--locks</b>[<b>=</b><i>limits</i>]</p>
<p>Maximum number of file locks held.</p>
<p><b>-y</b>, <b>--rttime</b>[<b>=</b><i>limits</i>]</p>
<p>Timeout for real-time tasks.</p> <h2>NOTES</h2>
<p>The <b><a href="/docs/linux/man/2-prlimit/">prlimit</a></b>(2) system call is supported since Linux 2.6.36, older kernels will break this program.</p> <h2>EXAMPLES</h2>
<p><b>prlimit --pid 13134</b></p>
<p>Display limit values for all current resources.</p>
<p><b>prlimit --pid 13134 --rss --nofile=1024:4095</b></p>
<p>Display the limits of the RSS, and set the soft and hard limits for the number of open files to 1024 and 4095, respectively.</p>
<p><b>prlimit --pid 13134 --nproc=512:</b></p>
<p>Modify only the soft limit for the number of processes.</p>
<p><b>prlimit --pid $$ --nproc=unlimited</b></p>
<p>Set for the current process both the soft and ceiling values for the number of processes to unlimited.</p>
<p><b>prlimit --cpu=10 sort -u hugefile</b></p>
<p>Set both the soft and hard CPU time limit to ten seconds and run <b><a href="/docs/linux/man/1-sort/">sort</a></b>(1).</p> <h2>AUTHORS</h2>
<p><i>Davidlohr Bueso</i> &lt;dave@gnu.org&gt; - In memory of Dennis M. Ritchie.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ulimit/">ulimit</a></b>(1p), <b><a href="/docs/linux/man/2-prlimit/">prlimit</a></b>(2)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>prlimit</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
