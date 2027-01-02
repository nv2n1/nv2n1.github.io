---
title: "tracefs_event_file_append(3)"
name: "tracefs_event_file_append"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_event_file_append/"
description: "tracefs_event_get_file, tracefs_event_file_read, tracefs_event_file_write, tracefs_event_file_append, tracefs_event_file_clear, tracefs_event_file_exists – Work with trace event files."
---

<p>tracefs_event_get_file, tracefs_event_file_read, tracefs_event_file_write, tracefs_event_file_append, tracefs_event_file_clear, tracefs_event_file_exists – Work with trace event files.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
char *tracefs_event_get_file(struct tracefs_instance *instance, const char *system, const char *event,
                             const char *file);
char *tracefs_event_file_read(struct tracefs_instance *instance, const char *system, const char *event,
                              const char *file, int *psize);
int tracefs_event_file_write(struct tracefs_instance *instance, const char *system, const char *event,
                             const char *file, const char *str);
int tracefs_event_file_append(struct tracefs_instance *instance, const char *system, const char *event,
                              const char *file, const char *str);
int tracefs_event_file_clear(struct tracefs_instance *instance, const char *system, const char *event,
                             const char *file);
bool tracefs_event_file_exists(struct tracefs_instance *instance, const char *system, const char *event,
                               const char *file);</code></pre><h2>DESCRIPTION</h2>
<p>These are functions for accessing tracefs event specific files. These functions act similar to the tracefs instance file functions but are easier to get to if the system and events are known before hand.</p>
<p>The <b>tracefs_event_get_file()</b> returns the full path of the <i>file</i> for the given <i>system</i> and <i>event</i> that is within the given <i>instance</i>. If <i>instance</i> is NULL, then the file for the <i>event</i> for the top level instance is returned. Note, there is no check to see if the file actually exists or even if the system and event exist. It only creates the path name for such an event if it did exist. This acts similar to the <b>tracefs_instance_get_file</b>(3), but is to be used to get to event files if the <i>system</i> and <i>event</i> are already known.</p>
<p>The <b>tracefs_event_file_read()</b> reads the content for the <i>event</i> <i>file</i> for the given <i>instance</i> or the top level instance if <i>instance</i> is NULL. The content of the file is returned and <i>psize</i> is set to the amount of data that was read. The returned content must be freed with <b><a href="/docs/linux/man/3-free/">free</a></b>(3). This acts similar to the <b>tracefs_instance_file_read</b>(3), but is to be used to read the event file if the <i>system</i> and <i>event</i> are already known.</p>
<p>The <b>tracefs_event_file_write()</b> writes <i>str</i> to the <i>event</i> <i>file</i>. It will truncate anything that is already in that file. This acts similar to the <b>tracefs_instance_file_write</b>(3), but is to be used to read the event file if the <i>system</i> and <i>event</i> are already known.</p>
<p>The <b>tracefs_event_file_append()</b> appends <i>str</i> to the <i>event</i> <i>file</i>. It will not clear out the file as it writes <i>sting</i>. This acts similar to the <b>tracefs_instance_file_append</b>(3), but is to be used to read the event file if the <i>system</i> and <i>event</i> are already known.</p>
<p>The <b>tracefs_event_file_clear()</b> clears the content of the <i>event</i> <i>file</i>. This acts similar to the <b>tracefs_instance_file_clear</b>(3), but is to be used to read the event file if the <i>system</i> and <i>event</i> are already known.</p>
<p>The <b>tracefs_event_file_exists()</b> returns true if the <i>event</i> <i>file</i> exists, and false otherwise. This acts similar to the <b>tracefs_instance_file_exists</b>(3), but is to be used to read the event file if the <i>system</i> and <i>event</i> are already known.</p> <h2>RETURN VALUE</h2>
<p><b>tracefs_event_get_file()</b> returns the path of the given <i>system</i>/<i>event</i> <i>file</i> on success and NULL on error. The return value must be freed with <b>tracefs_put_tracing_file</b>(3).</p>
<p><b>tracefs_event_file_read()</b> reads the content of the <i>system</i>/<i>event</i> <i>file</i> or NULL on error. The return pointer must be freed with <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p>
<p><b>tracefs_event_file_write()</b> and <b>tracefs_event_file_append()</b> returns the number of bytes written to the <i>system</i>/<i>event</i> <i>file</i> or negative on error.</p>
<p><b>tracefs_event_file_clear()</b> returns zero on success and -1 on error.</p>
<p><b>tracefs_event_file_exists()</b> returns true if the <i>system</i>/<i>event</i> <i>file</i> exists for the given <i>instance</i> (or top level if <i>instance</i> is NULL) or false otherwise.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
#include &lt;tracefs.h&gt;
int main(int argc, char **argv)
{
        char *system;
        char *event;
        char *file;
        char *cmd = NULL;
        char *buf;
        char *str;
        char ch = 'r';
        int size;
        if (argc &lt; 4) {
                printf(&quot;usage: %s sytem event file [(-a|-w) write | -c]\n&quot;
                       &quot;   reads the system/event file or writes if [write is supplied]\n&quot;,
                       argv[0]);
                exit(0);
        }
        system = argv[1];
        event = argv[2];
        file = argv[3];
        if (argc &gt; 4)
                cmd = argv[4];
        if (!tracefs_event_file_exists(NULL, system, event, file)) {
                fprintf(stderr, &quot;File %s/%s/%s does not exist\n&quot;,
                                system, event, file);
                exit(-1);
        }
        if (cmd) {
                if (cmd[0] != '-')
                        ch = cmd[0];
                else
                        ch = cmd[1];
                if (!ch)
                        ch = 'c';
        }
        switch (ch) {
        case 'r':
                buf = tracefs_event_file_read(NULL, system, event, file, &amp;size);
                if (buf)
                        printf(&quot;%s&quot;, buf);
                else
                        fprintf(stderr, &quot;Failed to read %s/%s/%s\n&quot;,
                                system, event, file);
                free(buf);
                break;
        case 'w':
        case 'a':
                if (argc &lt; 6) {
                        fprintf(stderr, &quot;%s command requires something to write\n&quot;,
                                ch == 'w' ? &quot;write&quot; : &quot;append&quot;);
                        exit(-1);
                }
                if (ch == 'w')
                        size = tracefs_event_file_write(NULL, system, event, file, argv[5]);
                else
                        size = tracefs_event_file_append(NULL, system, event, file, argv[5]);
                if (size &lt; 0) {
                        fprintf(stderr, &quot;Failed to write '%s' to %s/%s/%s\n&quot;,
                                        argv[5], system, event, file);
                        exit(-1);
                }
                break;
        case 'c':
                if (tracefs_event_file_clear(NULL, system, event, file) &lt; 0) {
                        fprintf(stderr, &quot;Failed to clear %s/%s/%s\n&quot;,
                                system, event, file);
                        exit(-1);
                }
                break;
        default:
                fprintf(stderr, &quot;Unknown command '%c'\n&quot;, ch);
                exit(-1);
        }
        exit(0);
}</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[2]&gt;</p> <h2>LICENSE</h2>
<p>libtracefs is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/libs/libtrace/libtracefs.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2022 Google, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
<dl> 
<dt> 2.</dt> 
<dd>linux-trace-devel@vger.kernel.org</dd>
</dl>
<p>mailto:linux-trace-devel@vger.kernel.org</p>
