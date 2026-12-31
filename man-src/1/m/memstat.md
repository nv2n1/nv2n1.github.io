---

title: "memstat(1)"
name: "memstat"
section: "1"
letter: "m"
url: "/docs/linux/man/1-memstat/"
description: "memstat – Identify what's using up virtual memory."
---

<p>memstat – Identify what's using up virtual memory.</p> <h2>SYNOPSIS</h2>
<pre><code>memstat [-n][-v][-w][-p PID]</code></pre><h2>DESCRIPTION</h2>
<p><b>memstat</b> lists all accessible processes, executables, and shared libraries that are using up virtual memory. To get a complete list <b>memstat</b> has to be run as root to be able to access the data of all running processes.</p>
<p>First, the processes are listed. An amount of memory is shown along with a process ID and the name of the executable which the process is running. The amount of memory shown does not include shared memory: it only includes memory which is private to that process. So, if a process is using a shared library like libc, the memory used to hold that library is not included. The memory used to hold the executable's text-segment is also not included, since that too is shareable.</p>
<p>After the processes, the shared objects are listed. The amount of memory is shown along with the filename of the shared object, followed by a list of the processes using the shared object. The memory is listed as the total amount of memory allocated to this object throughout the whole namespace. In brackets also the amount that is really shared is listed.</p>
<p>Finally, a grand total is shown. Note that this program shows the amount of <b>virtual</b> (not real) memory used by the various items.</p>
<p><b>memstat</b> gets its input from the /proc filesystem. This must be compiled into your kernel and mounted for <b>memstat</b> to work. The pathnames shown next to the shared objects are also read from /proc filesystem if this information is available. If not, <b>memstat</b> scans the disk to translate inode information to filesnames. For this <b>memstat</b> uses a configuration file, <b>/etc/memstat.conf</b>, to determine which directories to scan. This file should include all the major bin and lib directories in your system, as well as the /dev directory. These directories are scanned recursively, so that files stored in subdirectories are seen by <b>memstat</b> as well. Note that this traversal of directory trees significantly increases run time. Executables or shared objects not found will be listed as ``[dev]:&lt;inode&gt;''.</p>
 <h3>Options</h3>
<p>The <b>-n</b> switch causes inode information to be printed as-is, if no file information was given and to not traverse the configured directory trees.</p>
<p>The <b>-v</b> switch prints version information and exits.</p>
<p>The <b>-w</b> switch causes a wide printout: lines are not truncated at 80 columns.</p>
<p>The <b>-p</b> switch causes <b>memstat</b> to only print data gathered from looking at the process with the given PID.</p> <h2>NOTES</h2>
<p>These reports are intended to help identify programs that are using an excessive amount of memory, and to reduce overall memory waste.</p> <h2>FILES</h2>
<pre>/etc/memstat.conf
/proc/*/maps</pre>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ps/">ps</a>(1), <a href="/docs/linux/man/1-top/">top</a>(1), <a href="/docs/linux/man/1-free/">free</a>(1), <a href="/docs/linux/man/8-vmstat/">vmstat</a>(8), <a href="/docs/linux/man/8-lsof/">lsof</a>(8), /usr/share/doc/memstat/memstat-tutorial.txt.gz</p> <h2>BUGS</h2>
<p><b>memstat</b> ignores all devices that just map main memory, though this may cause <b>memstat</b> to ignore some memory usage.</p>
<p>Memory used by the kernel itself is not listed.</p> <h2>AUTHOR</h2>
<p>Originally written by Joshua Yelon &lt;jyelon@uiuc.edu&gt; and patched by Bernd Eckenfels &lt;ecki@debian.org&gt;. Taken over and rewritten by Michael Meskes &lt;meskes@debian.org&gt;.</p>
