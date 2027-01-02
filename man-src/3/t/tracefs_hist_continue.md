---
title: "tracefs_hist_continue(3)"
name: "tracefs_hist_continue"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_hist_continue/"
description: "tracefs_hist_start, tracefs_hist_destroy, tracefs_hist_pause, tracefs_hist_continue, tracefs_hist_reset – Pause, continue, or clear an existing histogram"
---

<p>tracefs_hist_start, tracefs_hist_destroy, tracefs_hist_pause, tracefs_hist_continue, tracefs_hist_reset – Pause, continue, or clear an existing histogram</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
int tracefs_hist_start(struct tracefs_instance *instance, struct tracefs_hist *hist);
int tracefs_hist_destroy(struct tracefs_instance *instance, struct tracefs_hist *hist);
int tracefs_hist_pause(struct tracefs_instance *instance, struct tracefs_hist *hist);
int tracefs_hist_continue(struct tracefs_instance *instance, struct tracefs_hist *hist);
int tracefs_hist_reset(struct tracefs_instance *instance, struct tracefs_hist *hist);</code></pre><h2>DESCRIPTION</h2>
<p><b>tracefs_hist_start()</b> is called to actually start the histogram <i>hist</i>. The <i>instance</i> is the instance to start the histogram in, NULL if it should start at the top level.</p>
<p><b>tracefs_hist_pause()</b> is called to pause the histogram <i>hist</i>. The <i>instance</i> is the instance to pause the histogram in, NULL if it is in the top level.</p>
<p><b>tracefs_hist_continue()</b> is called to continue a paused histogram <i>hist</i>. The <i>instance</i> is the instance to continue the histogram, NULL if it is in the top level.</p>
<p><b>tracefs_hist_reset()</b> is called to clear / reset the histogram <i>hist</i>. The <i>instance</i> is the instance to clear the histogram, NULL if it is in the top level.</p>
<p><b>tracefs_hist_destroy()</b> is called to delete the histogram where it will no longer exist. The <i>instance</i> is the instance to delete the histogram from, NULL if it is in the top level.</p> <h2>RETURN VALUE</h2>
<p>All the return zero on success or -1 on error.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdlib.h&gt;
#include &lt;tracefs.h&gt;
enum commands {
        START,
        PAUSE,
        CONT,
        RESET,
        DELETE,
        SHOW,
};
int main (int argc, char **argv, char **env)
{
        struct tracefs_instance *instance;
        struct tracefs_hist *hist;
        struct tep_handle *tep;
        enum commands cmd;
        char *cmd_str;
        int ret;
        if (argc &lt; 2) {
                fprintf(stderr, &quot;usage: %s command\n&quot;, argv[0]);
                exit(-1);
        }
        cmd_str = argv[1];
        if (!strcmp(cmd_str, &quot;start&quot;))
                cmd = START;
        else if (!strcmp(cmd_str, &quot;pause&quot;))
                cmd = PAUSE;
        else if (!strcmp(cmd_str, &quot;cont&quot;))
                cmd = CONT;
        else if (!strcmp(cmd_str, &quot;reset&quot;))
                cmd = RESET;
        else if (!strcmp(cmd_str, &quot;delete&quot;))
                cmd = DELETE;
        else if (!strcmp(cmd_str, &quot;show&quot;))
                cmd = SHOW;
        else {
                fprintf(stderr, &quot;Unknown command %s\n&quot;, cmd_str);
                exit(-1);
        }
        tep = tracefs_local_events(NULL);
        if (!tep) {
                perror(&quot;Reading tracefs&quot;);
                exit(-1);
        }
        instance = tracefs_instance_create(&quot;hist_test&quot;);
        if (!instance) {
                fprintf(stderr, &quot;Failed instance create\n&quot;);
                exit(-1);
        }
        hist = tracefs_hist_alloc_2d(tep, &quot;kmem&quot;, &quot;kmalloc&quot;,
                                     &quot;call_site&quot;,TRACEFS_HIST_KEY_SYM,
                                     &quot;bytes_req&quot;, 0);
        if (!hist) {
                fprintf(stderr, &quot;Failed hist create\n&quot;);
                exit(-1);
        }
        ret = tracefs_hist_add_value(hist, &quot;bytes_alloc&quot;);
        ret |= tracefs_hist_add_sort_key(hist, &quot;bytes_req&quot;);
        ret |= tracefs_hist_add_sort_key(hist, &quot;bytes_alloc&quot;);
        ret |= tracefs_hist_sort_key_direction(hist, &quot;bytes_alloc&quot;,
                                               TRACEFS_HIST_SORT_DESCENDING);
        if (ret) {
                fprintf(stderr, &quot;Failed modifying histogram\n&quot;);
                exit(-1);
        }
        tracefs_error_clear(instance);
        switch (cmd) {
        case START:
                ret = tracefs_hist_start(instance, hist);
                if (ret) {
                        char *err = tracefs_error_last(instance);
                        if (err)
                                fprintf(stderr, &quot;\n%s\n&quot;, err);
                }
                break;
        case PAUSE:
                ret = tracefs_hist_pause(instance, hist);
                break;
        case CONT:
                ret = tracefs_hist_continue(instance, hist);
                break;
        case RESET:
                ret = tracefs_hist_reset(instance, hist);
                break;
        case DELETE:
                ret = tracefs_hist_destroy(instance, hist);
                break;
        case SHOW: {
                char *content;
                content = tracefs_event_file_read(instance, &quot;kmem&quot;, &quot;kmalloc&quot;,
                                                  &quot;hist&quot;, NULL);
                ret = content ? 0 : -1;
                if (content) {
                        printf(&quot;%s\n&quot;, content);
                        free(content);
                }
                break;
        }
        }
        if (ret)
                fprintf(stderr, &quot;Failed: command\n&quot;);
        exit(ret);
}</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1), <b>tracefs_hist_alloc</b>(3), <b>tracefs_hist_alloc_2d</b>(3), <b>tracefs_hist_alloc_nd</b>(3), <b>tracefs_hist_free</b>(3), <b>tracefs_hist_add_key</b>(3), <b>tracefs_hist_add_value</b>(3), <b>tracefs_hist_add_name</b>(3), <b>tracefs_hist_start</b>(3), <b>tracefs_hist_destory</b>(3), <b>tracefs_hist_add_sort_key</b>(3), <b>tracefs_hist_sort_key_direction</b>(3)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;
<b>sameeruddin shaik</b> &lt;<b>sameeruddin.shaik8@gmail.com</b>[3]&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[4]&gt;</p> <h2>LICENSE</h2>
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
<dd>sameeruddin.shaik8@gmail.com</dd>
</dl>
<p>mailto:sameeruddin.shaik8@gmail.com</p>
<dl> 
<dt> 4.</dt> 
<dd>linux-trace-devel@vger.kernel.org</dd>
</dl>
<p>mailto:linux-trace-devel@vger.kernel.org</p>
