---

title: "flock(1)"
name: "flock"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flock/"
description: "flock – manage locks from shell scripts"
---

<p>flock – manage locks from shell scripts</p> <h2>SYNOPSIS</h2>
<p>flock [options] file|directory command [arguments]</p><p>flock [options] file|directory -c command</p><p>flock [options] number</p><h2>DESCRIPTION</h2>
<p>This utility manages <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) locks from within shell scripts or from the command line.</p>
<p>The first and second of the above forms wrap the lock around the execution of a <i>command</i>, in a manner similar to <b><a href="/docs/linux/man/1-su/">su</a></b>(1) or <b><a href="/docs/linux/man/1-newgrp/">newgrp</a></b>(1). They lock a specified <i>file</i> or <i>directory</i>, which is created (assuming appropriate permissions) if it does not already exist. By default, if the lock cannot be immediately acquired, <b>flock</b> waits until the lock is available.</p>
<p>The third form uses an open file by its file descriptor <i>number</i>. See the examples below for how that can be used.</p> <h2>OPTIONS</h2>
<p><b>-c</b>, <b>--command</b> <i>command</i></p>
<p>Pass a single <i>command</i>, without arguments, to the shell with <b>-c</b>.</p>
<p><b>-E</b>, <b>--conflict-exit-code</b> <i>number</i></p>
<p>The exit status used when the <b>-n</b> option is in use, and the conflicting lock exists, or the <b>-w</b> option is in use, and the timeout is reached. The default value is <b>1</b>. The <i>number</i> has to be in the range of 0 to 255.</p>
<p><b>-F</b>, <b>--no-fork</b></p>
<p>Do not fork before executing <i>command</i>. Upon execution the flock process is replaced by <i>command</i> which continues to hold the lock. This option is incompatible with <b>--close</b> as there would otherwise be nothing left to hold the lock.</p>
<p><b>-e</b>, <b>-x</b>, <b>--exclusive</b></p>
<p>Obtain an exclusive lock, sometimes called a write lock. This is the default.</p>
<p><b>-n</b>, <b>--nb</b>, <b>--nonblocking</b></p>
<p>Fail rather than wait if the lock cannot be immediately acquired. See the <b>-E</b> option for the exit status used.</p>
<p><b>-o</b>, <b>--close</b></p>
<p>Close the file descriptor on which the lock is held before executing <i>command</i>. This is useful if <i>command</i> spawns a child process which should not be holding the lock.</p>
<p><b>-s</b>, <b>--shared</b></p>
<p>Obtain a shared lock, sometimes called a read lock.</p>
<p><b>-u</b>, <b>--unlock</b></p>
<p>Drop a lock. This is usually not required, since a lock is automatically dropped when the file is closed. However, it may be required in special cases, for example if the enclosed command group may have forked a background process which should not be holding the lock.</p>
<p><b>-w</b>, <b>--wait</b>, <b>--timeout</b> <i>seconds</i></p>
<p>Fail if the lock cannot be acquired within <i>seconds</i>. Decimal fractional values are allowed. See the <b>-E</b> option for the exit status used. The zero number of <i>seconds</i> is interpreted as <b>--nonblock</b>.</p>
<p><b>--fcntl</b></p>
<p>Instead of <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2), apply an <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) open file description lock (that is, using the <b>F_OFD_SETLK</b> (non-blocking) or <b>F_OFD_SETLKW</b> (blocking) commands). These locks are independent of those applied via <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2), but, unlike traditional POSIX <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) locks (<b>F_SETLK</b>, <b>F_SETLKW</b>), have semantics matching those of <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2).</p><p>This is only available on kernel versions &gt;= 3.15.</p> <p><b>--start</b> <i>offset</i></p>
<p>The starting offset for lock. This option implies <b>--fcntl</b>.</p>
<p><b>--length</b> <i>number</i></p>
<p>The number of bytes to lock. This option implies <b>--fcntl</b>.</p>
<p><b>--verbose</b></p>
<p>Report how long it took to acquire the lock, or why the lock could not be obtained.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXIT STATUS</h2>
<p>The command uses &lt;sysexits.h&gt; exit status values for everything, except when using either of the options <b>-n</b> or <b>-w</b> which report a failure to acquire the lock with an exit status given by the <b>-E</b> option, or 1 by default. The exit status given by <b>-E</b> has to be in the range of 0 to 255.</p>
<p>When using the <i>command</i> variant, and executing the child worked, then the exit status is that of the child command.</p> <h2>NOTES</h2>
<p><b>flock</b> does not detect deadlock. See <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) for details.</p>
<p>Some file systems (e. g. NFS and CIFS) have a limited implementation of <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) and flock may always fail. For details see <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2), <b><a href="/docs/linux/man/5-nfs/">nfs</a></b>(5) and <b>mount.cifs</b>(8). Depending on mount options, flock can always fail there.</p> <h2>EXAMPLES</h2>
<p>Note that &quot;shell&gt; &quot; in examples is a command line prompt.</p>
<p>shell1&gt; flock /tmp -c cat; shell2&gt; flock -w .007 /tmp -c echo; /bin/echo $?</p>
<p>Set exclusive lock to directory <i>/tmp</i> and the second command will fail.</p>
<p>shell1&gt; flock -s /tmp -c cat; shell2&gt; flock -s -w .007 /tmp -c echo; /bin/echo $?</p>
<p>Set shared lock to directory <i>/tmp</i> and the second command will not fail. Notice that attempting to get exclusive lock with second command would fail.</p>
<p>shell&gt; flock -x local-lock-file echo 'a b c'</p>
<p>Grab the exclusive lock &quot;local-lock-file&quot; before running echo with 'a b c'.</p>
<p>(; flock -n 9 || exit 1; # ... commands executed under lock ...; ) 9&gt;/var/lock/mylockfile</p>
<p>The form is convenient inside shell scripts. The mode used to open the file doesn’t matter to <b>flock</b>; using <i>&gt;</i> or <i>&gt;&gt;</i> allows the lockfile to be created if it does not already exist, however, write permission is required. Using <i>&lt;</i> requires that the file already exists but only read permission is required.</p>
<p>[ &quot;${FLOCKER}&quot; != &quot;$0&quot; ] &amp;&amp; exec env FLOCKER=&quot;$0&quot; flock -en &quot;$0&quot; &quot;$0&quot; &quot;$@&quot; || :</p>
<p>This is useful boilerplate code for shell scripts. Put it at the top of the shell script you want to lock and it’ll automatically lock itself on the first run. If the environment variable <b>$FLOCKER</b> is not set to the shell script that is being run, then execute <b>flock</b> and grab an exclusive non-blocking lock (using the script itself as the lock file) before re-execing itself with the right arguments. It also sets the <b>FLOCKER</b> environment variable to the right value so it doesn’t run again.</p>
<p>shell&gt; exec 4&lt;&gt;/var/lock/mylockfile; shell&gt; flock -n 4</p>
<p>This form is convenient for locking a file without spawning a subprocess. The shell opens the lock file for reading and writing as file descriptor 4, then <b>flock</b> is used to lock the descriptor.</p> <h2>AUTHORS</h2>
<p><i>H. Peter Anvin</i> &lt;hpa@zytor.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006 H. Peter Anvin. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-flock/">flock</a></b>(2), <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>flock</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
