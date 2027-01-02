---
title: "tracefs_instance_file_write_number(3)"
name: "tracefs_instance_file_write_number"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_instance_file_write_number/"
description: "tracefs_instance_file_write_number – Work with files in tracing instances."
---

<p>tracefs_instance_file_open, tracefs_instance_file_write, tracefs_instance_file_write_number, tracefs_instance_file_append, tracefs_instance_file_clear, tracefs_instance_file_read, tracefs_instance_file_read_number - Work with files in tracing instances.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
int tracefs_instance_file_open(struct tracefs_instance *instance, const char *file, int mode);
int tracefs_instance_file_write(struct tracefs_instance *instance, const char *file, const char *str);
int tracefs_instance_file_write_number(struct tracefs_instance *instance, const char *file, size_t val);
int tracefs_instance_file_append(struct tracefs_instance *instance, const char *file, const char *str);
int tracefs_instance_file_clear(struct tracefs_instance *instance, const char *file);
char *tracefs_instance_file_read(struct tracefs_instance *instance, const char *file, int *psize);
int tracefs_instance_file_read_number(struct tracefs_instance *instance, const char *file, long long int *res);</code></pre><h2>DESCRIPTION</h2>
<p>This set of APIs can be used to work with trace files in all trace instances. Each of these APIs take an <i>instance</i> argument, that can be NULL to act on the top level instance. Otherwise, it acts on an instance created with <b>tracefs_insance_create</b>(3)</p>
<p>The <b>tracefs_instance_file_open()</b> function opens trace <i>file</i> from given <i>instance</i> and returns a file descriptor to it. The file access <i>mode</i> can be specified, see <b><a href="/docs/linux/man/3-open/">open</a></b>(3) for more details. If -1 is passed as <i>mode</i>, default O_RDWR is used.</p>
<p>The <b>tracefs_instance_file_write()</b> function writes a string <i>str</i> in a <i>file</i> from the given <i>instance</i>, without the terminating NULL character. When opening the file, this function tries to truncates the size of the file to zero, which clears all previously existing settings.</p>
<p>The <b>tracefs_instance_file_write_number()</b> function converts <i>val</i> into a string and then writes it to the given file. This is a helper function that does the number conversion to string and then calls <b>tracefs_instance_file_write()</b>.</p>
<p>The <b>tracefs_instance_file_append()</b> function writes a string <i>str</i> in a <i>file</i> from the given <i>instance</i>, without the terminating NULL character. This function is similar to <b>tracefs_instance_file_write()</b>, but the existing content of the is not cleared. Thus the new settings are appended to the existing ones (if any).</p>
<p>The <b>tracefs_instance_file_clear()</b> function tries to truncates the size of the file to zero, which clears all previously existing settings. If the file has content that does not get cleared in this way, this will not have any effect.</p>
<p>The <b>tracefs_instance_file_read()</b> function reads the content of a <i>file</i> from the given <i>instance</i>.</p>
<p>The <b>tracefs_instance_file_read_number()</b> function reads the content of a <i>file</i> from the given <i>instance</i> and converts it to a long long integer, which is stored in <i>res</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracefs_instance_file_open()</b> function returns a file descriptor to the opened file. It must be closed with <b><a href="/docs/linux/man/3-close/">close</a></b>(3). In case of an error, -1 is returned.</p>
<p>The <b>tracefs_instance_file_write()</b> function returns the number of written bytes, or -1 in case of an error.</p>
<p>The <b>tracefs_instance_file_write_number()</b> function returns 0 on success and -1 on error.</p>
<p>The <b>tracefs_instance_file_append()</b> function returns the number of written bytes, or -1 in case of an error.</p>
<p>The <b>tracefs_instance_file_clear()</b> function returns 0 on success, or -1 in case of an error.</p>
<p>The <b>tracefs_instance_file_read()</b> function returns a pointer to a NULL terminated string, read from the file, or NULL in case of an error. The returned string must be freed with free().</p>
<p>The <b>tracefs_instance_file_read_number()</b> function returns 0 if a valid integer is read from the file and stored in <i>res</i> or -1 in case of an error.</p> <h2>EXAMPLE</h2> <pre>#include &lt;tracefs.h&gt;
struct tracefs_instance *inst = tracefs_instance_create(&quot;foo&quot;);
        if (!inst) {
                /* Error creating a new trace instance */
                ...
        }
        if (tracefs_file_exists(inst,&quot;trace_clock&quot;)) {
                /* The instance foo supports trace clock */
                char *path, *clock;
                int size;
                path =  = tracefs_instance_get_file(inst, &quot;trace_clock&quot;)
                if (!path) {
                        /* Error getting the path to trace_clock file in instance foo */
                        ...
                }
                ...
                tracefs_put_tracing_file(path);
                clock = tracefs_instance_file_read(inst, &quot;trace_clock&quot;, &amp;size);
                if (!clock) {
                        /* Failed to read trace_clock file in instance foo */
                        ...
                }
                ...
                free(clock);
                if (tracefs_instance_file_write(inst, &quot;trace_clock&quot;, &quot;global&quot;) != strlen(&quot;global&quot;)) {
                        /* Failed to set gloabl trace clock in instance foo */
                        ...
                }
        } else {
                /* The instance foo does not support trace clock */
        }
        if (tracefs_dir_exists(inst,&quot;options&quot;)) {
                /* The instance foo supports trace options */
                char *path = tracefs_instance_get_file(inst, &quot;options&quot;);
                if (!path) {
                        /* Error getting the path to options directory in instance foo */
                        ...
                }
                tracefs_put_tracing_file(path);
        } else {
                /* The instance foo does not support trace options */
        }
        ...
        if (tracefs_instance_is_new(inst))
                tracefs_instance_destroy(inst);
        else
                tracefs_instance_free(inst);
        ...
        long long int res;
        if (tracefs_instance_file_read_number(NULL, &quot;tracing_on&quot;, &amp;res) == 0) {
                if (res == 0) {
                        /* tracing is disabled in the top instance */
                } else if (res == 1) {
                        /* tracing is enabled in the top instance */
                } else {
                        /* Unknown tracing state of the top instance */
                }
        } else {
                /* Failed to read integer from tracing_on file */
        }
        ...
        int fd;
        fd = tracefs_instance_file_open(NULL, &quot;tracing_on&quot;, O_WRONLY);
        if (fd &gt;= 0) {
                /* Got file descriptor to the tracing_on file from the top instance for writing */
                ...
                close(fd);
        }</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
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
