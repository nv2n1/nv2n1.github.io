---
title: "tracecmd_get_guest_cpumap(3)"
name: "tracecmd_get_guest_cpumap"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracecmd_get_guest_cpumap/"
description: "tracecmd_get_traceid, tracecmd_get_guest_cpumap – Manage trace session with multiple trace peers, recorded in multiple trace files."
---

<p>tracecmd_get_traceid, tracecmd_get_guest_cpumap – Manage trace session with multiple trace peers, recorded in multiple trace files.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;trace-cmd.h&gt;
unsigned long long tracecmd_get_traceid(struct tracecmd_input *handle);
int tracecmd_get_guest_cpumap(struct tracecmd_input *handle, unsigned long long trace_id, const char **name, int *vcpu_count, const int **cpu_pid);</code></pre><h2>DESCRIPTION</h2>
<p>This set of APIs can be used to manage a trace session with multiple trace peers, for example, tracing both a host and one or more guest virtual machines. The trace data of each peer from the session is recorded in separate trace files. Information about peers from the session is stored in the metadata of each trace file. These APIs use that information to extract and synchronize the trace data.</p>
<p>The <b>tracecmd_get_traceid()</b> function returns the trace ID stored in the trace file metadata associated with <i>handle</i>. Each peer from a trace session has an ID unique for that peer and that trace session only. This ID is used to match multiple trace files recorded in a same trace session.</p>
<p>The <b>tracecmd_get_guest_cpumap()</b> function gets the mapping of guest virtual CPUs (VCPU) to the host process that represents those VCPUs and is stored in the metadata of the trace file associated with <i>handle</i>. This information is gathered during a host-guest trace session and is stored in the host trace file. The <i>trace_id</i> parameter is the trace ID of the guest in this particular trace session. If a guest with that ID was part of that session, its VCPU to host process mapping is in the host trace file and the information is returned in <i>name</i>, <i>vcpu_count</i> and <i>cpu_pid</i> parameters. The <i>name</i> parameter contains the name of the guest, the <i>vcpu_count</i> contains the count of VCPUs of that guest and the <i>cpu_pid</i> array contains the VCPU to host process mapping. The array is of size <i>vcpu_count</i> where the index is VCPU and the value is the process ID (PID) of the host process, running that VCPU. The <i>name</i>, <i>vcpu_count</i> and <i>cpu_pid</i> values must <b>not</b> be freed.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracecmd_get_traceid()</b> function returns a 64 bit trace ID.</p>
<p>The <b>tracecmd_get_guest_cpumap()</b> function returns -1 in case of an error or 0 otherwise. If 0 is returned, then the <i>name</i>, <i>vcpu_count</i> and <i>cpu_pid</i> parameters contain the requested information.</p> <h2>EXAMPLE</h2> <pre>#include &lt;trace-cmd.h&gt;
...
struct tracecmd_input *host = tracecmd_open(&quot;trace.dat&quot;);
        if (!host) {
                /* Failed to open host trace file */
        }
struct tracecmd_input *guest1 = tracecmd_open_head(&quot;trace-Guest1.dat&quot;);
        if (!guest1) {
                /* Failed to open guest1 trace file */
        }
struct tracecmd_input *guest2 = tracecmd_open_head(&quot;trace-Guest2.dat&quot;);
        if (!guest2) {
                /* Failed to open guest2 trace file */
        }
unsigned long long guest_id_1 = tracecmd_get_traceid(guest1);
unsigned long long guest_id_2 = tracecmd_get_traceid(guest2);
int *cpu_pid_1, *cpu_pid_2;
int vcount_1, vcount_2;
char *name_1, *name_2;
        if (!tracecmd_get_guest_cpumap(host, guest_id_1, &amp;name_1, &amp;vcount_1, &amp;cpu_pid_1)) {
                /* The Host and a guest1 with name_1 are part of the same trace session.
                 * Got guest1 VCPU to host PID mapping.
                 */
        }
        if (!tracecmd_get_guest_cpumap(host, guest_id_2, &amp;name_2, &amp;vcount_2, &amp;cpu_pid_2)) {
                /* The Host and a guest2 with name_2 are part of the same trace session.
                 * Got guest2 VCPU to host PID mapping.
                 */
        }
...
        tracecmd_close(guest1);
        tracecmd_close(guest2);
        tracecmd_close(handle);</pre> <h2>FILES</h2> <pre><b>trace-cmd.h</b>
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
