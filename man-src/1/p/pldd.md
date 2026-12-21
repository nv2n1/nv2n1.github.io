---

title: "pldd(1)"
name: "pldd"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pldd/"
description: "pldd – display dynamic shared objects linked into a process"
---

<p>pldd – display dynamic shared objects linked into a process</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pldd</code></td> <td><i>pid</i></td> </tr>
</table><table> <tr> <td><code>pldd</code></td> <td><i>option</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <b>pldd</b> command displays a list of the dynamic shared objects (DSOs) that are linked into the process with the specified process ID (PID). The list includes the libraries that have been dynamically loaded using <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
 
<dt><b>-?</b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b>--usage</b></dt> 
<dd>Display a short usage message and exit.</dd> 
<dt><b>--version</b></dt> 
 
<dt><b>-V</b></dt> 
<dd>Display program version information and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, <b>pldd</b> exits with the status 0. If the specified process does not exist, the user does not have permission to access its dynamic shared object list, or no command-line arguments are supplied, <b>pldd</b> exists with a status of 1. If given an invalid option, it exits with the status 64.</p> <h2>VERSIONS</h2>
<p>Some other systems have a similar command.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>glibc 2.15.</p> <h2>NOTES</h2>
<p>The command</p>

<pre>lsof -p PID
</pre><p>also shows output that includes the dynamic shared objects that are linked into a process.</p>
<p>The <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1) <i>info shared</i> command also shows the shared libraries being used by a process, so that one can obtain similar output to <b>pldd</b> using a command such as the following (to monitor the process with the specified <i>pid</i>):</p>

<pre>$<b> gdb -ex &quot;set confirm off&quot; \</b>
<b>      -ex &quot;set height 0&quot; \</b>
<b>      -ex &quot;info shared&quot; \</b>
<b>      -ex &quot;quit&quot; \</b>
<b>      -p $pid \</b>
<b>| grep '^0x.*0x'</b>;
</pre><h2>BUGS</h2>
<p>From glibc 2.19 to glibc 2.29, <b>pldd</b> was broken: it just hung when executed. This problem was fixed in glibc 2.30, and the fix has been backported to earlier glibc versions in some distributions.</p> <h2>EXAMPLES</h2>
<pre>$<b> echo $$</b>;               # Display PID of shell
1143
$<b> pldd $$</b>;               # Display DSOs linked into the shell
1143:   /usr/bin/bash
linux-vdso.so.1
/lib64/libtinfo.so.5
/lib64/libdl.so.2
/lib64/libc.so.6
/lib64/ld-linux-x86-64.so.2
/lib64/libnss_files.so.2
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ldd/">ldd</a></b>(1), <b>lsof</b>(1), <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3), <b>ld.so</b>(8)</p>
