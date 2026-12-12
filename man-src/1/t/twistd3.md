---

title: "twistd3(1)"
name: "twistd3"
section: "1"
letter: "t"
url: "/docs/linux/man/1-twistd3/"
description: "twistd – run Twisted applications (TACs, TAPs)"
---

<p> twistd &#8211; run Twisted applications (TACs, TAPs) </p>
<h2>SYNOPSIS</h2>
<p> <code>twistd</code> [options]</p>
<h2>DESCRIPTION</h2>
<p> Read a twisted.application.service.Application out of a file and run it.</p>
<h2>OPTIONS</h2>
<p> <code>-n</code>, <code>--nodaemon</code> Don&#8217;t daemonize (stay in foreground).</p>
<dl>
<dt><code>-q</code>, <code>--quiet</code></dt>
<dd> No-op for backwards compatibility.</dd>
<dt><code>-p</code>, <code>--profile</code> <i>&lt;profile output&gt;</i></dt>
<dd> Run the application under the profiler, dumping results to the specified file.</dd>
<dt><code>--profiler</code> <i>&lt;profiler name&gt;</i></dt>
<dd> Specify the profiler to use. Defaults to the &#8216;hotshot&#8217; profiler.</dd>
<dt><code>--savestats</code></dt>
<dd> Save the Stats object rather than the text output of the profiler.</dd>
<dt><code>-b</code>, <code>--debug</code></dt>
<dd> Run the application in the Python Debugger (implies <code>--nodaemon</code> option). Sending a SIGINT or SIGUSR2 signal to the process will drop it into the debugger.</dd>
<dt><code>-e</code>, <code>--encrypted</code> <i>&lt;file&gt;</i></dt>
<dd> The specified tap/aos file is encrypted.</dd>
<dt><code>--euid</code></dt>
<dd> Set only effective user-id rather than real user-id. This option has no effect unless the server is running as root, in which case it means not to shed all privileges after binding ports, retaining the option to regain privileges in cases such as spawning processes. Use with caution.</dd>
<dt><code>-o</code>, <code>--no_save</code></dt>
<dd> Do not save shutdown state.</dd>
<dt><code>--originalname</code></dt>
<dd> Behave as though the specified Application has no process name set, and run with the standard process name (the Python binary in most cases).</dd>
<dt><code>-l</code>, <code>--logfile</code> <i>&lt;logfile&gt;</i></dt>
<dd> Log to a specified file, &#8211; for stdout (default: twistd.log). The log file will be rotated on SIGUSR1.</dd>
<dt><code>-l</code>, <code>--logger</code> <i>&lt;fully qualified python name&gt;</i></dt>
<dd> A fully-qualified name to a log observer factory to use for the initial log observer. Takes precedence over &#8211;logfile and &#8211;syslog.</dd>
<dt><code>--pidfile</code> <i>&lt;pidfile&gt;</i></dt>
<dd> Save pid in specified file (default: twistd.pid).</dd>
<dt><code>--chroot</code> <i>&lt;directory&gt;</i></dt>
<dd> Chroot to a supplied directory before running (default: don&#8217;t chroot). Chrooting is done before changing the current directory.</dd>
<dt><code>-d</code>, <code>--rundir</code> <i>&lt;directory&gt;</i></dt>
<dd> Change to a supplied directory before running (default: .).</dd>
<dt><code>-u</code>, <code>--uid</code> <i>&lt;uid&gt;</i></dt>
<dd> The uid to run as (default: don&#8217;t change).</dd>
<dt><code>-g</code>, <code>--gid</code> <i>&lt;gid&gt;</i></dt>
<dd> The gid to run as (default: don&#8217;t change).</dd>
<dt><code>--umask</code> <i>&lt;mask&gt;</i></dt>
<dd> The (octal) file creation mask to apply. (default: 0077 for daemons, no change otherwise).</dd>
<dt><code>-r</code>, <code>--reactor</code> <i>&lt;reactor&gt;</i></dt>
<dd> Choose which reactor to use. See <code>--help-reactors</code> for a list of possibilities.</dd>
<dt><code>--help-reactors</code></dt>
<dd> List the names of possibly available reactors.</dd>
<dt><code>--spew</code></dt>
<dd> Write an extremely verbose log of everything that happens. Useful for debugging freezes or locks in complex code.</dd>
<dt><code>-f</code>, <code>--file</code> <i>&lt;tap file&gt;</i></dt>
<dd> Read the given .tap file (default: twistd.tap).</dd>
<dt><code>-s</code>, <code>--source</code> <i>&lt;tas file&gt;</i></dt>
<dd> Load an Application from the given .tas (AOT Python source) file.</dd>
<dt><code>-y</code>, <code>--python</code> <i>&lt;python file&gt;</i></dt>
<dd> Use the variable &quot;application&quot; from the given Python file. This option overrides <code>-f</code>. This option implies <code>--no_save</code>.</dd>
<dt><code>--syslog</code></dt>
<dd> Log to syslog instead of a file.</dd>
<dt><code>--version</code></dt>
<dd> Print version information and exit.</dd>
<dt><code>--prefix</code> <i>&lt;prefix&gt;</i></dt>
<dd> Use the specified prefix when logging to logfile. Default is &quot;twisted&quot;.</dd></dl>
<p> Note that if <code>twistd</code> is run as root, the working directory is <i>not</i> searched for Python modules.</p>
<h2>SIGNALS</h2>
<p> A running twistd accepts SIGINT for a clean shutdown and SIGUSR1 to rotate log files.</p>
<h2>AUTHOR</h2>
<p> Written by Moshe Zadka, based on twistd&#8217;s help messages.</p>
<h2>REPORTING BUGS</h2>
<p> To report a bug, visit <i><a rel="nofollow" href="http://twistedmatrix.com/trac/wiki/TwistedDevelopment#DevelopmentProcess">http://twistedmatrix.com/trac/wiki/TwistedDevelopment#DevelopmentProcess</a></i></p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2001-2011 Twisted Matrix Laboratories.<br/>
 This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. </p>
