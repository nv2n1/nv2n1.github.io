---

title: "peekfd(1)"
name: "peekfd"
section: "1"
letter: "p"
url: "/docs/linux/man/1-peekfd/"
description: "peekfd – peek at file descriptors of running processes"
---

<p>peekfd – peek at file descriptors of running processes</p> <h2>SYNOPSIS</h2>
<pre><code>peekfd [-8,--eight-bit-clean]
    [-n,--no-headers] [-c,--follow]
    [-d,--duplicates-removed] [-V,--version]
    [-h,--help] pid [fd] [fd] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>peekfd</b> attaches to a running process and intercepts all reads and writes to file descriptors. You can specify the desired file descriptor numbers or dump all of them.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-8</dt> 
<dd>Do no post-processing on the bytes being read or written.</dd> 
<dt>-n</dt> 
<dd>Do not display headers indicating the source of the bytes dumped.</dd> 
<dt>-c</dt> 
<dd>Also dump the requested file descriptor activity in any new child processes that are created.</dd> 
<dt>-d</dt> 
<dd>Remove duplicate read/writes from the output. If you're looking at a tty with echo, you might want this.</dd> 
<dt>-v</dt> 
<dd>Display a version string.</dd> 
<dt>-h</dt> 
<dd>Display a help message.</dd>
</dl> <h2>FILES</h2>
<p><b>/proc/</b><i>*</i><b>/fd</b></p>
<p>Not used but useful for the user to look at to get good file descriptor numbers.</p> <h2>ENVIRONMENT</h2>
<p>None.</p> <h2>DIAGNOSTICS</h2>
<p>The following diagnostics may be issued on stderr:</p>
<dl> 
<dt><b>Error attaching to pid </b><i>&lt;PID&gt;</i></dt> 
<dd>An unknown error occurred while attempted to attach to a process, you may need to be root.</dd>
</dl> <h2>BUGS</h2>
<p>Probably lots. Don't be surprised if the process you are monitoring dies.</p> <h2>AUTHOR</h2>
<p><a href="mailto:trent.waddington@gmail.com">Trent Waddington</a></p> <h2>SEE ALSO</h2>
<p><b>ttysnoop</b>(8)</p>
