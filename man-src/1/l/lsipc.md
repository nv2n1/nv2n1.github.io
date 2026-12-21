---

title: "lsipc(1)"
name: "lsipc"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsipc/"
description: "lsipc – show information on IPC facilities currently employed in the system"
---

<p>lsipc – show information on IPC facilities currently employed in the system</p> <h2>SYNOPSIS</h2>
<pre><code>lsipc [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>lsipc</b> shows information on the POSIX and System V inter-process communication facilities for which the calling process has read access.</p>
<p>The default output, as well as the default output from options with predefined output columns (like <b>--shmems</b>, etc.), is subject to change. So whenever possible, you should avoid using default outputs in your scripts. Always explicitly define expected columns by using <b>--output</b> <i>columns-list</i> in environments where a stable output is required.</p> <h2>OPTIONS</h2>
<p><b>-i</b>, <b>--id</b> <i>id</i></p>
<p>Show full details on just the one resource element (System V) identified by <i>id</i>. This option needs to be combined with one of the three resource options: <b>-m</b>, <b>-q</b> or <b>-s</b>. It is possible to override the default output format for this option with the <b>--list</b>, <b>--raw</b>, <b>--json</b> or <b>--export</b> option.</p>
<p><b>-N</b>, <b>--name</b> <i>name</i></p>
<p>Show full details on just the one resource element (POSIX) identified by <i>name</i>. This option needs to be combined with one of the three resource options: <b>-M</b>, <b>-Q</b> or <b>-S</b>. It is possible to override the default output format for this option with the <b>--list</b>, <b>--raw</b>, <b>--json</b> or <b>--export</b> option.</p>
<p><b>-g</b>, <b>--global</b></p>
<p>Show system-wide usage and limits of IPC resources. This option may be combined with one of the three resource options: <b>-m</b>, <b>-q</b> or <b>-s</b>. The default is to show information about all resources.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h3>Resource options</h3>
<p><b>-m</b>, <b>--shmems</b></p>
<p>Write information about active System V shared memory segments.</p>
<p><b>-M</b>, <b>--posix-shmems</b></p>
<p>Write information about active POSIX shared memory segments.</p>
<p><b>-q</b>, <b>--queues</b></p>
<p>Write information about active System V message queues.</p>
<p><b>-Q</b>, <b>--posix-mqueues</b></p>
<p>Write information about active POSIX message queues.</p>
<p><b>-s</b>, <b>--semaphores</b></p>
<p>Write information about active System V semaphore sets.</p>
<p><b>-S</b>, <b>--posix-semaphores</b></p>
<p>Write information about active POSIX named semaphores.</p> <h3>Output formatting</h3>
<p><b>-c</b>, <b>--creator</b></p>
<p>Show creator and owner.</p>
<p><b>-e</b>, <b>--export</b></p>
<p>Produce output in the form of key=&quot;value&quot; pairs. All potentially unsafe value characters are hex-escaped (\x&lt;code&gt;). See also option <b>--shell</b>.</p>
<p><b>-J</b>, <b>--json</b></p>
<p>Use the JSON output format.</p>
<p><b>-l</b>, <b>--list</b></p>
<p>Use the list output format. This is the default, except when <b>--id</b> is used.</p>
<p><b>-n</b>, <b>--newline</b></p>
<p>Display each piece of information on a separate line.</p>
<p><b>--noheadings</b></p>
<p>Do not print a header line.</p>
<p><b>--notruncate</b></p>
<p>Don’t truncate output.</p>
<p><b>-o</b>, <b>--output</b> <i>list</i></p>
<p>Specify which output columns to print. Use <b>--help</b> to get a list of all supported columns.</p>
<p><b>-b</b>, <b>--bytes</b></p>
<p>Print size in bytes rather than in human readable format.</p>
<p><b>-r</b>, <b>--raw</b></p>
<p>Raw output (no columnation).</p>
<p><b>-t</b>, <b>--time</b></p>
<p>Write time information. The time of the last control operation that changed the access permissions for all facilities, the time of the last <b><a href="/docs/linux/man/2-msgsnd/">msgsnd</a></b>(2) and <b><a href="/docs/linux/man/2-msgrcv/">msgrcv</a></b>(2) operations on message queues, the time of the last <b><a href="/docs/linux/man/2-shmat/">shmat</a></b>(2) and <b><a href="/docs/linux/man/2-shmdt/">shmdt</a></b>(2) operations on shared memory, and the time of the last <b><a href="/docs/linux/man/2-semop/">semop</a></b>(2) operation on semaphores.</p>
<p><b>--time-format</b> <i>type</i></p>
<p>Display dates in short, full or iso format. The default is short, this time format is designed to be space efficient and human readable.</p>
<p><b>-P</b>, <b>--numeric-perms</b></p>
<p>Print numeric permissions in PERMS column.</p>
<p><b>-y</b>, <b>--shell</b></p>
<p>The column name will be modified to contain only characters allowed for shell variable identifiers. This is usable, for example, with <b>--export</b>. Note that this feature has been automatically enabled for <b>--export</b> in version 2.37, but due to compatibility issues, now it’s necessary to request this behavior by <b>--shell</b>.</p> <h2>ENVIRONMENT</h2>
<p><b>LIBSMARTCOLS_DEBUG</b>=all</p>
<p>enables libsmartcols debug output.</p>
<p><b>LIBSMARTCOLS_DEBUG_PADDING</b>=on</p>
<p>use visible padding characters.</p>
<p><b>LIBSMARTCOLS_JSON</b>=compact|lines</p>
<p>Controls JSON output format when using <b>--json</b>. Supported values are <b>compact</b> for JSON output with minimal whitespace, and <b>lines</b> for JSON Lines format (one JSON object per line). If unset or set to any other value, pretty-printed JSON is used.</p> <h2>EXIT STATUS</h2>
<p>0</p>
<p>if OK,</p>
<p>1</p>
<p>if incorrect arguments specified,</p>
<p>2</p>
<p>if a serious error occurs.</p> <h2>HISTORY</h2>
<p>The <b>lsipc</b> utility is inspired by the <b><a href="/docs/linux/man/1-ipcs/">ipcs</a></b>(1) utility.</p> <h2>AUTHORS</h2>
<p><i>Ondrej Oprala</i> &lt;ooprala@redhat.com&gt;, <i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ipcmk/">ipcmk</a></b>(1), <b><a href="/docs/linux/man/1-ipcrm/">ipcrm</a></b>(1), <b><a href="/docs/linux/man/2-msgrcv/">msgrcv</a></b>(2), <b><a href="/docs/linux/man/2-msgsnd/">msgsnd</a></b>(2), <b><a href="/docs/linux/man/2-semget/">semget</a></b>(2), <b><a href="/docs/linux/man/2-semop/">semop</a></b>(2), <b><a href="/docs/linux/man/2-shmat/">shmat</a></b>(2), <b><a href="/docs/linux/man/2-shmdt/">shmdt</a></b>(2), <b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2), <b><a href="/docs/linux/man/7-sysvipc/">sysvipc</a></b>(7)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>lsipc</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
