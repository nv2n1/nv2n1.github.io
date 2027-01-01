---
title: "tracecmd_map_find_by_host_pid(3)"
name: "tracecmd_map_find_by_host_pid"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracecmd_map_find_by_host_pid/"
description: "tracecmd_map_vcpus, tracecmd_get_cpu_map, tracecmd_map_find_by_host_pid, tracecmd_map_get_host_pid, tracecmd_map_get_guest, tracecmd_map_set_private, tracecmd_map_get_private – Mapping host and guest data"
---

<p>tracecmd_map_vcpus, tracecmd_get_cpu_map, tracecmd_map_find_by_host_pid, tracecmd_map_get_host_pid, tracecmd_map_get_guest, tracecmd_map_set_private, tracecmd_map_get_private – Mapping host and guest data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;trace-cmd.h&gt;
int tracecmd_map_vcpus(struct tracecmd_input **handles, int nr_handles);
struct tracecmd_cpu_map *tracecmd_get_cpu_map(struct tracecmd_input *handle, int cpu);
struct tracecmd_cpu_map *tracecmd_map_find_by_host_pid(struct tracecmd_input *handle,
                                                      int host_pid);
int tracecmd_map_get_host_pid(struct tracecmd_cpu_map *map);
struct tracecmd_input *tracecmd_map_get_guest(struct tracecmd_cpu_map *map);
void tracecmd_map_set_private(struct tracecmd_cpu_map *map, void *priv);
void *tracecmd_map_get_private(struct tracecmd_cpu_map *map);</code></pre><h2>DESCRIPTION</h2>
<p>This set of APIs is used to map host and guest trace files for to facilitate further tracing analysis.</p>
<p>The <b>tracecmd_map_vcpus()</b> takes an array of <i>handles</i> where each item in that array was created by one of the <b>tracecmd_open(3)</b> functions, and the number of handles as <i>nr_handles</i>. The first handle in the array of <i>handles</i> is expected to be the descriptor for the host tracing file, and the rest are guest trace files that run on the host, and were created by the <b>trace-cmd <a href="/docs/linux/man/1-record/">record</a>(1)</b> and <b>trace-cmd agent(1)</b> interactions. It returns the number of guests found in <i>handles</i> that were associated with the host, or negative on error.</p>
<p>The <b>tracecmd_get_cpu_map()</b> returns a descriptor for a given CPU for a handle. If the <i>handle</i> was a guest defined from <b>tracecmd_map_vcpus()</b> then the mapping created from that function that is associated to this particular vCPU (denoted by <i>cpu</i>) from <i>handle</i>. This destriptor can be used by <b>tarcecmd_map_get_guest()</b>, <b>tracecmd_map_set_private()</b> and <b>tracecmd_map_get_private()</b> functions.</p>
<p>The <b>tracecmd_map_find_by_host_pid()</b> will return a mapping for a guest virtual CPU that is handled by the given <i>host_pid</i>. Note, the <i>handle</i> passed in can be either the host handle or one of the guest’s handles for that host that was mapped by <b>tracecmd_map_vcpus()</b>, even if the guest handle does not have the vCPU that the <i>host_pid</i> represents.</p>
<p>The <b>tracecmd_map_get_host_pid()</b> will recturn the host_pid for a given <i>map</i> that was retrieved by one of the above functions.</p>
<p>The <b>tracecmd_map_get_guest()</b> will recturn the guest_handle for a given <i>map</i> that was retrieved by one of the above functions.</p>
<p>The <b>tracecmd_map_set_private()</b> allows the application to assign private data for a given guest vCPU to host thread mapping defined by <i>map</i>.</p>
<p>The <b>tracecmd_map_get_private()</b> retrieves the <i>priv</i> data from <i>map</i> that was set by <b>tracecmd_map_set_private()</b>.</p> <h2>RETURN VALUE</h2>
<p><b>tracecmd_map_vcpus()</b> returns the number of guests in the <i>handles</i> array that were mapped to the host handle that is the first entry in <i>handles</i>. It returns -1 on error.</p>
<p><b>tracecmd_get_cpu_map()</b> returns a map created by <b>tracecmd_map_vcpus()</b> for a given <i>cpu</i> for a given <i>handle</i>, or NULL if it is not found.</p>
<p><b>tracecmd_map_find_by_host_pid()</b> returns a map that is associated by the host task with <i>host_pid</i> as its process ID. <i>handle</i> can be either a the host handle, or one of the guest handles that were mapped to the host via <b>tracecmd_map_vcpus()</b>, even if the guest handle is another guest than the one that the mapping is for. It returns NULL if not found.</p>
<p><b>tracecmd_map_get_host_pid()</b> returns the host process ID for an associated mapping defined by <i>map</i>.</p>
<p><b>tracecmd_map_get_guest()</b> returns the guest handle for an associated mapping defined by <i>map</i>.</p>
<p><b>tracecmd_map_get_private()</b> returns the private data of a mapping defined by <i>map</i> that was set by <b>tracecmd_map_set_private()</b>.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdlib.h&gt;
#include &lt;errno.h&gt;
#include &lt;trace-cmd.h&gt;
int main(int argc, char **argv)
{
        struct tracecmd_input **handles = NULL;
        int nr_handles;
        int i;
        if (argc &lt; 2) {
                printf(&quot;usage: host_trace.dat guest1_trace.dat [guest2_trace.dat ...]\n&quot;);
                exit(-1);
        }
        for (i = 1; i &lt; argc; i++) {
                handles = realloc(handles, sizeof(*handles) * (nr_handles + 1));
                if (!handles)
                        exit(-1);
                handles[nr_handles] = tracecmd_open(argv[i], 0);
                if (!handles[nr_handles]) {
                        perror(argv[1]);
                        exit(-1);
                }
                tracecmd_set_private(handles[nr_handles], argv[i]);
                nr_handles++;
        }
        tracecmd_map_vcpus(handles, nr_handles);
        for (i = 1; i &lt; nr_handles; i++) {
                struct tracecmd_cpu_map *map;
                struct tep_handle *tep;
                const char *file = tracecmd_get_private(handles[i]);
                int cpus, cpu;
                printf(&quot;Mappings for guest %s:\n&quot;, file);
                tep = tracecmd_get_tep(handles[i]);
                cpus = tep_get_cpus(tep);
                for (cpu = 0; cpu &lt; cpus; cpu++) {
                        printf(&quot;  [%03d] &quot;, cpu);
                        map = tracecmd_get_cpu_map(handles[i], cpu);
                        if (!map) {
                                printf(&quot;Has no mapping!\n&quot;);
                                continue;
                        }
                        printf(&quot;host_pid: %d\n&quot;, tracecmd_map_get_host_pid(map));
                }
        }
        for (i = 0; i &lt; nr_handles; i++)
                tracecmd_close(handles[i]);
        free(handles);
        exit(0);
}</pre> <h2>FILES</h2> <pre><b>trace-cmd.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracecmd</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b>libtracefs(3)</b>, <b>libtraceevent(3)</b>, <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1)</b> <b><a href="/docs/linux/man/5-trace-cmd-dat/">trace-cmd.dat</a>(5)</b></p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[1]&gt;</p> <h2>LICENSE</h2>
<p>libtracecmd is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2020 VMware, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>linux-trace-devel@vger.kernel.org</dd>
</dl>
<p>mailto:linux-trace-devel@vger.kernel.org</p>
