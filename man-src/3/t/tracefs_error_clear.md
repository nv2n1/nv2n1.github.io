---
title: "tracefs_error_clear(3)"
name: "tracefs_error_clear"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_error_clear/"
description: "tracefs_error_last, tracefs_error_all, tracefs_error_clear – functions to read and clear the tracefs error log."
---

<p>tracefs_error_last, tracefs_error_all, tracefs_error_clear – functions to read and clear the tracefs error log.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
char *tracefs_error_last(struct tracefs_instance *instance);
char *tracefs_error_all(struct tracefs_instance *instance);
int tracefs_error_clear(struct tracefs_instance *instance);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tracefs_error_last</b>() returns the last error message in the tracefs error log. Several actions that require proper syntax written into the tracefs file system may produce error messages in the error log. This function will show the most recent error in the error log.</p>
<p>The <b>tracefs_error_all</b>() returns all messages saved in the error log. Note, this may not be all messages that were ever produced, as the kernel only keeps a limited amount of messages, and older ones may be discarded by the kernel.</p>
<p>The <b>tracefs_error_clear</b>() will clear the error log.</p> <h2>RETURN VALUE</h2>
<p>Both <b>tracefs_error_last</b>() and <b>tracefs_error_all</b>() will return an allocated string an error exists in the log, otherwise NULL is returned. If an error occurs, errno will be set, otherwise if there is no error messages to display then errno is not touched.</p>
<p><b>tracefs_error_clear</b>() returns 0 on success or -1 on error.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
#include &lt;errno.h&gt;
#include &lt;tracefs.h&gt;
int main (int argc, char **argv, char **env)
{
        struct tracefs_dynevent *kevent;
        char *system = NULL;
        char *kprobe;
        char *format;
        char *addr;
        int arg = 1;
        int ret;
        if (argc &lt; 4) {
                printf(&quot;usage: %s [system] kprobe addr fmt\n&quot;, argv[0]);
                exit(-1);
        }
        if (argc &gt; 5)
                system = argv[arg++];
        kprobe = argv[arg++];
        addr = argv[arg++];
        format = argv[arg++];
        tracefs_error_clear(NULL);
        kevent = tracefs_dynevent_get(TRACEFS_DYNEVENT_KPROBE, system, kprobe);
        if (kevent) {
                tracefs_dynevent_destroy(kevent, true);
                tracefs_dynevent_free(kevent);
        }
        ret = tracefs_kprobe_raw(system, kprobe, addr, format);
        if (ret &lt; 0) {
                char *err;
                perror(&quot;Failed creating kprobe&quot;);
                errno = 0;
                err = tracefs_error_last(NULL);
                if (err)
                        fprintf(stderr, &quot;%s\n&quot;, err);
                else if (errno)
                        perror(&quot;Failed reading error log&quot;);
                free(err);
        }
        exit(ret);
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
