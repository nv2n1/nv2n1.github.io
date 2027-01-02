---
title: "tracefs_hist_sort_key_direction(3)"
name: "tracefs_hist_sort_key_direction"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_hist_sort_key_direction/"
description: "tracefs_hist_sort_key_direction – Update and describe an event histogram"
---

<p>tracefs_hist_add_sort_key, tracefs_hist_set_sort_key, tracefs_hist_sort_key_direction, tracefs_hist_add_name, tracefs_hist_append_filter, tracefs_hist_echo_cmd, tracefs_hist_command, tracefs_hist_get_name, tracefs_hist_get_event, tracefs_hist_get_system - Update and describe an event histogram</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
int tracefs_hist_add_sort_key(struct tracefs_hist *hist,
                              const char *sort_key);
int tracefs_hist_set_sort_key(struct tracefs_hist *hist,
                              const char *sort_key, ...);
int tracefs_hist_sort_key_direction(struct tracefs_hist *hist,
                                    const char *sort_key,
                                    enum tracefs_hist_sort_direction dir);
int tracefs_hist_add_name(struct tracefs_hist *hist, const char *name);
int tracefs_hist_append_filter(struct tracefs_hist *hist,
                               enum tracefs_filter type,
                               const char *field,
                               enum tracefs_compare compare,
                               const char *val);
int tracefs_hist_echo_cmd(struct trace_seq *s, struct tracefs_instance *instance,
                          struct tracefs_hist *hist,
                          enum tracefs_hist_command command);
int tracefs_hist_command(struct tracefs_instance *instance,
                         struct tracefs_hist *hist,
                         enum tracefs_hist_command command);
const char *tracefs_hist_get_name(struct tracefs_hist *hist);
const char *tracefs_hist_get_event(struct tracefs_hist *hist);
const char *tracefs_hist_get_system(struct tracefs_hist *hist);</code></pre><h2>DESCRIPTION</h2>
<p>Event histograms are created by the trigger file in the event directory. The syntax can be complex and difficult to get correct. This API handles the syntax, and facilitates the creation and interaction with the event histograms. See <b>https://www.kernel.org/doc/html/latest/trace/histogram.html</b> for more information.</p>
<p><b>tracefs_hist_add_sort_key</b>() will add a key to sort on. The <i>hist</i> is the histogram descriptor to add the sort key to. The <i>sort_key</i> is a string that must match either an already defined key of the histogram, or an already defined value. If <i>hist</i> already has sorting keys (previously added) the new <i>sort_key</i> will have lower priority(be secondary or so on) when sorting.</p>
<p><b>tracefs_hist_set_sort_key</b>() will reset the list of key to sort on. The <i>hist</i> is the histogram descriptor to reset the sort key to. The <i>sort_key</i> is a string that must match either an already defined key of the histogram, or an already defined value. Multiple sort keys may be added to denote a secondary, sort order and so on, but all sort keys must match an existing key or value, or be TRACEFS_HIST_HITCOUNT. The last parameter of <b>tracefs_hist_add_sort_key</b>() must be NULL.</p>
<p><b>tracefs_hist_sort_key_direction</b>() allows to change the direction of an existing sort key of <i>hist</i>. The <i>sort_key</i> is the sort key to change, and <i>dir</i> can be either TRACEFS_HIST_SORT_ASCENDING or TRACEFS_HIST_SORT_DESCENDING, to make the direction of the sort key either ascending or descending respectively.</p>
<p><b>tracefs_hist_add_name</b>() adds a name to a histogram. A histogram may be named and if the name matches between more than one event, and they have compatible keys, the multiple histograms with the same name will be merged into a single histogram (shown by either event’s hist file). The <i>hist</i> is the histogram to name, and the <i>name</i> is the name to give it.</p>
<p><b>tracefs_hist_append_filter</b>() creates a filter or appends to it for the histogram event. Depending on <i>type</i>, it will build a string of tokens for parenthesis or logic statements, or it may add a comparison of <i>field</i> to <i>val</i> based on <i>compare</i>.</p>
<p>If <i>type</i> is: <b>TRACEFS_FILTER_COMPARE</b> - See below <b>TRACEFS_FILTER_AND</b> - Append &quot;&amp;&amp;&quot; to the filter <b>TRACEFS_FILTER_OR</b> - Append &quot;||&quot; to the filter <b>TRACEFS_FILTER_NOT</b> - Append &quot;!&quot; to the filter <b>TRACEFS_FILTER_OPEN_PAREN</b> - Append &quot;(&quot; to the filter <b>TRACEFS_FILTER_CLOSE_PAREN</b> - Append &quot;)&quot; to the filter</p>
<p><i>field</i>, <i>compare</i>, and <i>val</i> are ignored unless <i>type</i> is equal to <b>TRACEFS_FILTER_COMPARE</b>, then <i>compare</i> will be used for the following:</p>
<p><b>TRACEFS_COMPARE_EQ</b> - <i>field</i> == <i>val</i></p>
<p><b>TRACEFS_COMPARE_NE</b> - <i>field</i> != <i>val</i></p>
<p><b>TRACEFS_COMPARE_GT</b> - <i>field</i> &gt; <i>val</i></p>
<p><b>TRACEFS_COMPARE_GE</b> - <i>field</i> &gt;= <i>val</i></p>
<p><b>TRACEFS_COMPARE_LT</b> - <i>field</i> &lt; <i>val</i></p>
<p><b>TRACEFS_COMPARE_LE</b> - <i>field</i> &lt;= <i>val</i></p>
<p><b>TRACEFS_COMPARE_RE</b> - <i>field</i> ~ &quot;<i>val</i>&quot; : where <i>field</i> is a string.</p>
<p><b>TRACEFS_COMPARE_AND</b> - <i>field</i> &amp; <i>val</i> : where <i>field</i> is a flags field.</p>
<p><b>trace_hist_echo_cmd</b>() prints the commands needed to create the given histogram in the given <i>instance</i>, or NULL for the top level, into the <i>seq</i>. The command that is printed is described by <i>command</i> and shows the functionality that would be done by <b>tracefs_hist_command</b>(3).</p>
<p><b>tracefs_hist_command</b>() is called to process a command on the histogram <i>hist</i> for its event in the given <i>instance</i>, or NULL for the top level. The <i>cmd</i> can be one of:</p>
<p><b>TRACEFS_HIST_CMD_START</b> or zero to start execution of the histogram.</p>
<p><b>TRACEFS_HIST_CMD_PAUSE</b> to pause the given histogram.</p>
<p><b>TRACEFS_HIST_CMD_CONT</b> to continue a paused histogram.</p>
<p><b>TRACEFS_HIST_CMD_CLEAR</b> to reset the values of a histogram.</p>
<p><b>TRACEFS_HIST_CMD_DESTROY</b> to destroy the histogram (undo a START).</p>
<p>The below functions are wrappers to tracefs_hist_command() to make the calling conventions a bit easier to understand what is happening.</p> <h2>KEY TYPES</h2>
<p><b>tracefs_hist_alloc_nd</b>() and <b>tracefs_hist_add_key</b>() both add a key and requires that key to have a type. The types may be:</p>
<p><b>TRACEFS_HIST_KEY_NORMAL</b> or zero (0) which is to not modify the type.</p>
<p><b>TRACEFS_HIST_KEY_HEX</b> to display the key in hex.</p>
<p><b>TRACEFS_HIST_KEY_SYM</b> to display the key as a kernel symbol (if found). If the key is an address, this is useful as it will display the function names instead of just a number.</p>
<p><b>TRACEFS_HIST_KEY_SYM_OFFSET</b> similar to <b>TRACEFS_HIST_KEY_SYM</b> but will also include the offset of the function to match the exact address.</p>
<p><b>TRACEFS_HIST_KEY_SYSCALL</b> If the key is a system call &quot;id&quot; (the number passed from user space to the kernel to tell it what system call it is calling), then the name of the system call is displayed.</p>
<p><b>TRACEFS_HIST_KEY_EXECNAME</b> If &quot;common_pid&quot; is the key (the pid of the executing task), instead of showing the number, show the name of the running task.</p>
<p><b>TRACEFS_HIST_KEY_LOG</b> will display the key in a binary logarithmic scale.</p>
<p><b>TRACEFS_HIST_KEY_USECS</b> for use with &quot;common_timestamp&quot; or TRACEFS_HIST_TIMESTAMP, in which case it will show the timestamp in microseconds instead of nanoseconds.</p> <h2>RETURN VALUE</h2>
<p><b>tracefs_hist_get_name</b>() returns the name of the histogram or NULL on error. The returned string belongs to the histogram object and is freed with the histogram by <b>tracefs_hist_free</b>().</p>
<p><b>tracefs_hist_get_event</b>() returns the event name of the histogram or NULL on error. The returned string belongs to the histogram object and is freed with the histogram by <b>tracefs_hist_free</b>().</p>
<p><b>tracefs_hist_get_system</b>() returns the system name of the histogram or NULL on error. The returned string belongs to the histogram object and is freed with the histogram by <b>tracefs_hist_free</b>().</p>
<p><b>tracefs_hist_alloc_nd</b>() returns an allocated histogram descriptor which must be freed by <b>tracefs_hist_free</b>() or NULL on error.</p>
<p><b>tracefs_hist_get_name</b>(), <b>tracefs_hist_get_event</b>() and <b>tracefs_hist_get_system</b>() return strings owned by the histogram object.</p>
<p>All the other functions return zero on success or -1 on error.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdlib.h&gt;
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
static int parse_keys(char *keys, struct tracefs_hist_axis **axes)
{
        char *sav = NULL;
        char *key;
        int cnt = 0;
        for (key = strtok_r(keys, &quot;,&quot;, &amp;sav); key; key = strtok_r(NULL, &quot;,&quot;, &amp;sav)) {
                struct tracefs_hist_axis *ax;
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
                        else {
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
        struct tracefs_hist_axis *axes = NULL;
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
                hist = tracefs_hist_alloc_nd(tep, system, event, axes);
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
