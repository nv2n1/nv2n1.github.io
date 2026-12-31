---

title: "twistd3(1)"
name: "twistd3"
section: "1"
letter: "t"
url: "/docs/linux/man/1-twistd3/"
description: "twistd – run Twisted applications (TACs, TAPs)"
---

<p>twistd – run Twisted applications (TACs, TAPs)</p> <h2>SYNOPSIS</h2>
<pre><code>twistd [options]</code></pre><h2>DESCRIPTION</h2>
<p>Read a twisted.application.service.Application out of a file and run it.</p> <h2>OPTIONS</h2>
<p><b>-n</b>, <b>--nodaemon</b> Don't daemonize (stay in foreground).</p>
<dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>No-op for backwards compatibility.</dd> 
<dt><b>-p</b>, <b>--profile</b> <i>&lt;profile output&gt;</i></dt> 
<dd>Run the application under the profiler, dumping results to the specified file.</dd> 
<dt><b>--profiler</b> <i>&lt;profiler name&gt;</i></dt> 
<dd>Specify the profiler to use. Defaults to the 'hotshot' profiler.</dd> 
<dt><b>--savestats</b></dt> 
<dd>Save the Stats object rather than the text output of the profiler.</dd> 
<dt><b>-b</b>, <b>--debug</b></dt> 
<dd>Run the application in the Python Debugger (implies <b>--nodaemon</b> option). Sending a SIGINT or SIGUSR2 signal to the process will drop it into the debugger.</dd> 
<dt><b>-e</b>, <b>--encrypted</b> <i>&lt;file&gt;</i></dt> 
<dd>The specified tap/aos file is encrypted.</dd> 
<dt><b>--euid</b></dt> 
<dd>Set only effective user-id rather than real user-id. This option has no effect unless the server is running as root, in which case it means not to shed all privileges after binding ports, retaining the option to regain privileges in cases such as spawning processes. Use with caution.</dd> 
<dt><b>-o</b>, <b>--no_save</b></dt> 
<dd>Do not save shutdown state.</dd> 
<dt><b>--originalname</b></dt> 
<dd>Behave as though the specified Application has no process name set, and run with the standard process name (the Python binary in most cases).</dd> 
<dt><b>-l</b>, <b>--logfile</b> <i>&lt;logfile&gt;</i></dt> 
<dd>Log to a specified file, - for stdout (default: twistd.log). The log file will be rotated on SIGUSR1.</dd> 
<dt><b>-l</b>, <b>--logger</b> <i>&lt;fully qualified python name&gt;</i></dt> 
<dd>A fully-qualified name to a log observer factory to use for the initial log observer. Takes precedence over --logfile and --syslog.</dd> 
<dt><b>--pidfile</b> <i>&lt;pidfile&gt;</i></dt> 
<dd>Save pid in specified file (default: twistd.pid).</dd> 
<dt><b>--chroot</b> <i>&lt;directory&gt;</i></dt> 
<dd>Chroot to a supplied directory before running (default: don't chroot). Chrooting is done before changing the current directory.</dd> 
<dt><b>-d</b>, <b>--rundir</b> <i>&lt;directory&gt;</i></dt> 
<dd>Change to a supplied directory before running (default: .).</dd> 
<dt><b>-u</b>, <b>--uid</b> <i>&lt;uid&gt;</i></dt> 
<dd>The uid to run as (default: don't change).</dd> 
<dt><b>-g</b>, <b>--gid</b> <i>&lt;gid&gt;</i></dt> 
<dd>The gid to run as (default: don't change).</dd> 
<dt><b>--umask</b> <i>&lt;mask&gt;</i></dt> 
<dd>The (octal) file creation mask to apply. (default: 0077 for daemons, no change otherwise).</dd> 
<dt><b>-r</b>, <b>--reactor</b> <i>&lt;reactor&gt;</i></dt> 
<dd>Choose which reactor to use. See <b>--help-reactors</b> for a list of possibilities.</dd> 
<dt><b>--help-reactors</b></dt> 
<dd>List the names of possibly available reactors.</dd> 
<dt><b>--spew</b></dt> 
<dd>Write an extremely verbose log of everything that happens. Useful for debugging freezes or locks in complex code.</dd> 
<dt><b>-f</b>, <b>--file</b> <i>&lt;tap file&gt;</i></dt> 
<dd>Read the given .tap file (default: twistd.tap).</dd> 
<dt><b>-s</b>, <b>--source</b> <i>&lt;tas file&gt;</i></dt> 
<dd>Load an Application from the given .tas (AOT Python source) file.</dd> 
<dt><b>-y</b>, <b>--python</b> <i>&lt;python file&gt;</i></dt> 
<dd>Use the variable &quot;application&quot; from the given Python file. This option overrides <b>-f</b>. This option implies <b>--no_save</b>.</dd> 
<dt><b>--syslog</b></dt> 
<dd>Log to syslog instead of a file.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b>--prefix</b> <i>&lt;prefix&gt;</i></dt> 
<dd>Use the specified prefix when logging to logfile. Default is &quot;twisted&quot;.</dd>
</dl>
<p>Note that if <b>twistd</b> is run as root, the working directory is <i>not</i> searched for Python modules.</p> <h2>SIGNALS</h2>
<p>A running twistd accepts SIGINT for a clean shutdown and SIGUSR1 to rotate log files.</p> <h2>AUTHOR</h2>
<p>Written by Moshe Zadka, based on twistd's help messages.</p> <h2>REPORTING BUGS</h2>
<p>To report a bug, visit <i>http://twistedmatrix.com/trac/wiki/TwistedDevelopment#DevelopmentProcess</i></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2011 Twisted Matrix Laboratories. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
