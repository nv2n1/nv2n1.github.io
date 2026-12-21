---

title: "ipcs(1)"
name: "ipcs"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipcs/"
description: "ipcs – show information on IPC facilities"
---

<p>ipcs – show information on IPC facilities</p> <h2>SYNOPSIS</h2>
<pre><code>ipcs [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>ipcs</b> shows information on System V inter-process communication facilities. By default it shows information about all three resources: shared memory segments, message queues, and semaphore arrays.</p> <h2>OPTIONS</h2>
<p><b>-i</b>, <b>--id</b> <i>id</i></p>
<p>Show full details on just the one resource element identified by <i>id</i>. This option needs to be combined with one of the three resource options: <b>-m</b>, <b>-q</b> or <b>-s</b>.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h3>Resource options</h3>
<p><b>-m</b>, <b>--shmems</b></p>
<p>Write information about active shared memory segments.</p>
<p><b>-q</b>, <b>--queues</b></p>
<p>Write information about active message queues.</p>
<p><b>-s</b>, <b>--semaphores</b></p>
<p>Write information about active semaphore sets.</p>
<p><b>-a</b>, <b>--all</b></p>
<p>Write information about all three resources (default).</p> <h3>Output formats</h3>
<p>Of these options only one takes effect: the last one specified.</p>
<p><b>-c</b>, <b>--creator</b></p>
<p>Show creator and owner.</p>
<p><b>-l</b>, <b>--limits</b></p>
<p>Show resource limits.</p>
<p><b>-p</b>, <b>--pid</b></p>
<p>Show PIDs of creator and last operator.</p>
<p><b>-t</b>, <b>--time</b></p>
<p>Write time information. The time of the last control operation that changed the access permissions for all facilities, the time of the last <b><a href="/docs/linux/man/2-msgsnd/">msgsnd</a></b>(2) and <b><a href="/docs/linux/man/2-msgrcv/">msgrcv</a></b>(2) operations on message queues, the time of the last <b><a href="/docs/linux/man/2-shmat/">shmat</a></b>(2) and <b><a href="/docs/linux/man/2-shmdt/">shmdt</a></b>(2) operations on shared memory, and the time of the last <b><a href="/docs/linux/man/2-semop/">semop</a></b>(2) operation on semaphores.</p>
<p><b>-u</b>, <b>--summary</b></p>
<p>Show status summary.</p> <h3>Representation</h3>
<p>These affect only the <b>-l</b> (<b>--limits</b>) option.</p>
<p><b>-b</b>, <b>--bytes</b></p>
<p>Print sizes in bytes rather than in human-readable form.</p><p>By default, sizes are shown in units that are powers of 1024 bytes. The formal abbreviations for these units (KiB, MiB, GiB, ...) are further shortened to just their first letter: K, M, G, ....</p> <p><b>--human</b></p>
<p>Print sizes in human-readable format.</p> <h2>CONFORMING TO</h2>
<p>The Linux <b>ipcs</b> utility is not fully compatible to the POSIX <b>ipcs</b> utility. The Linux version does not support the POSIX <b>-a</b>, <b>-b</b> and <b>-o</b> options, but does support the <b>-l</b> and <b>-u</b> options not defined by POSIX. A portable application shall not use the <b>-a</b>, <b>-b</b>, <b>-o</b>, <b>-l</b>, and <b>-u</b> options.</p> <h2>NOTES</h2>
<p>The current implementation of <b>ipcs</b> obtains information about available IPC resources by parsing the files in <i>/proc/sysvipc</i>. Before util-linux version v2.23, an alternate mechanism was used: the <b>IPC_STAT</b> command of <b><a href="/docs/linux/man/2-msgctl/">msgctl</a></b>(2), <b><a href="/docs/linux/man/2-semctl/">semctl</a></b>(2), and <b><a href="/docs/linux/man/2-shmctl/">shmctl</a></b>(2). This mechanism is also used in later util-linux versions in the case where <i>/proc</i> is unavailable. A limitation of the <b>IPC_STAT</b> mechanism is that it can only be used to retrieve information about IPC resources for which the user has read permission.</p> <h2>AUTHORS</h2>
<p><i>Krishna Balasubramanian</i> &lt;balasub@cis.ohio-state.edu&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ipcmk/">ipcmk</a></b>(1), <b><a href="/docs/linux/man/1-ipcrm/">ipcrm</a></b>(1), <b><a href="/docs/linux/man/2-msgrcv/">msgrcv</a></b>(2), <b><a href="/docs/linux/man/2-msgsnd/">msgsnd</a></b>(2), <b><a href="/docs/linux/man/2-semget/">semget</a></b>(2), <b><a href="/docs/linux/man/2-semop/">semop</a></b>(2), <b><a href="/docs/linux/man/2-shmat/">shmat</a></b>(2), <b><a href="/docs/linux/man/2-shmdt/">shmdt</a></b>(2), <b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2), <b><a href="/docs/linux/man/7-sysvipc/">sysvipc</a></b>(7)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>ipcs</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
