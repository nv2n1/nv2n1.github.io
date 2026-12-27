---
title: "sd_event_source_set_memory_pressure_period(3)"
name: "sd_event_source_set_memory_pressure_period"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_source_set_memory_pressure_period/"
description: "sd_event_add_memory_pressure, sd_event_source_set_memory_pressure_type, sd_event_source_set_memory_pressure_period, sd_event_trim_memory, sd_event_add_cpu_pressure, sd_event_source_set_cpu_pressure_type, sd_event_source_set_cpu_pressure_period, sd_event_add_io_pressure, sd_event_source_set_io_pressure_type, sd_event_source_set_io_pressure_period – Add and configure an event source for memory, CPU, or IO pressure notifications"
---

<p>sd_event_add_memory_pressure, sd_event_source_set_memory_pressure_type, sd_event_source_set_memory_pressure_period, sd_event_trim_memory, sd_event_add_cpu_pressure, sd_event_source_set_cpu_pressure_type, sd_event_source_set_cpu_pressure_period, sd_event_add_io_pressure, sd_event_source_set_io_pressure_type, sd_event_source_set_io_pressure_period - Add and configure an event source for memory, CPU, or IO pressure notifications</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
typedef struct sd_event_source sd_event_source;
int sd_event_add_memory_pressure(sd_event *event, sd_event_source **ret_source, sd_event_handler_t handler, void *userdata);
int sd_event_source_set_memory_pressure_type(sd_event_source *source, const char *type);
int sd_event_source_set_memory_pressure_period(sd_event_source *source, uint64_t threshold_usec, uint64_t window_usec);
int sd_event_add_cpu_pressure(sd_event *event, sd_event_source **ret_source, sd_event_handler_t handler, void *userdata);
int sd_event_source_set_cpu_pressure_type(sd_event_source *source, const char *type);
int sd_event_source_set_cpu_pressure_period(sd_event_source *source, uint64_t threshold_usec, uint64_t window_usec);
int sd_event_add_io_pressure(sd_event *event, sd_event_source **ret_source, sd_event_handler_t handler, void *userdata);
int sd_event_source_set_io_pressure_type(sd_event_source *source, const char *type);
int sd_event_source_set_io_pressure_period(sd_event_source *source, uint64_t threshold_usec, uint64_t window_usec);
int sd_event_trim_memory(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_add_memory_pressure()</b> adds a new event source that is triggered whenever memory pressure is seen. Similarly, <b>sd_event_add_cpu_pressure()</b> and <b>sd_event_add_io_pressure()</b> add new event sources that are triggered whenever CPU or IO pressure is seen, respectively. This functionality is built around the Linux kernel's <b>Pressure Stall Information (PSI)</b>[1] logic.</p>
<p>These functions expect an event loop object as first parameter, and return the allocated event source object in the second parameter, on success. The <i>handler</i> parameter is a function to call when pressure is seen, or <b>NULL</b>. The handler function will be passed the <i>userdata</i> pointer, which may be chosen freely by the caller. The handler may return negative to signal an error (see below), other return values are ignored. If <i>handler</i> is <b>NULL</b>, a default handler is used. For <b>sd_event_add_memory_pressure()</b>, the default handler compacts allocation caches maintained by libsystemd as well as glibc (via <b><a href="/docs/linux/man/3-malloc_trim/">malloc_trim</a></b>(3)). For <b>sd_event_add_cpu_pressure()</b> and <b>sd_event_add_io_pressure()</b>, the default handler is a no-op. It is recommended to pass a custom handler for CPU and IO pressure to take meaningful action when pressure is detected.</p>
<p>To destroy an event source object use <b>sd_event_source_unref</b>(3), but note that the event source is only removed from the event loop when all references to the event source are dropped. To make sure an event source does not fire anymore, even if it is still referenced, disable the event source using <b>sd_event_source_set_enabled</b>(3) with <b>SD_EVENT_OFF</b>.</p>
<p>If the second parameter of <b>sd_event_add_memory_pressure()</b>, <b>sd_event_add_cpu_pressure()</b>, or <b>sd_event_add_io_pressure()</b> is <b>NULL</b> no reference to the event source object is returned. In this case, the event source is considered &quot;floating&quot;, and will be destroyed implicitly when the event loop itself is destroyed.</p>
<p>The memory pressure event source will fire according to the following logic:</p>

<p>1.If the <i>$MEMORY_PRESSURE_WATCH</i>/<i>$MEMORY_PRESSURE_WRITE</i> environment variables are set at the time the event source is established, it will watch the file, FIFO or AF_UNIX socket specified via <i>$MEMORY_PRESSURE_WATCH</i> (which must contain an absolute path name) for <b>POLLPRI</b> (in case it is a regular file) or <b>POLLIN</b> events (otherwise). After opening the inode, it will write the (decoded) Base64 data provided via <i>$MEMORY_PRESSURE_WRITE</i> into it before it starts polling on it (the variable may be unset in which case this is skipped). Typically, if used, <i>$MEMORY_PRESSURE_WATCH</i> will contain a path such as /proc/pressure/memory or a path to a specific memory.pressure file in the control group file system (cgroupfs).</p>

<p>2.If these environment variables are not set, the local PSI interface file memory.pressure of the control group the invoking process is running in is used.</p>

<p>3.If that file does not exist, the system-wide PSI interface file /proc/pressure/memory is watched instead.</p>
<p>The CPU pressure event source follows the same logic, but uses the <i>$CPU_PRESSURE_WATCH</i>/<i>$CPU_PRESSURE_WRITE</i> environment variables, the cpu.pressure cgroup file, and the system-wide PSI interface file /proc/pressure/cpu instead. Note that /proc/pressure/cpu only provides the &quot;some&quot; line, not the &quot;full&quot; line, so only &quot;some&quot; is valid when watching at the system level.</p>
<p>The IO pressure event source follows the same logic, but uses the <i>$IO_PRESSURE_WATCH</i>/<i>$IO_PRESSURE_WRITE</i> environment variables, the io.pressure cgroup file, and the system-wide PSI interface file /proc/pressure/io instead.</p>
<p>Or in other words: preferably any explicit configuration passed in by an invoking service manager (or similar) is used as notification source, before falling back to local notifications of the service, and finally to global notifications of the system.</p>
<p>Well-behaving services and applications are recommended to react to memory pressure events by executing one or more of the following operations, in order to ensure optimal behaviour even on loaded and resource-constrained systems:</p>

<p>•Release allocation caches such as <b>malloc_trim()</b> or similar, both implemented in the libraries consumed by the program and in private allocation caches of the program itself.</p>

<p>•Release any other form of in-memory caches that can easily be recovered if needed (e.g. browser caches).</p>

<p>•Terminate idle worker threads or processes, or similar.</p>

<p>•Even exit entirely from the program if it is idle and can be automatically started when needed (for example via socket or bus activation).</p>
<p>Any of the suggested operations should help easing memory pressure situations and allowing the system to make progress by reclaiming the memory for other purposes.</p>
<p>This event source typically fires on memory pressure stalls, i.e. when operational latency above a configured threshold already has been seen. This should be taken into consideration when discussing whether later latency to re-acquire any released resources is acceptable: it is usually more important to think of the latencies that already happened than those coming up in future.</p>
<p>The <b>sd_event_source_set_memory_pressure_type()</b> and <b>sd_event_source_set_memory_pressure_period()</b> functions can be used to fine-tune the PSI parameters for memory pressure notifications. The former takes either &quot;some&quot;, &quot;full&quot; as second parameter, the latter takes threshold and period times in microseconds as parameters. For details about these three parameters see the PSI documentation. Note that these two calls must be invoked immediately after allocating the event source, as they must be configured before polling begins. Also note that these calls will fail if memory pressure parameterization has been passed in via the <i>$MEMORY_PRESSURE_WATCH</i>/<i>$MEMORY_PRESSURE_WRITE</i> environment variables (or in other words: configuration supplied by a service manager wins over internal settings).</p>
<p>Similarly, <b>sd_event_source_set_cpu_pressure_type()</b> and <b>sd_event_source_set_cpu_pressure_period()</b> can be used to fine-tune the PSI parameters for CPU pressure notifications, and <b>sd_event_source_set_io_pressure_type()</b> and <b>sd_event_source_set_io_pressure_period()</b> can be used to fine-tune the PSI parameters for IO pressure notifications. They work identically to their memory pressure counterparts. The type parameter takes either &quot;some&quot; or &quot;full&quot;, and the period function takes threshold and period times in microseconds. The same constraints apply: these calls must be invoked immediately after allocating the event source, and will fail if pressure parameterization has been passed in via the corresponding <i>$*_PRESSURE_WATCH</i>/<i>$*_PRESSURE_WRITE</i> environment variables.</p>
<p>The <b>sd_event_trim_memory()</b> function releases various internal allocation caches maintained by libsystemd and then invokes glibc's <b><a href="/docs/linux/man/3-malloc_trim/">malloc_trim</a></b>(3). This makes the operation executed when the handler function parameter of <b>sd_event_add_memory_pressure</b> is passed as <b>NULL</b> directly accessible for invocation at any time (see above). This function will log a structured log message at <b>LOG_DEBUG</b> level (with message ID f9b0be465ad540d0850ad32172d57c21) about the memory pressure operation.</p>
<p>For further details see <b>Resource Pressure Handling in systemd</b>[2].</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0 or a positive integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ENOMEM</b></p>
<p>Not enough memory to allocate an object.</p><p>Added in version 254.</p> <p><b>-EINVAL</b></p>
<p>An invalid argument has been passed.</p><p>Added in version 254.</p> <p><b>-EHOSTDOWN</b></p>
<p>The <i>$MEMORY_PRESSURE_WATCH</i>, <i>$CPU_PRESSURE_WATCH</i>, or <i>$IO_PRESSURE_WATCH</i> variable has been set to the literal string /dev/null, in order to explicitly disable pressure handling.</p><p>Added in version 254.</p> <p><b>-EBADMSG</b></p>
<p>The <i>$MEMORY_PRESSURE_WATCH</i>, <i>$CPU_PRESSURE_WATCH</i>, or <i>$IO_PRESSURE_WATCH</i> variable has been set to an invalid string, for example a relative rather than an absolute path.</p><p>Added in version 254.</p> <p><b>-ENOTTY</b></p>
<p>The <i>$MEMORY_PRESSURE_WATCH</i>, <i>$CPU_PRESSURE_WATCH</i>, or <i>$IO_PRESSURE_WATCH</i> variable points to a regular file outside of the procfs or cgroupfs file systems.</p><p>Added in version 254.</p> <p><b>-EOPNOTSUPP</b></p>
<p>No configuration via <i>$MEMORY_PRESSURE_WATCH</i>, <i>$CPU_PRESSURE_WATCH</i>, or <i>$IO_PRESSURE_WATCH</i> has been specified and the local kernel does not support the PSI interface.</p><p>Added in version 254.</p> <p><b>-EBUSY</b></p>
<p>This is returned by <b>sd_event_source_set_memory_pressure_type()</b>, <b>sd_event_source_set_memory_pressure_period()</b>, <b>sd_event_source_set_cpu_pressure_type()</b>, <b>sd_event_source_set_cpu_pressure_period()</b>, <b>sd_event_source_set_io_pressure_type()</b>, and <b>sd_event_source_set_io_pressure_period()</b> if invoked on event sources at a time later than immediately after allocating them.</p><p>Added in version 254.</p> <p><b>-ESTALE</b></p>
<p>The event loop is already terminated.</p><p>Added in version 254.</p> <p><b>-ECHILD</b></p>
<p>The event loop has been created in a different process, library or module instance.</p><p>Added in version 254.</p> <p><b>-EDOM</b></p>
<p>The passed event source is not a signal event source.</p><p>Added in version 254.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_add_memory_pressure()</b>, <b>sd_event_source_set_memory_pressure_type()</b>, <b>sd_event_source_set_memory_pressure_period()</b>, and <b>sd_event_trim_memory()</b> were added in version 254.</p>
<p><b>sd_event_add_cpu_pressure()</b>, <b>sd_event_source_set_cpu_pressure_type()</b>, <b>sd_event_source_set_cpu_pressure_period()</b>, <b>sd_event_add_io_pressure()</b>, <b>sd_event_source_set_io_pressure_type()</b>, and <b>sd_event_source_set_io_pressure_period()</b> were added in version 261.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-event</b>(3), <b>sd_event_new</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3), <b>sd_event_source_set_enabled</b>(3), <b>sd_event_source_set_description</b>(3), <b>sd_event_source_set_userdata</b>(3), <b>sd_event_source_set_floating</b>(3)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Pressure Stall Information (PSI)</dd>
</dl>
<p>https://docs.kernel.org/accounting/psi.html</p>
<dl> 
<dt> 2.</dt> 
<dd>Resource Pressure Handling in systemd</dd>
</dl>
<p>https://systemd.io/PRESSURE</p>
