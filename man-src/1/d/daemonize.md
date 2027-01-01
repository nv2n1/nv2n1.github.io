---

title: "daemonize(1)"
name: "daemonize"
section: "1"
letter: "d"
url: "/docs/linux/man/1-daemonize/"
description: "daemonize – run a program as a Unix daemon"
---

<p>daemonize – run a program as a Unix daemon</p> <h2>SYNOPSIS</h2>
<pre><code>daemonize [-a] [-c directory] [-e stderr] [-o stdout] [-p pidfile] [-l lockfile] [-u user] [-v] path [arg] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>daemonize</b> runs a command as a Unix daemon. As defined in W. Richard Stevens' 1990 book, <i>Unix Network Programming</i> (Addison-Wesley, 1990), a daemon is “a process that executes `in the background' (i.e., without an associated terminal or login shell) either waiting for some event to occur, or waiting to perform some specified task on a periodic basis.” Upon startup, a typical daemon program will:</p>
<dl> 
<dt>o</dt> 
<dd>Close all open file descriptors (especially standard input, standard output and standard error)</dd> 
<dt>o</dt> 
<dd>Change its working directory to the root filesystem, to ensure that it doesn't tie up another filesystem and prevent it from being unmounted</dd> 
<dt>o</dt> 
<dd>Reset its <i>umask</i> value</dd> 
<dt>o</dt> 
<dd>Run in the background (i.e., <i>fork</i>)</dd> 
<dt>o</dt> 
<dd>Disassociate from its process group (usually a shell), to insulate itself from signals (such as HUP) sent to the process group</dd> 
<dt>o</dt> 
<dd>Ignore all terminal I/O signals</dd> 
<dt>o</dt> 
<dd>Disassociate from the control terminal (and take steps not to reacquire one)</dd> 
<dt>o</dt> 
<dd>Handle any <small>SIGCLD</small> signals</dd>
</dl>
<p>Most programs that are designed to be run as daemons do that work for themselves. However, you'll occasionally run across one that does not. When you must run a daemon program that does not properly make itself into a true Unix daemon, you can use <b>daemonize</b> to force it to run as a true daemon.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-a</dt> 
<dd>Append to the output files, rather than overwriting them (which is the default). Only applicable if <i>-e</i> and/or <i>-o</i> are specified.</dd> 
<dt>-c <i>directory</i></dt> 
<dd>Specifies the directory to which to change before running the program. Defaults to &quot;/&quot;. The choice for this option is important. The file system containing the daemon's working directory cannot be unmounted while the daemon is running. That's why most daemons are careful to use a working directory on the root file system.</dd> 
<dt>-e <i>stderr</i></dt> 
<dd>Redirect standard error to the specified file, instead of &quot;/dev/null&quot;. <p><b>Warning:</b> Be careful where you redirect the output! The file system containing the open file cannot be unmounted as long as the file is open. For best results, make sure that this output file is on the same file system as the daemon's working directory. (See the <i>-c</i> option.)</p> </dd> 
<dt>-E <i>name=value</i></dt> 
<dd>Add an environment variable to the environment the daemon will see. The parameter must be of the form <i>name=value.</i> This parameter may be specified multiple times.</dd> 
<dt>-o <i>stdout</i></dt> 
<dd>Redirect standard output to the specified file, instead of &quot;/dev/null&quot;. <p><b>Warning:</b> Be careful where you redirect the output! The file system containing the open file cannot be unmounted as long as the file is open. For best results, make sure that this output file is on the same file system as the daemon's working directory. (See the <i>-c</i> option.)</p> </dd> 
<dt>-p <i>pidfile</i></dt> 
<dd>Causes <b>daemonize</b> to write the numeric process ID (PID) of the running daemon to the specified file. This option is useful when the program being daemonized doesn't create its own PID file.</dd> 
<dt>-l <i>lockfile</i></dt> 
<dd>Single-instance checking. Causes <b>daemonize</b> to ensure that no more than one instance of the daemon is running by placing an exclusive lock on given lockfile. If another process already has a lock on the lockfile, <i>daemonize</i> exits.</dd>
</dl>
<p>It <i>is</i> possible to use the <i>pidfile</i> as the lock file (e.g., &quot;-p /var/run/foo -l /var/run/foo&quot;), though typical daemons use separate files.</p>
<p>NOTE: If the executed program decides to close all file descriptors, the single-instance locking will not work, since the lock depends on an open file descriptor. (The operating system kernel removes the lock once the process holding the lock closes the file or exits.) Normal processes that do not daemonize themselves do not usually close all file descriptors.</p>
<dl> 
<dt>-u <i>user</i></dt> 
<dd>Run the program as the specified user. This option only works if <b>daemonize</b> is invoked by the superuser. Note: For obvious reasons, it's very dangerous to install <b>daemonize</b> as a <i>setuid-to-root</i> executable. For that reason, <b>daemonize</b> will refuse to run if it detects that it has been installed that way.</dd> 
<dt>-v</dt> 
<dd>Cause <b>daemonize</b> to write verbose messages to standard error, telling what it's doing as it daemonizes the program.</dd>
</dl> <h2>NOTES</h2>
<p>If the host operating system provides the <b><a href="/docs/linux/man/3-daemon/">daemon</a></b>(3) library routine, <b>daemonize</b> will use it. Otherwise, <b>daemonize</b> uses its own version of <b><a href="/docs/linux/man/3-daemon/">daemon</a></b>(3). This choice is made at compile time. (BSD 4.4-derived operating systems tend to provide their own <b><a href="/docs/linux/man/3-daemon/">daemon</a></b>(3) routine.)</p>
<p>FreeBSD 5.0 introduced a <b>daemon</b>(1) command that is similar to, but less functional, than <b>daemonize</b>.</p> <h2>LICENSE</h2>
<p>This program released under a BSD-style license. For more details, consult the LICENSE file accompanying the source distribution, or visit &quot;http://software.clapper.org/daemonize/LICENSE&quot;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-daemon/">daemon</a></b>(3), <b><a href="/docs/linux/man/2-setsid/">setsid</a></b>(2), <b><a href="/docs/linux/man/2-flock/">flock</a>(2)</b></p>
<p><b>daemonize</b> Home Page: http://software.clapper.org/daemonize/</p> <h2>AUTHOR</h2>
<p>Brian M. Clapper, <i>bmc &lt;at&gt; clapper &lt;dot&gt; org</i></p> <h2>CONTRIBUTORS</h2>
<p>Support for the <i>-e</i> and <i>-o</i> options is based on a patch submitted by Tim Starling <i>(tstarling &lt;at&gt; wikimedia &lt;dot&gt; org).</i></p>
<p>Support for the <i>-l</i> option is based on a patch submitted by Yakov Lerner <i>(iler.ml &lt;at&gt; gmail &lt;dot&gt; com).</i></p>
