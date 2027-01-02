---
title: "tracefs_tracing_dir_is_mounted(3)"
name: "tracefs_tracing_dir_is_mounted"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_tracing_dir_is_mounted/"
description: "tracefs_get_tracing_file, tracefs_put_tracing_file, tracefs_tracing_dir, tracefs_debug_dir, tracefs_set_tracing_dir, tracefs_tracing_dir_is_mounted – Find and set locations of trace directory and files."
---

<p>tracefs_get_tracing_file, tracefs_put_tracing_file, tracefs_tracing_dir, tracefs_debug_dir, tracefs_set_tracing_dir, tracefs_tracing_dir_is_mounted – Find and set locations of trace directory and files.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
char *tracefs_get_tracing_file(const char *name);
void tracefs_put_tracing_file(char *name);
const char *tracefs_tracing_dir(void);
const char *tracefs_debug_dir(void);
int tracefs_set_tracing_dir(char *tracing_dir)
int tracefs_tracing_dir_is_mounted(bool mount, const char **path);</code></pre><h2>DESCRIPTION</h2>
<p>This set of APIs can be used to find the full path of the trace file system mount point and trace files in it.</p>
<p>The <b>tracefs_set_tracing_dir()</b> function sets a custom location of the system’s tracing directory mount point. Usually, the library auto detects it using the information from the /proc/mounts file. Use this API only if the mount point is not standard and cannot be detected by the library. The <i>tracing_dir</i> argument can be NULL, in that case the custom location is deleted and the library auto detection logic is used.</p>
<p>The <b>tracefs_get_tracing_file()</b> function returns the full path of the file with given <i>name</i> in the trace file system. The function works only with files in the tracefs main directory, it is not trace instance aware. It is recommended to use <b>tracefs_instance_get_file()</b> and <b>tracefs_instance_get_dir()</b> instead. The returned string must be freed with <b>tracefs_put_tracing_file()</b>.</p>
<p>The <b>tracefs_put_tracing_file()</b> function frees trace file name, returned by <b>tracefs_get_tracing_file()</b>.</p>
<p>The <b>tracefs_tracing_dir()</b> function returns the full path to the trace file system. In the first function call, the mount point of the tracing file system is located, cached and returned. It will mount it, if it is not mounted. On any subsequent call the cached path is returned. The return string must <i>not</i> be freed.</p>
<p>The <b>tracefs_debug_dir()</b> is similar to <b>tracefs_tracing_dir()</b> except that it will return where the debugfs file system is mounted. If it is not mounted it will try to mount it. The return string must <i>not</i> be freed.</p>
<p><b>tracefs_tracing_dir_is_mounted()</b> returns 1 if the tracing directory is already mounted and 0 if it is not. If <i>mount</i> is true, it will try to mount it if it is not, and returns 0 if it succesfully mounted it and -1 if it did not. If <i>path</i> is set, it will be assigned to the path where it mounted it. <i>path</i> is internal and should not be freed.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracefs_set_tracing_dir()</b> function returns 0 on success, -1 otherwise.</p>
<p>The <b>tracefs_get_tracing_file()</b> function returns a string or NULL in case of an error. The returned string must be freed with <b>tracefs_put_tracing_file()</b>.</p>
<p>The <b>tracefs_tracing_dir()</b> function returns a constant string or NULL in case of an error. The returned string must <i>not</i> be freed.</p>
<p>The <b>tracefs_debug_dir()</b> function returns a constant string or NULL in case of an error. The returned string must <i>not</i> be freed.</p>
<p>The <b>tracefs_tracing_dir_is_mounted()</b> returns 1 if the tracing directory is already mounted, 0 if it is not, and -1 on error.</p> <h2>EXAMPLE</h2> <pre>#include &lt;tracefs.h&gt;
...
char *trace_on = tracefs_get_tracing_file(&quot;tracing_on&quot;);
        if (trace_on) {
                ...
                tracefs_put_tracing_file(trace_on);
        }
...
const char *trace_dir = tracefs_tracing_dir();</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[3]&gt;</p> <h2>LICENSE</h2>
<p>libtracefs is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/libs/libtrace/libtracefs.git/</b></p> <h2>COPYING</h2>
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
