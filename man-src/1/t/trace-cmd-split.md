---

title: "trace-cmd-split(1)"
name: "trace-cmd-split"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trace-cmd-split/"
description: "trace-cmd-split – split a trace.dat file into smaller files"
---

<p>trace-cmd-split – split a trace.dat file into smaller files</p> <h2>SYNOPSIS</h2>
<pre><code>trace-cmd split [OPTIONS] [start-time [end-time]]</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1) split is used to break up a trace.dat into small files. The <i>start-time</i> specifies where the new file will start at. Using <i><a href="/docs/linux/man/1-trace-cmd-report/">trace-cmd-report</a>(1)</i> and copying the time stamp given at a particular event, can be used as input for either <i>start-time</i> or <i>end-time</i>. The split will stop creating files when it reaches an event after <i>end-time</i>. If only the end-time is needed, use 0.0 as the start-time.</p>
<p>If start-time is left out, then the split will start at the beginning of the file. If end-time is left out, then split will continue to the end unless it meets one of the requirements specified by the options.</p> <h2>OPTIONS</h2>
<p><b>-i</b> <i>file</i></p>
<p>If this option is not specified, then the split command will look for the file named <i>trace.dat</i>. This options will allow the reading of another file other than <i>trace.dat</i>.</p>
<p><b>-o</b> <i>file</i></p>
<p>By default, the split command will use the input file name as a basis of where to write the split files. The output file will be the input file with an attached '.#\' to the end: trace.dat.1, trace.dat.2, etc.</p> <pre>This option will change the name of the base file used.</pre>  <pre>-o file  will create file.1, file.2, etc.</pre> <p><b>-s</b> <i>seconds</i></p>
<p>This specifies how many seconds should be recorded before the new file should stop.</p>
<p><b>-m</b> <i>milliseconds</i></p>
<p>This specifies how many milliseconds should be recorded before the new file should stop.</p>
<p><b>-u</b> <i>microseconds</i></p>
<p>This specifies how many microseconds should be recorded before the new file should stop.</p>
<p><b>-e</b> <i>events</i></p>
<p>This specifies how many events should be recorded before the new file should stop.</p>
<p><b>-p</b> <i>pages</i></p>
<p>This specifies the number of pages that should be recorded before the new file should stop.</p> <pre>Note: only one of *-p*, *-e*, *-u*, *-m*, *-s* may be specified at a time.</pre>  <pre>If *-p* is specified, then *-c* is automatically set.</pre> <p><b>-r</b></p>
<p>This option causes the break up to repeat until end-time is reached (or end of the input if end-time is not specified).</p> <pre>trace-cmd split -r -e 10000</pre>  <pre>This will break up trace.dat into several smaller files, each with at most
10,000 events in it.</pre> <p><b>-c</b></p>
<p>This option causes the above break up to be per CPU.</p> <pre>trace-cmd split -c -p 10</pre>  <pre>This will create a file that has 10 pages per each CPU from the input.</pre> <p><b>-C</b> <i>cpu</i></p>
<p>This option will split for a single CPU. Only the cpu named will be extracted from the file.</p> <pre>trace-cmd split -C 1</pre>  <pre>This will split out all the events for cpu 1 in the file.</pre> <p><b>--top</b></p>
<p>This allows to keep the top buffer. The top buffer can be renamed using the <i>-b</i> option.</p> <pre>trace-cmd split --top</pre>  <pre>This will keep only the top buffer.</pre>  <pre>trace-cmd split --top -b old_top</pre>  <pre>This will keep only the top buffer and rename it 'old_top'.</pre> <p><b>-B</b> <i>buffer</i></p>
<p>This allows to keep the selected buffer. A buffer can be promoted to the top buffer using the <i>-t</i> option.</p> <pre>trace-cmd split -B timer -B sched</pre>  <pre>This will keep the 'timer' and 'sched' buffers.</pre>  <pre>trace-cmd split -B timer -t -B sched</pre>  <pre>This will keep the 'timer' and 'sched' buffers, with the events
from the 'timer' buffer promoted to the top instance.</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1), <a href="/docs/linux/man/1-trace-cmd-record/">trace-cmd-record</a>(1), <a href="/docs/linux/man/1-trace-cmd-report/">trace-cmd-report</a>(1), <a href="/docs/linux/man/1-trace-cmd-start/">trace-cmd-start</a>(1), <a href="/docs/linux/man/1-trace-cmd-stop/">trace-cmd-stop</a>(1), <a href="/docs/linux/man/1-trace-cmd-extract/">trace-cmd-extract</a>(1), <a href="/docs/linux/man/1-trace-cmd-reset/">trace-cmd-reset</a>(1), <a href="/docs/linux/man/1-trace-cmd-list/">trace-cmd-list</a>(1), <a href="/docs/linux/man/1-trace-cmd-listen/">trace-cmd-listen</a>(1)</p> <h2>AUTHOR</h2>
<p>Written by Steven Rostedt, &lt;<b>rostedt@goodmis.org</b>[1]&gt;</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2010 Red Hat, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
