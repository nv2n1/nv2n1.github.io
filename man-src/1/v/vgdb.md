---

title: "vgdb(1)"
name: "vgdb"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vgdb/"
description: "vgdb – intermediary between Valgrind and GDB or a shell"
---

<p>vgdb – intermediary between Valgrind and GDB or a shell</p> <h2>SYNOPSIS</h2>
<pre><code>vgdb [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>vgdb</b> (&quot;Valgrind to GDB&quot;) is used as an intermediary between Valgrind and GDB or a shell. It has three usage modes:</p>

<p>1.As a standalone utility, it is used from a shell command line to send monitor commands to a process running under Valgrind. For this usage, the vgdb OPTION(s) must be followed by the monitor command to send. To send more than one command, separate them with the <b>-c</b> option.</p>

<p>2.In combination with GDB &quot;target remote |&quot; command, it is used as the relay application between GDB and the Valgrind gdbserver. For this usage, only OPTION(s) can be given, but no COMMAND can be given.</p>

<p>3.In the <b>--multi</b> mode, vgdb uses the extended remote protocol to communicate with GDB. This allows you to view output from both valgrind and GDB in the GDB session. This is accomplished via the &quot;target extended-remote | vgdb --multi&quot;. In this mode you no longer need to start valgrind yourself. vgdb will start up valgrind when gdb tells it to run a new program. For this usage, the vgdb OPTIONS(s) can also include <b>--valgrind</b> and <b>--vargs</b> to describe how valgrind should be started.</p> <h2>OPTIONS</h2>
<p><b>--pid=&lt;number&gt;</b></p>
<p>Specifies the PID of the process to which vgdb must connect to. This option is useful in case more than one Valgrind gdbserver can be connected to. If the <b>--pid</b> argument is not given and multiple Valgrind gdbserver processes are running, vgdb will report the list of such processes and then exit.</p>
<p><b>--vgdb-prefix</b></p>
<p>Must be given to both Valgrind and vgdb if you want to change the default prefix for the FIFOs (named pipes) used for communication between the Valgrind gdbserver and vgdb.</p>
<p><b>--wait=&lt;number&gt;</b></p>
<p>Instructs vgdb to search for available Valgrind gdbservers for the specified number of seconds. This makes it possible start a vgdb process before starting the Valgrind gdbserver with which you intend the vgdb to communicate. This option is useful when used in conjunction with a <b>--vgdb-prefix</b> that is unique to the process you want to wait for. Also, if you use the <b>--wait</b> argument in the GDB &quot;target remote&quot; command, you must set the GDB remotetimeout to a value bigger than the --wait argument value. See option <b>--max-invoke-ms</b> (just below) for an example of setting the remotetimeout value.</p>
<p><b>--max-invoke-ms=&lt;number&gt;</b></p>
<p>Gives the number of milliseconds after which vgdb will force the invocation of gdbserver embedded in Valgrind. The default value is 100 milliseconds. A value of 0 disables forced invocation. The forced invocation is used when vgdb is connected to a Valgrind gdbserver, and the Valgrind process has all its threads blocked in a system call.</p><p>If you specify a large value, you might need to increase the GDB &quot;remotetimeout&quot; value from its default value of 2 seconds. You should ensure that the timeout (in seconds) is bigger than the <b>--max-invoke-ms</b> value. For example, for <b>--max-invoke-ms=5000</b>, the following GDB command is suitable:</p>
 <pre>    (gdb) set remotetimeout 6
    </pre>  <p><b>--cmd-time-out=&lt;number&gt;</b></p>
<p>Instructs a standalone vgdb to exit if the Valgrind gdbserver it is connected to does not process a command in the specified number of seconds. The default value is to never time out.</p>
<p><b>--port=&lt;portnr&gt;</b></p>
<p>Instructs vgdb to use tcp/ip and listen for GDB on the specified port nr rather than to use a pipe to communicate with GDB. Using tcp/ip allows one to have GDB running on one computer and debugging a Valgrind process running on another target computer. Example:</p> <pre># On the target computer, start your program under valgrind using
valgrind --vgdb-error=0 prog
# and then in another shell, run:
vgdb --port=1234</pre> <p>On the computer which hosts GDB, execute the command:</p>
 <pre>gdb prog
(gdb) target remote targetip:1234</pre> <p>where targetip is the ip address or hostname of the target computer.</p> <p><b>--vgdb-multi</b></p>
<p>Makes vgdb start in extended-remote mode and to wait for gdb to tell us what to run.</p>
<p><b>--valgrind</b></p>
<p>The path to valgrind to use, in extended-remote mode. If not specified, the system valgrind will be launched.</p>
<p><b>--vargs</b></p>
<p>Options to run valgrind with, in extended-remote mode. For example <b>-q</b>. Everything following <b>--vargs</b> will be provided as arguments to valgrind as is. This is only for supplying valgrind options. The program executable and its arguments are specified separately by GDB and should NOT be included here.</p>
<p><b>-c</b></p>
<p>To give more than one command to a standalone vgdb, separate the commands by an option <b>-c</b>. Example:</p> <pre>vgdb v.set log_output -c leak_check any</pre> <p><b>-l</b></p>
<p>Instructs a standalone vgdb to report the list of the Valgrind gdbserver processes running and then exit.</p>
<p><b>-T</b></p>
<p>Instructs vgdb to add timestamps to vgdb information messages.</p>
<p><b>-D</b></p>
<p>Instructs a standalone vgdb to show the state of the shared memory used by the Valgrind gdbserver. vgdb will exit after having shown the Valgrind gdbserver shared memory state.</p>
<p><b>-d</b></p>
<p>Instructs vgdb to produce debugging output. Give multiple <b>-d</b> args to increase the verbosity. When giving <b>-d</b> to a relay vgdb, you better redirect the standard error (stderr) of vgdb to a file to avoid interaction between GDB and vgdb debugging output.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-valgrind/">valgrind</a>(1), $INSTALL/share/doc/valgrind/html/index.html or http://www.valgrind.org/docs/manual/index.html,</p>
<p><b>Debugging your program using Valgrind's gdbserver and GDB</b>[1] <b>vgdb</b>[2], <b>Valgrind monitor commands</b>[3].</p> <h2>AUTHOR</h2>
<p>Philippe Waroquiers.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Debugging your program using Valgrind's gdbserver and GDB</dd>
</dl>
<p>http://www.valgrind.org/docs/manual/manual-core-adv.html#manual-core-adv.gdbserver</p>
<dl> 
<dt> 2.</dt> 
<dd>vgdb</dd>
</dl>
<p>http://www.valgrind.org/docs/manual/manual-core-adv.html#manual-core-adv.vgdb</p>
<dl> 
<dt> 3.</dt> 
<dd>Valgrind monitor commands</dd>
</dl>
<p>http://www.valgrind.org/docs/manual/manual-core-adv.html#manual-core-adv.valgrind-monitor-commands</p>
