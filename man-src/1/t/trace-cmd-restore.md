---

title: "trace-cmd-restore(1)"
name: "trace-cmd-restore"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trace-cmd-restore/"
description: "trace-cmd-restore – restore a failed trace record"
---

<p>trace-cmd-restore – restore a failed trace record</p> <h2>SYNOPSIS</h2>
<pre><code>trace-cmd restore [OPTIONS] [command] cpu-file [cpu-file ...]</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1) restore command will restore a crashed <a href="/docs/linux/man/1-trace-cmd-record/">trace-cmd-record</a>(1) file. If for some reason a trace-cmd record fails, it will leave a the per-cpu data files and not create the final trace.dat file. The trace-cmd restore will append the files to create a working trace.dat file that can be read with <a href="/docs/linux/man/1-trace-cmd-report/">trace-cmd-report</a>(1).</p>
<p>When trace-cmd record runs, it spawns off a process per CPU and writes to a per cpu file usually called <i>trace.dat.cpuX</i>, where X represents the CPU number that it is tracing. If the -o option was used in the trace-cmd record, then the CPU data files will have that name instead of the <i>trace.dat</i> name. If a unexpected crash occurs before the tracing is finished, then the per CPU files will still exist but there will not be any trace.dat file to read from. trace-cmd restore will allow you to create a trace.dat file with the existing data files.</p> <h2>OPTIONS</h2>
<p><b>-c</b></p>
<p>Create a partial trace.dat file from the machine, to be used with a full trace-cmd restore at another time. This option is useful for embedded devices. If a server contains the cpu files of a crashed trace-cmd record (or trace-cmd listen), trace-cmd restore can be executed on the embedded device with the -c option to get all the stored information of that embedded device. Then the file created could be copied to the server to run the trace-cmd restore there with the cpu files.</p> <pre>If *-o* is not specified, then the file created will be called
'trace-partial.dat'. This is because the file is not a full version
of something that trace-cmd-report(1) could use.</pre> <p><b>-t</b> tracing_dir</p>
<p>Used with <b>-c</b>, it overrides the location to read the events from. By default, tracing information is read from the debugfs/tracing directory. <b>-t</b> will use that location instead. This can be useful if the trace.dat file to create is from another machine. Just tar -cvf events.tar debugfs/tracing and copy and untar that file locally, and use that directory instead.</p>
<p><b>-k</b> kallsyms</p>
<p>Used with <b>-c</b>, it overrides where to read the kallsyms file from. By default, /proc/kallsyms is used. <b>-k</b> will override the file to read the kallsyms from. This can be useful if the trace.dat file to create is from another machine. Just copy the /proc/kallsyms file locally, and use <b>-k</b> to point to that file.</p>
<p><b>-o</b> output'</p>
<p>By default, trace-cmd restore will create a <i>trace.dat</i> file (or <i>trace-partial.dat</i> if <b>-c</b> is specified). You can specify a different file to write to with the <b>-o</b> option.</p>
<p><b>-i</b> input</p>
<p>By default, trace-cmd restore will read the information of the current system to create the initial data stored in the <i>trace.dat</i> file. If the crash was on another machine, then that machine should have the trace-cmd restore run with the <b>-c</b> option to create the trace.dat partial file. Then that file can be copied to the current machine where trace-cmd restore will use <b>-i</b> to load that file instead of reading from the current system.</p> <h2>EXAMPLES</h2>
<p>If a crash happened on another box, you could run:</p>
 <pre>$ trace-cmd restore -c -o box-partial.dat</pre> <p>Then on the server that has the cpu files:</p>
 <pre>$ trace-cmd restore -i box-partial.dat trace.dat.cpu0 trace.dat.cpu1</pre> <p>This would create a trace.dat file for the embedded box.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1), <a href="/docs/linux/man/1-trace-cmd-record/">trace-cmd-record</a>(1), <a href="/docs/linux/man/1-trace-cmd-report/">trace-cmd-report</a>(1), <a href="/docs/linux/man/1-trace-cmd-start/">trace-cmd-start</a>(1), <a href="/docs/linux/man/1-trace-cmd-stop/">trace-cmd-stop</a>(1), <a href="/docs/linux/man/1-trace-cmd-extract/">trace-cmd-extract</a>(1), <a href="/docs/linux/man/1-trace-cmd-reset/">trace-cmd-reset</a>(1), <a href="/docs/linux/man/1-trace-cmd-split/">trace-cmd-split</a>(1), <a href="/docs/linux/man/1-trace-cmd-list/">trace-cmd-list</a>(1), <a href="/docs/linux/man/1-trace-cmd-listen/">trace-cmd-listen</a>(1)</p> <h2>AUTHOR</h2>
<p>Written by Steven Rostedt, &lt;<b>rostedt@goodmis.org</b>[1]&gt;</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2010 Red Hat, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
