---
title: "tracefs_hist_alloc_nd_cnt(3)"
name: "tracefs_hist_alloc_nd_cnt"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_hist_alloc_nd_cnt/"
description: "tracefs_hist_alloc, tracefs_hist_alloc_2d, tracefs_hist_alloc_nd, tracefs_hist_alloc_nd_cnt, tracefs_hist_free, tracefs_hist_add_key, tracefs_hist_add_key_cnt, tracefs_hist_add_value – Create and destroy event histograms"
---

<p>tracefs_hist_alloc, tracefs_hist_alloc_2d, tracefs_hist_alloc_nd, tracefs_hist_alloc_nd_cnt, tracefs_hist_free, tracefs_hist_add_key, tracefs_hist_add_key_cnt, tracefs_hist_add_value – Create and destroy event histograms</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
enum tracefs_hist_key_type {
        TRACEFS_HIST_KEY_NORMAL = 0,
        TRACEFS_HIST_KEY_HEX,
        TRACEFS_HIST_KEY_SYM,
        TRACEFS_HIST_KEY_SYM_OFFSET,
        TRACEFS_HIST_KEY_SYSCALL,
        TRACEFS_HIST_KEY_EXECNAME,
        TRACEFS_HIST_KEY_LOG,
        TRACEFS_HIST_KEY_USECS,
        TRACEFS_HIST_KEY_MAX
};
struct tracefs_hist_axis {
        const char *key;
        enum tracefs_hist_key_type type;
};
struct tracefs_hist *tracefs_hist_alloc(struct tracefs_tep * tep,
                        const char *system, const char *event,
                        const char *key, enum tracefs_hist_key_type type);
struct tracefs_hist *tracefs_hist_alloc_2d(struct tracefs_tep * tep,
                        const char *system, const char *event,
                        const char *key1, enum tracefs_hist_key_type type1,
                        const char *key2, enum tracefs_hist_key_type type2));
struct tracefs_hist *tracefs_hist_alloc_nd(struct tracefs_tep * tep,
                        const char *system, const char *event,
                        struct tracefs_hist_axis *axes);
struct tracefs_hist *tracefs_hist_alloc_nd_cnt(struct tep_handle *tep,
                          const char *system, const char *event_name,
                          struct tracefs_hist_axis_cnt *axes);
void tracefs_hist_free(struct tracefs_hist *hist);
int tracefs_hist_add_key(struct tracefs_hist *hist, const char *key,
                         enum tracefs_hist_key_type type);
int tracefs_hist_add_key_cnt(struct tracefs_hist *hist, const char *key,
                         enum tracefs_hist_key_type type, int cnt);
int tracefs_hist_add_value(struct tracefs_hist *hist, const char *value);</code></pre><h2>DESCRIPTION</h2>
<p>Event histograms are created by the trigger file in the event directory. The syntax can be complex and difficult to get correct. This API handles the syntax, and facilitates the creation and interaction with the event histograms. See <b>https://www.kernel.org/doc/html/latest/trace/histogram.html</b> for more information.</p>
<p><b>tracefs_hist_alloc</b>() allocates a &quot;struct tracefs_hist&quot; descriptor of a one-dimensional histogram and returns the address of it. This descriptor must be freed by <b>tracefs_hist_free</b>(). The <i>tep</i> is a trace event handle (see <b>tracefs_local_events</b>(3)), that holds the <i>system</i> and <i>event</i> that the histogram will be attached to. The <i>system</i> is the system or group of the event. The <i>event</i> is the event to attach the histogram to. The <i>key</i> is a field of the event that will be used as the key(dimension) of the histogram. The <i>type</i> is the type of the <i>key</i>. See KEY TYPES below.</p>
<p><b>tracefs_hist_alloc_2d</b>() allocates a &quot;struct tracefs_hist&quot; descriptor of a two-dimensional histogram and returns the address of it. This descriptor must be freed by <b>tracefs_hist_free</b>(). The <i>tep</i> is a trace event handle (see <b>tracefs_local_events</b>(3)), that holds the <i>system</i> and <i>event</i> that the histogram will be attached to. The <i>system</i> is the system or group of the event. The <i>event</i> is the event to attach the histogram to. The <i>key1</i> is the first field of the event that will be used as the key(dimension) of the histogram. The <i>type1</i> is the type of the <i>key1</i>. See KEY TYPES below. The <i>key2</i> is the second field of the event that will be used as the key(dimension) of the histogram. The <i>type2</i> is the type of the <i>key2</i>. See KEY TYPES below.</p>
<p><b>tracefs_hist_alloc_nd</b>() allocates a &quot;struct tracefs_hist&quot; descriptor of an N-dimensional histogram and returns the address of it. This descriptor must be freed by <b>tracefs_hist_free</b>(). The <i>tep</i> is a trace event handle (see <b>tracefs_local_events</b>(3)), that holds the <i>system</i> and <i>event</i> that the histogram will be attached to. The <i>system</i> is the system or group of the event. The <i>event</i> is the event to attach the histogram to. The <i>axes</i> is an array of <i>key</i> / <i>type</i> pairs, defining the dimensions of the histogram.</p>
<p><b>tracefs_hist_alloc_nd_cnt</b>() will initialize a histogram descriptor that will be attached to the <i>system</i>/<i>event</i>. This only initializes the descriptor with the given <i>axes</i> keys as primaries. This only initializes the descriptor, it does not start the histogram in the kernel. The difference between this and <b>tracefs_hist_alloc_nd()</b> is that the <i>axes</i> parameter is of type <b>struct tracefs_hist_axis_cnt</b> and not <b>struct tracefs_hist_axis</b>.</p>
<p><b>tracefs_hist_free</b>() frees the <i>tracefs_hist</i> descriptor. Note, it does not stop or disable the running histogram if it was started. <b>tracefs_hist_destroy</b>() needs to be called to do so.</p>
<p><b>tracefs_hist_add_key</b>() Adds a secondary or tertiary key to the histogram. The key passed to <b>tracefs_hist_alloc_nd</b>() is the primary key of the histogram. The first time this function is called, it will add a secondary key (or two dimensional histogram). If this function is called again on the same histogram, it will add a <i>tertiary</i> key (or three dimensional histogram). The <i>hist</i> parameter is the histogram descriptor to add the <i>key</i> to. The <i>type</i> is the type of key to add (See KEY TYPES below).</p>
<p>The <b>tracefs_hist_add_key_cnt</b>() is the same as <b>tracefs_hist_add_key</b>() except that it allows to add a counter for the given type. Currently, there’s only the <b>buckets</b> type that requires a counter. When adding a key with the buckets type, <b>tracefs_hist_add_key</b>() is not sufficient, as the <b>buckets</b> type requires a counter or bucket size. Use <b>tracefs_hist_add_key_cnt</b>() when specifing a key that is broken up into buckets, and pass in the size of those buckets into <i>cnt</i>.</p>
<p><b>tracefs_hist_add_value</b>() will add a value to record. By default, the value is simply the &quot;hitcount&quot; of the number of times a instance of the histogram’s key was hit. The <i>hist</i> is the histogram descriptor to add the value to. The <i>value</i> is a field in the histogram to add to when an instance of the key is hit.</p> <h2>KEY TYPES</h2>
<p><b>tracefs_hist_alloc_nd</b>() and <b>tracefs_hist_add_key</b>() both add a key and requires that key to have a type. The types may be:</p>
<p><b>TRACEFS_HIST_KEY_NORMAL</b> or zero (0) which is to not modify the type.</p>
<p><b>TRACEFS_HIST_KEY_HEX</b> to display the key in hex.</p>
<p><b>TRACEFS_HIST_KEY_SYM</b> to display the key as a kernel symbol (if found). If the key is an address, this is useful as it will display the function names instead of just a number.</p>
<p><b>TRACEFS_HIST_KEY_SYM_OFFSET</b> similar to <b>TRACEFS_HIST_KEY_SYM</b> but will also include the offset of the function to match the exact address.</p>
<p><b>TRACEFS_HIST_KEY_SYSCALL</b> If the key is a system call &quot;id&quot; (the number passed from user space to the kernel to tell it what system call it is calling), then the name of the system call is displayed.</p>
<p><b>TRACEFS_HIST_KEY_EXECNAME</b> If &quot;common_pid&quot; is the key (the pid of the executing task), instead of showing the number, show the name of the running task.</p>
<p><b>TRACEFS_HIST_KEY_LOG</b> will display the key in a binary logarithmic scale.</p>
<p><b>TRACEFS_HIST_KEY_USECS</b> for use with &quot;common_timestamp&quot; or TRACEFS_HIST_TIMESTAMP, in which case it will show the timestamp in microseconds instead of nanoseconds.</p> <h2>RETURN VALUE</h2>
<p><b>tracefs_hist_alloc_nd</b>() returns an allocated histogram descriptor which must be freed by <b>tracefs_hist_free</b>() or NULL on error.</p>
<p>All the other functions return zero on success or -1 on error.</p>
<p>If <b>tracefs_hist_start</b>() returns an error, a message may be displayed in the kernel that can be retrieved by <b>tracefs_error_last()</b>.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdlib.h&gt;
#include &lt;ctype.h&gt;
#include &lt;unistd.h&gt;
#include &lt;tracefs.h&gt;
enum commands {
        START,
        PAUSE,
        CONT,
        RESET,
        DELETE,
        SHOW,
};
static void parse_system_event(char *group, char **system, char **event)
{
        *system = strtok(group, &quot;/&quot;);
        *event = strtok(NULL, &quot;/&quot;);
        if (!*event) {
                *event = *system;
                *system = NULL;
        }
}
static int parse_keys(char *keys, struct tracefs_hist_axis_cnt **axes)
{
        char *sav = NULL;
        char *key;
        int cnt = 0;
        for (key = strtok_r(keys, &quot;,&quot;, &amp;sav); key; key = strtok_r(NULL, &quot;,&quot;, &amp;sav)) {
                struct tracefs_hist_axis_cnt *ax;
                char *att;
                ax = realloc(*axes, sizeof(*ax) * (cnt + 2));
                if (!ax) {
                        perror(&quot;Failed to allocate axes&quot;);
                        exit(-1);
                }
                ax[cnt].key = key;
                ax[cnt].type = 0;
                ax[cnt + 1].key = NULL;
                ax[cnt + 1].type = 0;
                *axes = ax;
                att = strchr(key, '.');
                if (att) {
                        *att++ = '\0';
                        if (strcmp(att, &quot;hex&quot;) == 0)
                                ax[cnt].type = TRACEFS_HIST_KEY_HEX;
                        else if (strcmp(att, &quot;sym&quot;) == 0)
                                ax[cnt].type = TRACEFS_HIST_KEY_SYM;
                        else if (strcmp(att, &quot;sym_offset&quot;) == 0)
                                ax[cnt].type = TRACEFS_HIST_KEY_SYM_OFFSET;
                        else if (strcmp(att, &quot;syscall&quot;) == 0)
                                ax[cnt].type = TRACEFS_HIST_KEY_SYSCALL;
                        else if (strcmp(att, &quot;exec&quot;) == 0)
                                ax[cnt].type = TRACEFS_HIST_KEY_EXECNAME;
                        else if (strcmp(att, &quot;log&quot;) == 0)
                                ax[cnt].type = TRACEFS_HIST_KEY_LOG;
                        else if (strcmp(att, &quot;usecs&quot;) == 0)
                                ax[cnt].type = TRACEFS_HIST_KEY_USECS;
                        else if (strncmp(att, &quot;buckets&quot;, 7) == 0) {
                                if (att[7] != '=' &amp;&amp; !isdigit(att[8])) {
                                        fprintf(stderr, &quot;'buckets' key type requires '=&lt;size&gt;'\n&quot;);
                                        exit(-1);
                                }
                                ax[cnt].type = TRACEFS_HIST_KEY_BUCKETS;
                                ax[cnt].cnt = atoi(&amp;att[8]);
                        } else {
                                fprintf(stderr, &quot;Undefined attribute '%s'\n&quot;, att);
                                fprintf(stderr,&quot;  Acceptable attributes:\n&quot;);
                                fprintf(stderr,&quot;    hex, sym, sym_offset, syscall, exe, log, usecs\n&quot;);
                                exit(-1);
                        }
                }
                cnt++;
        }
        return cnt;
}
static void process_hist(enum commands cmd, const char *instance_name,
                         char *group, char *keys, char *vals, char *sort,
                         char *ascend, char *desc)
{
        struct tracefs_instance *instance = NULL;
        struct tracefs_hist *hist;
        struct tep_handle *tep;
        struct tracefs_hist_axis_cnt *axes = NULL;
        char *system;
        char *event;
        char *sav;
        char *val;
        int ret;
        int cnt;
        if (instance_name) {
                instance = tracefs_instance_create(instance_name);
                if (!instance) {
                        fprintf(stderr, &quot;Failed instance create\n&quot;);
                        exit(-1);
                }
        }
        tep = tracefs_local_events(NULL);
        if (!tep) {
                perror(&quot;Could not read events&quot;);
                exit(-1);
        }
        parse_system_event(group, &amp;system, &amp;event);
        if (cmd == SHOW) {
                char *content;
                content = tracefs_event_file_read(instance, system, event,
                                                  &quot;hist&quot;, NULL);
                if (!content) {
                        perror(&quot;Reading hist file&quot;);
                        exit(-1);
                }
                printf(&quot;%s\n&quot;, content);
                free(content);
                return;
        }
        if (!keys) {
                fprintf(stderr, &quot;Command needs -k option\n&quot;);
                exit(-1);
        }
        cnt = parse_keys(keys, &amp;axes);
        if (!cnt) {
                fprintf(stderr, &quot;No keys??\n&quot;);
                exit(-1);
        }
        /* buckets require the nd_cnt function */
        switch (cnt) {
        case 2:
                if (axes[1].type == TRACEFS_HIST_KEY_BUCKETS)
                        cnt = -1;
                /* fall through */
        case 1:
                if (axes[0].type == TRACEFS_HIST_KEY_BUCKETS)
                        cnt = -1;
        }
        /* Show examples of hist1d and hist2d */
        switch (cnt) {
        case 1:
                hist = tracefs_hist_alloc(tep, system, event,
                                          axes[0].key, axes[0].type);
                break;
        case 2:
                hist = tracefs_hist_alloc_2d(tep, system, event,
                                             axes[0].key, axes[0].type,
                                             axes[1].key, axes[1].type);
                break;
        default:
                /* Really, 1 and 2 could use this too */
                hist = tracefs_hist_alloc_nd_cnt(tep, system, event, axes);
        }
        if (!hist) {
                fprintf(stderr, &quot;Failed hist create\n&quot;);
                exit(-1);
        }
        if (vals) {
                sav = NULL;
                for (val = strtok_r(vals, &quot;,&quot;, &amp;sav); val; val = strtok_r(NULL, &quot;,&quot;, &amp;sav)) {
                        ret = tracefs_hist_add_value(hist, val);
                        if (ret) {
                                fprintf(stderr, &quot;Failed to add value %s\n&quot;, val);
                                exit(-1);
                        }
                }
        }
        if (sort) {
                sav = NULL;
                for (val = strtok_r(sort, &quot;,&quot;, &amp;sav); val; val = strtok_r(NULL, &quot;,&quot;, &amp;sav)) {
                        ret = tracefs_hist_add_sort_key(hist, val);
                        if (ret) {
                                fprintf(stderr, &quot;Failed to add sort key/val %s\n&quot;, val);
                                exit(-1);
                        }
                }
        }
        if (ascend) {
                sav = NULL;
                for (val = strtok_r(ascend, &quot;,&quot;, &amp;sav); val; val = strtok_r(NULL, &quot;,&quot;, &amp;sav)) {
                        ret = tracefs_hist_sort_key_direction(hist, val, TRACEFS_HIST_SORT_ASCENDING);
                        if (ret) {
                                fprintf(stderr, &quot;Failed to add ascending key/val %s\n&quot;, val);
                                exit(-1);
                        }
                }
        }
        if (desc) {
                sav = NULL;
                for (val = strtok_r(desc, &quot;,&quot;, &amp;sav); val; val = strtok_r(NULL, &quot;,&quot;, &amp;sav)) {
                        ret = tracefs_hist_sort_key_direction(hist, val, TRACEFS_HIST_SORT_DESCENDING);
                        if (ret) {
                                fprintf(stderr, &quot;Failed to add descending key/val %s\n&quot;, val);
                                exit(-1);
                        }
                }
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
        case SHOW:
                /* Show was already done */
                break;
        }
        if (ret)
                fprintf(stderr, &quot;Failed: command\n&quot;);
        exit(ret);
}
int main (int argc, char **argv, char **env)
{
        enum commands cmd;
        char *instance = NULL;
        char *cmd_str;
        char *event = NULL;
        char *keys = NULL;
        char *vals = NULL;
        char *sort = NULL;
        char *desc = NULL;
        char *ascend = NULL;
        if (argc &lt; 2) {
                fprintf(stderr, &quot;usage: %s command [-B instance][-e [system/]event][-k keys][-v vals][-s sort]\n&quot;, argv[0]);
                fprintf(stderr, &quot;      [-a ascending][-d descending]\n&quot;);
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
        for (;;) {
                int c;
                c = getopt(argc - 1, argv + 1, &quot;e:k:v:B:s:d:a:&quot;);
                if (c == -1)
                        break;
                switch (c) {
                case 'e':
                        event = optarg;
                        break;
                case 'k':
                        keys = optarg;
                        break;
                case 'v':
                        vals = optarg;
                        break;
                case 'B':
                        instance = optarg;
                        break;
                case 's':
                        sort = optarg;
                        break;
                case 'd':
                        desc = optarg;
                        break;
                case 'a':
                        ascend = optarg;
                        break;
                }
        }
        if (!event) {
                event = &quot;kmem/kmalloc&quot;;
                if (!keys)
                        keys = &quot;call_site.sym,bytes_req&quot;;
                if (!vals)
                        vals = &quot;bytes_alloc&quot;;
                if (!sort)
                        sort = &quot;bytes_req,bytes_alloc&quot;;
                if (!desc)
                        desc = &quot;bytes_alloc&quot;;
        }
        process_hist(cmd, instance, event, keys, vals, sort, ascend, desc);
}</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1), <b>tracefs_hist_pause</b>(3), <b>tracefs_hist_continue</b>(3), <b>tracefs_hist_reset</b>(3)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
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
