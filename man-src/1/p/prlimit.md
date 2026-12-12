---

title: "prlimit(1)"
name: "prlimit"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prlimit/"
description: "prlimit – get and set process resource limits"
---

<p> prlimit &#8211; get and set process resource limits </p>
<h2>SYNOPSIS</h2>
<p> <code>prlimit</code> [options] [<code>--resource</code>[=<i>limits</i>]] [<code>--pid</code> <i>PID</i>] </p>
<p> <code>prlimit</code> [options] [<code>--resource</code>[=<i>limits</i>]] <i>command</i> [<i>argument</i>&#8230;]</p>
<h2>DESCRIPTION</h2>
<p> Given a process ID and one or more resources, <code>prlimit</code> tries to retrieve and/or modify the limits. </p>
<p> When <i>command</i> is given, <code>prlimit</code> will run this command with the given arguments. </p>
<p> The <i>limits</i> parameter is composed of a soft and a hard value, separated by a colon (:), in order to modify the existing values. If no <i>limits</i> are given, <code>prlimit</code> will display the current values. If one of the values is not given, then the existing one will be used. To specify the unlimited or infinity limit (<code>RLIM_INFINITY</code>), the -1 or &#8216;unlimited&#8217; string can be passed. </p>
<p> Because of the nature of limits, the soft limit must be lower or equal to the high limit (also called the ceiling). To see all available resource limits, refer to the RESOURCE OPTIONS section. </p>
<dl>
<dd> &bull; <i>soft</i>:_hard_ Specify both limits.</dd></dl>
<dl>
<dd> &bull; <i>soft</i>: Specify only the soft limit.</dd></dl>
<dl>
<dd> &bull; :<i>hard</i> Specify only the hard limit.</dd></dl>
<dl>
<dd> &bull; <i>value</i> Specify both limits to the same value.</dd></dl>
<h2>GENERAL OPTIONS</h2>
<p> <code>-h, --help</code></p>
<dl>
<dd> Display help text and exit.</dd></dl>
<p> <code>--noheadings</code></p>
<dl>
<dd> Do not print a header line.</dd></dl>
<p> <code>-o, --output</code> <i>list</i></p>
<dl>
<dd> Define the output columns to use. If no output arrangement is specified, then a default set is used. Use <code>--help</code> to get a list of all supported columns.</dd></dl>
<p> <code>-p, --pid</code></p>
<dl>
<dd> Specify the process id; if none is given, the running process will be used.</dd></dl>
<p> <code>--raw</code></p>
<dl>
<dd> Use the raw output format.</dd></dl>
<p> <code>--verbose</code></p>
<dl>
<dd> Verbose mode.</dd></dl>
<p> <code>-V, --version</code></p>
<dl>
<dd> Display version information and exit.</dd></dl>
<h2>RESOURCE OPTIONS</h2>
<p> <code>-c, --core</code>[=<i>limits</i>]</p>
<dl>
<dd> Maximum size of a core file.</dd></dl>
<p> <code>-d, --data</code>[=<i>limits</i>]</p>
<dl>
<dd> Maximum data size.</dd></dl>
<p> <code>-e, --nice</code>[=<i>limits</i>]</p>
<dl>
<dd> Maximum nice priority allowed to raise.</dd></dl>
<p> <code>-f, --fsize</code>[=<i>limits</i>]</p>
<dl>
<dd> Maximum file size.</dd></dl>
<p> <code>-i, --sigpending</code>[=<i>limits</i>]</p>
<dl>
<dd> Maximum number of pending signals.</dd></dl>
<p> <code>-l, --memlock</code>[=<i>limits</i>]</p>
<dl>
<dd> Maximum locked-in-memory address space.</dd></dl>
<p> <code>-m, --rss</code>[=<i>limits</i>]</p>
<dl>
<dd> Maximum Resident Set Size (RSS).</dd></dl>
<p> <code>-n, --nofile</code>[=<i>limits</i>]</p>
<dl>
<dd> Maximum number of open files.</dd></dl>
<p> <code>-q, --msgqueue</code>[=<i>limits</i>]</p>
<dl>
<dd> Maximum number of bytes in POSIX message queues.</dd></dl>
<p> <code>-r, --rtprio</code>[=<i>limits</i>]</p>
<dl>
<dd> Maximum real-time priority.</dd></dl>
<p> <code>-s, --stack</code>[=<i>limits</i>]</p>
<dl>
<dd> Maximum size of the stack.</dd></dl>
<p> <code>-t, --cpu</code>[=<i>limits</i>]</p>
<dl>
<dd> CPU time, in seconds.</dd></dl>
<p> <code>-u, --nproc</code>[=<i>limits</i>]</p>
<dl>
<dd> Maximum number of processes.</dd></dl>
<p> <code>-v, --as</code>[=<i>limits</i>]</p>
<dl>
<dd> Address space limit.</dd></dl>
<p> <code>-x, --locks</code>[=<i>limits</i>]</p>
<dl>
<dd> Maximum number of file locks held.</dd></dl>
<p> <code>-y, --rttime</code>[=<i>limits</i>]</p>
<dl>
<dd> Timeout for real-time tasks.</dd></dl>
<h2>NOTES</h2>
<p> The <code>prlimit</code> system call is supported since Linux 2.6.36, older kernels will break this program.</p>
<h2>EXAMPLES</h2>
<p> <code>prlimit --pid 13134</code></p>
<dl>
<dd> Display limit values for all current resources.</dd></dl>
<p> <code>prlimit --pid 13134 --rss --nofile=1024:4095</code></p>
<dl>
<dd> Display the limits of the RSS, and set the soft and hard limits for the number of open files to 1024 and 4095, respectively.</dd></dl>
<p> <code>prlimit --pid 13134 --nproc=512:</code></p>
<dl>
<dd> Modify only the soft limit for the number of processes.</dd></dl>
<p> <code>prlimit --pid $$ --nproc=unlimited</code></p>
<dl>
<dd> Set for the current process both the soft and ceiling values for the number of processes to unlimited.</dd></dl>
<p> <code>prlimit --cpu=10 sort -u hugefile</code></p>
<dl>
<dd> Set both the soft and hard CPU time limit to ten seconds and run &#8216;sort&#8217;.</dd></dl>
<h2>AUTHORS</h2>
<p> &#8211; In memory of Dennis M. Ritchie.</p>
<h2>SEE ALSO</h2>
<p> <code>ulimit</code>(1p), <code><a href="/docs/linux/man/2-prlimit/">prlimit</a></code>(2)</p>
<h2>REPORTING BUGS</h2>
<p> For bug reports, use the issue tracker at <i></i> &lt;<a rel="nofollow" href="https://github.com/karelzak/util-linux/issues">https://github.com/karelzak/util-linux/issues</a>&gt;.</p>
<h2>AVAILABILITY</h2>
<p> The <code>prlimit</code> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;<a rel="nofollow" href="https://www.kernel.org/pub/linux/utils/util-linux/">https://www.kernel.org/pub/linux/utils/util-linux/</a>&gt;. </p>
