---

title: "killall(1)"
name: "killall"
section: "1"
letter: "k"
url: "/docs/linux/man/1-killall/"
description: "killall – kill processes by name"
---

<p>killall – kill processes by name</p> <h2>SYNOPSIS</h2>
<pre><code>killall [-Z, --context pattern]
    [-e, --exact]
    [-g, --process-group]
    [-i, --interactive] [-n, --ns
    PID] [-o, --older-than TIME]
    [-q, --quiet] [-r, --regexp]
    [-s, --signal
    SIGNAL, -SIGNAL]
    [-u, --user user]
    [-v, --verbose] [-w, --wait]
    [-y, --younger-than TIME]
    [-I, --ignore-case]
    [-V, --version] [--] name ...
  
  killall -l, --list
  
  killall -V, --version</code></pre><h2>DESCRIPTION</h2>
<p><b>killall</b> sends a signal to all processes running any of the specified commands. If no signal name is specified, SIGTERM is sent.</p>
<p>Signals can be specified either by name (e.g. <b>-HUP</b> or <b>-SIGHUP</b>) or by number (e.g. <b>-1</b>) or by option <b>-s</b>.</p>
<p>If the command name is not regular expression (option <b>-r</b>) and contains a slash (<b>/</b>), processes executing that particular file will be selected for killing, independent of their name.</p>
<p><b>killall</b> returns a zero return code if at least one process has been killed for each listed command, or no commands were listed and at least one process matched the <b>-u</b> and <b>-Z</b> search criteria. <b>killall</b> returns non-zero otherwise.</p>
<p>A <b>killall</b> process never kills itself (but may kill other <b>killall</b> processes).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b>, <b>--exact</b></dt> 
<dd>Require an exact match for very long names. If a command name is longer than 15 characters, the full name may be unavailable (i.e. it is swapped out). In this case, <b>killall</b> will kill everything that matches within the first 15 characters. With <b>-e</b>, such entries are skipped. <b>killall</b> prints a message for each skipped entry if <b>-v</b> is specified in addition to <b>-e</b>.</dd> 
<dt><b>-I</b>, <b>--ignore-case</b></dt> 
<dd>Do case insensitive process name match.</dd> 
<dt><b>-g</b>, <b>--process-group</b></dt> 
<dd>Kill the process group to which the process belongs. The kill signal is only sent once per group, even if multiple processes belonging to the same process group were found.</dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Interactively ask for confirmation before killing.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>List all known signal names.</dd> 
<dt><b>-n</b>, <b>--ns</b></dt> 
<dd>Match against the PID namespace of the given PID. The default is to match against all namespaces.</dd> 
<dt><b>-o</b>, <b>--older-than</b></dt> 
<dd>Match only processes that are older (started before) the time specified. The time is specified as a float then a unit. The units are s,m,h,d,w,M,y for seconds, minutes, hours, days, weeks, months and years respectively.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not complain if no processes were killed.</dd> 
<dt><b>-r</b>, <b>--regexp</b></dt> 
<dd>Interpret process name pattern as a POSIX extended regular expression, per <b><a href="/docs/linux/man/3-regex/">regex</a></b>(3).</dd> 
<dt><b>-s</b>, <b>--signal</b>, <b>-</b><i>SIGNAL</i><b></b></dt> 
<dd>Send this signal instead of SIGTERM.</dd> 
<dt><b>-u</b>, <b>--user</b></dt> 
<dd>Kill only processes the specified user owns. Command names are optional.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Report if the signal was successfully sent.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-w</b>, <b>--wait</b></dt> 
<dd>Wait for all killed processes to die. <b>killall</b> checks once per second if any of the killed processes still exist and only returns if none are left. Note that <b>killall</b> may wait forever if the signal was ignored, had no effect, or if the process stays in zombie state.</dd> 
<dt><b>-y</b>, <b>--younger-than</b></dt> 
<dd>Match only processes that are younger (started after) the time specified. The time is specified as a float then a unit. The units are s,m,h,d,w,M,y for seconds, minutes, hours, days, weeks, Months and years respectively.</dd> 
<dt><b>-Z</b>, <b>--context</b></dt> 
<dd>Specify security context: kill only processes having security context that match with given extended regular expression pattern. Must precede other arguments on the command line. Command names are optional.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/proc</dt> 
<dd>location of the proc file system</dd>
</dl> <h2>KNOWN BUGS</h2>
<p>Killing by file only works for executables that are kept open during execution, i.e. impure executables can't be killed this way.</p>
<p>Be warned that typing <b>killall</b> <i>name</i> may not have the desired effect on non-Linux systems, especially when done by a privileged user.</p>
<p><b>killall -w</b> doesn't detect if a process disappears and is replaced by a new process with the same PID between scans.</p>
<p>If processes change their name, <b>killall</b> may not be able to match them correctly.</p>
<p><b>killall</b> has a limit of names that can be specified on the command line. This figure is the size of an unsigned long integer multiplied by 8. For most 32 bit systems the limit is 32 and similarly for a 64 bit system the limit is usually 64.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kill/">kill</a></b>(1), <b><a href="/docs/linux/man/1-fuser/">fuser</a></b>(1), <b><a href="/docs/linux/man/1-pgrep/">pgrep</a></b>(1), <b><a href="/docs/linux/man/1-pidof/">pidof</a></b>(1), <b><a href="/docs/linux/man/1-pkill/">pkill</a></b>(1), <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1), <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/3-regex/">regex</a></b>(3).</p>
