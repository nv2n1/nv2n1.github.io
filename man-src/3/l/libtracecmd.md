---
title: "libtracecmd(3)"
name: "libtracecmd"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libtracecmd/"
description: "libtracecmd – trace-cmd library APIs"
---

<p>libtracecmd – trace-cmd library APIs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;trace-cmd.h&gt;
Open and close trace file:
        struct tracecmd_input *tracecmd_open(const char *file, int flags);
        struct tracecmd_input *tracecmd_open_fd(int fd, int flags);
        struct tracecmd_input *tracecmd_open_head(const char *file, int flags);
        void tracecmd_close(struct tracecmd_input *handle);
        void tracecmd_set_private(struct tracecmd_input *handle, void *data);
        void *tracecmd_get_private(struct tracecmd_input *handle);
Read tracing records from a trace file:
        int tracecmd_init_data(struct tracecmd_input *handle);
        struct tep_record *tracecmd_read_cpu_first(struct tracecmd_input *handle, int cpu);
        struct tep_record *tracecmd_read_data(struct tracecmd_input *handle, int cpu);
        struct tep_record *tracecmd_read_at(struct tracecmd_input *handle, unsigned long long offset, int *cpu);
        void tracecmd_free_record(struct tep_record *record);
        struct tep_handle *tracecmd_get_tep(struct tracecmd_input *handle);
Iterating over events in a trace file:
        int tracecmd_iterate_events(struct tracecmd_input *handle,
                                    cpu_set_t *cpus, int cpu_size,
                                    int (*callback)(struct tracecmd_input *,
                                                    struct tep_record *,
                                                    int, void *),
                                    void *callback_data);
        int tracecmd_iterate_events_multi(struct tracecmd_input **handles,
                                          int nr_handles,
                                          int (*callback)(struct tracecmd_input *,
                                                                   struct tep_record *,
                                                           int, void *),
                                          void *callback_data);
        int tracecmd_iterate_events_reverse(struct tracecmd_input *handle,
                                    cpu_set_t *cpus, int cpu_size,
                                    int (*callback)(struct tracecmd_input *,
                                                    struct tep_record *,
                                                    int, void *),
                                    void *callback_data, bool cont);
        int tracecmd_follow_event(struct tracecmd_input *handle,
                                  const char *system, const char *event_name,
                                  int (*callback)(struct tracecmd_input *,
                                                  struct tep_event *,
                                                  struct tep_record *,
                                                  int, void *),
                                  void *callback_data);
        int tracecmd_follow_missed_events(struct tracecmd_input *handle,
                                           int (*callback)(struct tracecmd_input *,
                                                           struct tep_event *,
                                                           struct tep_record *,
                                                           int, void *),
                                           void *callback_data);
        struct tracecmd_filter *tracecmd_filter_add(struct tracecmd_input handle,
                                                    const char *filter_str, bool neg);
        int *tracecmd_iterate_reset(struct tracecmd_input *handle);
Read tracing instances from a trace file:
        int tracecmd_buffer_instances(struct tracecmd_input *handle);
        const char *tracecmd_buffer_instance_name(struct tracecmd_input *handle, int indx);
        struct tracecmd_input *tracecmd_buffer_instance_handle(struct tracecmd_input *handle, int indx);
Handle time stamps from a trace file:
        unsigned long long tracecmd_get_first_ts(struct tracecmd_input *handle);
        void tracecmd_add_ts_offset(struct tracecmd_input *handle, long long offset);
        int tracecmd_get_tsc2nsec(struct tracecmd_input *handle, int *mult, int pass[]shift, unsigned long long *offset);
Get traceing peer information from a trace file:
        unsigned long long *tracecmd_get_traceid(struct tracecmd_input *handle);
        int tracecmd_get_guest_cpumap(struct tracecmd_input *handle, unsigned long long trace_id, const char **name, int *vcpu_count, const int **cpu_pid);
Mapping host and guest trace files:
        int tracecmd_map_vcpus(struct tracecmd_input **handles, int nr_handles);
        struct tracecmd_cpu_map *tracecmd_get_cpu_map(struct tracecmd_input *handle, int cpu);
        struct tracecmd_cpu_map *tracecmd_map_find_by_host_pid(struct tracecmd_input *handle,
                                                      int host_pid);
        int tracecmd_map_get_host_pid(struct tracecmd_cpu_map *map);
        struct tracecmd_input *tracecmd_map_get_guest(struct tracecmd_cpu_map *map);
        void tracecmd_map_set_private(struct tracecmd_cpu_map *map, void *priv);
        void *tracecmd_map_get_private(struct tracecmd_cpu_map *map);
Control library logs:
        int tracecmd_set_loglevel(enum tep_loglevel level);</code></pre><h2>DESCRIPTION</h2>
<p>The libtracecmd(3) library provides APIs to read, parse and write <i><a href="/docs/linux/man/5-trace-cmd-dat/">trace-cmd.dat</a>(5)</i> files, recorded with <i><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1)</i> application and containing tracing information from ftrace, the official Linux kernel tracer.</p> <h2>FILES</h2> <pre><b>trace-cmd.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracecmd</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b>libtraceevent(3)</b> <b>libtracefs(3)</b> <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1)</b> <b><a href="/docs/linux/man/5-trace-cmd-dat/">trace-cmd.dat</a>(5)</b></p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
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
