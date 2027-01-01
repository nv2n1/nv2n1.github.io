---
title: "trace-cmd-convert(1)"
name: "trace-cmd-convert"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trace-cmd-convert/"
description: "trace-cmd-convert – convert trace files"
---

<p>trace-cmd-convert – convert trace files</p> <h2>SYNOPSIS</h2>
<pre><code>trace-cmd convert [OPTIONS] [output-file]</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1) convert command converts trace file. It reads the input file and copies the data into an output file. The output file may be in different format, depending on the command line arguments. The default output is in version 7 and compressed (if compiled with compression support).</p> <h2>OPTIONS</h2>
<p><b>-i</b> <i>input-file</i></p>
<p>By default, trace-cmd convert will read the file <i>trace.dat</i>. But the <b>-i</b> option open up the given <i>input-file</i> instead.</p>
<p><b>-o</b> <i>out-file</i></p>
<p>The name of the output file, this parameter is mandatory. Note, the output file may also be specified as the last item on the command line.</p>
<p><b>--file-version</b></p>
<p>Desired version of the output file. Supported versions are 6 or 7.</p>
<p><b>--compression</b></p>
<p>Compression of the trace output file, one of these strings can be passed:</p> <pre>'any'  - auto select the best available compression algorithm</pre>  <pre>'none' - do not compress the trace file</pre>  <pre>'name' - the name of the desired compression algorithms. Available algorithms can be listed with
trace-cmd list -c</pre> <p><b>--help</b></p>
<p>Print usage information.</p> <h2>EXAMPLES</h2>
<p># trace-cmd convert --compression any trace_compress.dat</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1), trace-cmd.dat(1)</p> <h2>AUTHOR</h2>
<p><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;, author of <b>trace-cmd</b>. <b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;, author of this man page.</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2021 VMware. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
<dl> 
<dt> 2.</dt> 
<dd>tz.stoyanov@gmail.com</dd>
</dl>
<p>mailto:tz.stoyanov@gmail.com</p>
