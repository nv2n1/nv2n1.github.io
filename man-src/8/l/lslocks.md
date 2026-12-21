---
title: "lslocks(8)"
name: "lslocks"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lslocks/"
description: "lslocks – list local system locks"
---

<p>lslocks – list local system locks</p> <h2>SYNOPSIS</h2>
<pre><code>lslocks [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>lslocks</b> lists information about all the currently held file locks in a Linux system.</p> <h2>OPTIONS</h2>
<p><b>-b</b>, <b>--bytes</b></p>
<p>Print sizes in bytes rather than in human-readable form.</p><p>By default, sizes are shown in units that are powers of 1024 bytes. The formal abbreviations for these units (KiB, MiB, GiB, ...) are further shortened to just their first letter: K, M, G, ....</p> <p><b>-H</b>, <b>--list-columns</b></p>
<p>List the columns that can be specified with the <b>--output</b> option. Can be used with <b>--json</b> or <b>--raw</b> to get the list in a machine-readable format.</p>
<p><b>-i</b>, <b>--noinaccessible</b></p>
<p>Ignore lock files which are inaccessible for the current user.</p>
<p><b>-J</b>, <b>--json</b></p>
<p>Use JSON output format.</p>
<p><b>-n</b>, <b>--noheadings</b></p>
<p>Do not print a header line.</p>
<p><b>-o</b>, <b>--output</b> <i>list</i></p>
<p>Specify which output columns to print. Use <b>--help</b> to get a list of all supported columns.</p><p>The default list of columns may be extended if <i>list</i> is specified in the format <i>+list</i> (e.g., <b>lslocks -o +BLOCKER</b>).</p> <p><b>--output-all</b></p>
<p>Output all available columns.</p>
<p><b>-p</b>, <b>--pid</b> <i>pid</i></p>
<p>Display only the locks held by the process with this <i>pid</i>.</p>
<p><b>-Q</b>, <b>--filter</b> <i>expr</i></p>
<p>Print only the locks that meet the conditions specified by the expr.</p><p>This feature is EXPERIMENTAL. See also <b>scols-filter</b>(5). For example exclude POSIX type locks, but print all READ mode ones locks on files with <i>.qcow2</i> as extension:</p>  <pre>lslocks --filter 'TYPE != &quot;POSIX&quot; and MODE == &quot;READ&quot; and PATH =~ &quot;.*\.qcow2&quot;'</pre>

<p><b>-r</b>, <b>--raw</b></p>
<p>Use the raw output format.</p>
<p><b>-u</b>, <b>--notruncate</b></p>
<p>Do not truncate text in columns.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>ENVIRONMENT</h2>
<p><b>LIBSMARTCOLS_DEBUG</b>=all</p>
<p>enables libsmartcols debug output.</p>
<p><b>LIBSMARTCOLS_DEBUG_PADDING</b>=on</p>
<p>use visible padding characters.</p>
<p><b>LIBSMARTCOLS_JSON</b>=compact|lines</p>
<p>Controls JSON output format when using <b>--json</b>. Supported values are <b>compact</b> for JSON output with minimal whitespace, and <b>lines</b> for JSON Lines format (one JSON object per line). If unset or set to any other value, pretty-printed JSON is used.</p> <h2>OUTPUT</h2>
<p>COMMAND</p>
<p>The command name of the process holding the lock.</p>
<p>PID</p>
<p>The process ID of the process.</p>
<p>TYPE</p>
<p>The type of lock; can be LEASE (created with <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)), FLOCK (created with <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2)), POSIX (created with <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) and <b><a href="/docs/linux/man/3-lockf/">lockf</a></b>(3)) or OFDLCK (created with <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)).</p>
<p>SIZE</p>
<p>Size of the locked file.</p>
<p>INODE</p>
<p>The inode number.</p>
<p>MAJ:MIN</p>
<p>The major:minor device number.</p>
<p>MODE</p>
<p>The lock’s access permissions (read, write). If the process is blocked and waiting for the lock, then the mode is postfixed with an '*' (asterisk).</p>
<p>M</p>
<p>Whether the lock is mandatory; 0 means no (meaning the lock is only advisory), 1 means yes. (See <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2).)</p>
<p>START</p>
<p>Relative byte offset of the lock.</p>
<p>END</p>
<p>Ending offset of the lock.</p>
<p>PATH</p>
<p>Full path of the lock. If none is found, or there are no permissions to read the path, it will fall back to the device’s mountpoint and &quot;...&quot; is appended to the path. The path might be truncated; use <b>--notruncate</b> to get the full path.</p>
<p>BLOCKER</p>
<p>The PID of the process which blocks the lock.</p>
<p>HOLDERS</p>
<p>The holder(s) of the lock. The format of the holder is <i>PID</i>,<i>COMMAND</i>,<i>FD</i>. If a lock is an open file description-oriented lock, there can be more than one holder for the lock. See the NOTES below.</p> <h2>ENVIRONMENT</h2>
<p>LSLOCKS_COLUMNS=</p>
<p>Specifies a comma-separated list of output columns to print. All columns listed by <b>--list-columns</b> can be used.</p> <h2>NOTES</h2>
<p>The <b>lslocks</b> command is meant to replace the <b>lslk</b>(8) command, originally written by <i>Victor A. Abell</i> &lt;abe@purdue.edu&gt; and unmaintained since 2001.</p>
<p>&quot;The process holding the lock&quot; for leases, FLOCK locks, and OFD locks is a fake-concept. They are associated with the open file description on which they are acquired. With <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and/or <b><a href="/docs/linux/man/3-cmsg/">cmsg</a></b>(3), multiple processes can share an open file description. So the holder process of a lease (or a lock) is not uniquely determined. <b>lslocks</b> shows the one of the holder processes in COMMAND and PID columns.</p>
<p>The default output is subject to change. So whenever possible, you should avoid using default output in your scripts.</p>
<p>For OFD locks, the PID column may show -1. Such lines cannot be selected by the filter, because the current filter engine does not support negative numbers.</p> <h2>AUTHORS</h2>
<p><i>Davidlohr Bueso</i> &lt;dave@gnu.org&gt; <i>Christian Goeschel Ndjomouo</i> &lt;cgoesc2@wgu.edu&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flock/">flock</a></b>(1), <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/3-lockf/">lockf</a></b>(3), <b>scols-filter</b>(5)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>lslocks</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
