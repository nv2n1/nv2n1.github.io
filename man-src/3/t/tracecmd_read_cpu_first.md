---
title: "tracecmd_read_cpu_first(3)"
name: "tracecmd_read_cpu_first"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracecmd_read_cpu_first/"
description: "tracecmd_read_cpu_first, tracecmd_read_data, tracecmd_read_at, tracecmd_free_record, tracecmd_get_tep – Read recorded events from a trace file."
---

<p>tracecmd_read_cpu_first, tracecmd_read_data, tracecmd_read_at, tracecmd_free_record, tracecmd_get_tep – Read recorded events from a trace file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;trace-cmd.h&gt;
struct tep_record *tracecmd_read_cpu_first(struct tracecmd_input *handle, int cpu);
struct tep_record *tracecmd_read_data(struct tracecmd_input *handle, int cpu);
struct tep_record *tracecmd_read_at(struct tracecmd_input *handle, unsigned long long offset, int *cpu);
void tracecmd_free_record(struct tep_record *record);
struct tep_handle *tracecmd_get_tep(struct tracecmd_input *handle);</code></pre><h2>DESCRIPTION</h2>
<p>This set of APIs can be used to read tracing data from a trace file opened with <b>tracecmd_open()(3)</b>, <b>tracecmd_open_fd()(3)</b> or <b>tracecmd_open_head()(3)</b>.</p>
<p>The <b>tracecmd_read_cpu_first()</b> function reads the first trace record for a given <i>cpu</i> from a trace file associated with <i>handle</i>. The returned record must be freed with <b>tracecmd_free_record()</b>.</p>
<p>The <b>tracecmd_read_data()</b> function reads the next trace record for a given <i>cpu</i> from a trace file associated with <i>handle</i> and increments the read location pointer, so that the next call to <b>tracecmd_read_data()</b> will not read the same record again. The returned record must be freed with <b>tracecmd_free_record()</b>.</p>
<p>The <b>tracecmd_read_at()</b> function reads a trace record from a specific <i>offset</i> within the file associated with <i>handle</i>. The CPU on which the recorded event occurred is stored in the <i>cpu</i>. The function does not change the current read location pointer. The returned record must be freed with <b>tracecmd_free_record()</b>.</p>
<p>The <b>tracecmd_free_record()</b> function frees a <i>record</i> returned by any of the <i>tracecmd_read_</i> APIs.</p>
<p>The <b>tracecmd_get_tep()</b> function returns a tep context for a given <i>handle</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracecmd_read_cpu_first()</b>, <b>tracecmd_read_data()</b> and <b>tracecmd_read_at()</b> functions return a pointer to struct tep_record or NULL in case of an error.The returned record must be freed with <b>tracecmd_free_record()</b>.</p>
<p>The <b>tracecmd_get_tep()</b> function returns a pointer to tep context or NULL if there is no tep context for the given <i>handle</i>. The returned tep pointer must <b>not</b> be freed.</p> <h2>EXAMPLE</h2> <pre>#include &lt;trace-cmd.h&gt;
...
struct tracecmd_input *handle = tracecmd_open(&quot;trace.dat&quot;);
        if (!handle) {
                /* Failed to open trace.dat file */
        }
...
unsigned long long offset = 0;
struct tep_record *rec;
int cpu = 0;
        rec = tracecmd_read_cpu_first(handle, cpu);
        while (rec) {
                ...
                if ( /* some interesting record noticed */) {
                        /* store the offset of the interesting record */
                        offset = rec-&gt;offset;
                }
                ...
                tracecmd_free_record(rec);
                rec = tracecmd_read_data(handle, cpu);
        }
        ...
        if (offset) {
                rec = tracecmd_read_at(handle, offset, &amp;cpu);
                if (rec) {
                        /* Got record at offset on cpu */
                        ...
                        tracecmd_free_record(rec);
                }
        }
...
        tracecmd_close(hadle);</pre> <h2>FILES</h2> <pre><b>trace-cmd.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracecmd</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b>libtracefs(3)</b>, <b>libtraceevent(3)</b>, <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1)</b> <b><a href="/docs/linux/man/5-trace-cmd-dat/">trace-cmd.dat</a>(5)</b></p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[3]&gt;</p> <h2>LICENSE</h2>
<p>libtracecmd is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2020 VMware, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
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
<dl> 
<dt> 3.</dt> 
<dd>linux-trace-devel@vger.kernel.org</dd>
</dl>
<p>mailto:linux-trace-devel@vger.kernel.org</p>
