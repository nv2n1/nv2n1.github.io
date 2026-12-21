---
title: "coresched(1)"
name: "coresched"
section: "1"
letter: "c"
url: "/docs/linux/man/1-coresched/"
description: "coresched – manage core scheduling cookies for tasks"
---

<p>coresched – manage core scheduling cookies for tasks</p> <h2>SYNOPSIS</h2>
<p>coresched [get] [-s pid]</p><p>coresched new [-t type] -d pid</p><p>coresched new [-t type] -- command [argument...]</p><p>coresched copy [-s pid] [-t type] -d pid</p><p>coresched copy [-s pid] [-t type] -- command [argument...]</p><h2>DESCRIPTION</h2>
<p>The <b>coresched</b> command is used to retrieve or modify the core scheduling cookies of a running process given its <i>pid</i>, or to spawn a new <i>command</i> with core scheduling cookies.</p>
<p>Core scheduling permits the definition of groups of tasks that are allowed to share a physical core. This is done by assigning a cookie to each task. Only tasks have the same cookie are allowed to be scheduled on the same physical core.</p>
<p>It is possible to either assign a new random cookie to a task, or copy a cookie from another task. It is not possible to choose the value of the cookie.</p> <h2>FUNCTIONS</h2>
<p><b>get</b></p>
<p>Retrieve the core scheduling cookie of the PID specified in <b>-s</b>. If <b>-s</b> is omitted, it will get the cookie of the current <b>coresched</b> process.</p>
<p><b>new</b></p>
<p>Assign a new cookie to an existing PID specified in <b>-d</b>, or execute <i>command</i> with a new cookie.</p>
<p><b>copy</b></p>
<p>Copy the cookie from an existing PID (<b>-s</b>) to another PID (<b>-d</b>), or execute <i>command</i> with that cookie. If <b>-s</b> is omitted, it will get the cookie of the current <b>coresched</b> process.</p>
<p>If no function is specified, it will run the <b>get</b> function.</p> <h2>OPTIONS</h2>
<p><b>-s</b>, <b>--source</b> <i>PID</i></p>
<p>Which <i>PID</i> to get the cookie from. If this option is omitted, it will get the cookie from the current <b>coresched</b> process.</p>
<p><b>-d</b>, <b>--dest</b> <i>PID</i></p>
<p>Which <i>PID</i> to modify the cookie of.</p>
<p><b>-t</b>, <b>--dest-type</b> <i>TYPE</i></p>
<p>The type of the PID whose cookie will be modified. This can be one of three values:</p>
<p>•<b>pid</b>, or process ID</p>

<p>•<b>tgid</b>, or thread group ID (default value)</p>

<p>•<b>pgid</b>, or process group ID</p> <p><b>-v</b>, <b>--verbose</b></p>
<p>Show extra information when modifying cookies of tasks.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXAMPLES</h2>
<p>Get the core scheduling cookie of the coresched task itself, usually inherited from its parent:</p>
<p><b>coresched get</b></p>
<p>Get the core scheduling cookie of a task with PID <i>123</i>:</p>
<p><b>coresched get -s</b> <i>123</i></p>
<p>Give a task with PID <i>123</i> a new core scheduling cookie:</p>
<p><b>coresched new -d</b> <i>123</i></p>
<p>Spawn a new task with a new core scheduling cookie:</p>
<p><b>coresched new</b> -- <i>command</i> [<i>argument</i>...]</p>
<p>Copy the cookie from the current coresched process another task with pid <i>456</i>:</p>
<p><b>coresched copy -d</b> <i>456</i></p>
<p>Copy the cookie from a task with pid <i>123</i> to another task with pid <i>456</i>:</p>
<p><b>coresched copy -s</b> <i>123</i> <b>-d</b> <i>456</i></p>
<p>Copy the cookie from a task with pid <i>123</i> to a new task <i>command</i>:</p>
<p><b>coresched copy -s</b> <i>123</i> -- <i>command</i> [<i>argument</i>...]</p>
<p>Copy the cookie from a task with pid <i>123</i> to the process group ID <i>456</i>:</p>
<p><b>coresched copy -s</b> <i>123</i> <b>-t</b> <i>pgid</i> <b>-d</b> <i>456</i></p> <h2>PERMISSIONS</h2>
<p>Retrieving or modifying the core scheduling cookie of a process requires <b>PTRACE_MODE_READ_REALCREDS</b> ptrace access to that process. See the section &quot;Ptrace access mode checking&quot; in <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2) for more information.</p> <h2>EXIT STATUS</h2>
<p>On success, <b>coresched</b> returns 0. If <b>coresched</b> fails, it will print an error and return 1.</p>
<p>If a <i>command</i> is being executed, the return value of <b>coresched</b> will be the return value of <i>command</i>.</p> <h2>NOTES</h2>
<p><b>coresched</b> requires core scheduling support in the kernel. This can be enabled via the <b>CONFIG_SCHED_CORE</b> kernel config option.</p> <h2>AUTHORS</h2>
<p><i>Thijs Raymakers</i> &lt;thijs@raymakers.nl&gt;, <i>Phil Auld</i> &lt;pauld@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2024 Thijs Raymakers and Phil Auld. This is free software licensed under the EUPL.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chrt/">chrt</a></b>(1), <b><a href="/docs/linux/man/1-nice/">nice</a></b>(1), <b><a href="/docs/linux/man/1-renice/">renice</a></b>(1), <b><a href="/docs/linux/man/1-taskset/">taskset</a></b>(1), <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2), <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7)</p>
<p>The Linux kernel source files <i>Documentation/admin-guide/hw-vuln/core-scheduling.rst</i></p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>coresched</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
