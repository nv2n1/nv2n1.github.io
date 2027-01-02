---
title: "tracefs_sql(3)"
name: "tracefs_sql"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_sql/"
description: "tracefs_sql – Create a synthetic event via an SQL statement"
---

<p>tracefs_sql – Create a synthetic event via an SQL statement</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
struct tracefs_synth *tracefs_sql(struct tep_handle *tep, const char *name,
                                        const char *sql_buffer, char **err);</code></pre><h2>DESCRIPTION</h2>
<p>Synthetic events are dynamically created events that attach two existing events together via one or more matching fields between the two events. It can be used to find the latency between the events, or to simply pass fields of the first event on to the second event to display as one event.</p>
<p>The Linux kernel interface to create synthetic events is complex, and there needs to be a better way to create synthetic events that is easy and can be understood via existing technology.</p>
<p>If you think of each event as a table, where the fields are the column of the table and each instance of the event as a row, you can understand how SQL can be used to attach two events together and form another event (table). Utilizing the SQL <b>SELECT</b> <b>FROM</b> <b>JOIN</b> <b>ON</b> [ <b>WHERE</b> ] syntax, a synthetic event can easily be created from two different events.</p>
<p>For simple SQL queries to make a histogram instead of a synthetic event, see HISTOGRAMS below.</p>
<p><b>tracefs_sql</b>() takes in a <i>tep</i> handler (See <i>tep_local_events</i>(3)) that is used to verify the events within the <i>sql_buffer</i> expression. The <i>name</i> is the name of the synthetic event to create. If <i>err</i> points to an address of a string, it will be filled with a detailed message on any type of parsing error, including fields that do not belong to an event, or if the events or fields are not properly compared.</p>
<p>The example program below is a fully functional parser where it will create a synthetic event from a SQL syntax passed in via the command line or a file.</p>
<p>The SQL format is as follows:</p>
<p><b>SELECT</b> &lt;fields&gt; <b>FROM</b> &lt;start-event&gt; <b>JOIN</b> &lt;end-event&gt; <b>ON</b> &lt;matching-fields&gt; <b>WHERE</b> &lt;filter&gt;</p>
<p>Note, although the examples show the SQL commands in uppercase, they are not required to be so. That is, you can use &quot;SELECT&quot; or &quot;select&quot; or &quot;sElEct&quot;.</p>
<p>For example:</p>
 <pre>SELECT syscalls.sys_enter_read.fd, syscalls.sys_exit_read.ret FROM syscalls.sys_enter_read
   JOIN syscalls.sys_exit_read
   ON syscalls.sys_enter_read.common_pid = syscalls.sys_exit_write.common_pid</pre> <p>Will create a synthetic event that with the fields:</p>
 <pre>u64 fd; s64 ret;</pre> <p>Because the function takes a <i>tep</i> handle, and usually all event names are unique, you can leave off the system (group) name of the event, and <b>tracefs_sql</b>() will discover the system for you.</p>
<p>That is, the above statement would work with:</p>
 <pre>SELECT sys_enter_read.fd, sys_exit_read.ret FROM sys_enter_read JOIN sys_exit_read
   ON sys_enter_read.common_pid = sys_exit_write.common_pid</pre> <p>The <b>AS</b> keyword can be used to name the fields as well as to give an alias to the events, such that the above can be simplified even more as:</p>
 <pre>SELECT start.fd, end.ret FROM sys_enter_read AS start JOIN sys_exit_read AS end ON start.common_pid = end.common_pid</pre> <p>The above aliases <i>sys_enter_read</i> as <b>start</b> and <i>sys_exit_read</i> as <b>end</b> and uses those aliases to reference the event throughout the statement.</p>
<p>Using the <b>AS</b> keyword in the selection portion of the SQL statement will define what those fields will be called in the synthetic event.</p>
 <pre>SELECT start.fd AS filed, end.ret AS return FROM sys_enter_read AS start JOIN sys_exit_read AS end
   ON start.common_pid = end.common_pid</pre> <p>The above labels the <i>fd</i> of <i>start</i> as <b>filed</b> and the <i>ret</i> of <i>end</i> as <b>return</b> where the synthetic event that is created will now have the fields:</p>
 <pre>u64 filed; s64 return;</pre> <p>The fields can also be calculated with results passed to the synthetic event:</p>
 <pre>select start.truesize, end.len, (start.truesize - end.len) as diff from napi_gro_receive_entry as start
   JOIN netif_receive_skb as end ON start.skbaddr = end.skbaddr</pre> <p>Which would show the <b>truesize</b> of the <i>napi_gro_receive_entry</i> event, the actual <i>len</i> of the content, shown by the <i>netif_receive_skb</i>, and the delta between the two and expressed by the field <b>diff</b>.</p>
<p>The code also supports recording the timestamps at either event, and performing calculations on them. For wakeup latency, you have:</p>
 <pre>select start.pid, (end.TIMESTAMP_USECS - start.TIMESTAMP_USECS) as lat from sched_waking as start
   JOIN sched_switch as end ON start.pid = end.next_pid</pre> <p>The above will create a synthetic event that records the <i>pid</i> of the task being woken up, and the time difference between the <i>sched_waking</i> event and the <i>sched_switch</i> event. The <b>TIMESTAMP_USECS</b> will truncate the time down to microseconds as the timestamp usually recorded in the tracing buffer has nanosecond resolution. If you do not want that truncation, use <b>TIMESTAMP</b> instead of <b>TIMESTAMP_USECS</b>.</p>
<p>Because it is so common to have:</p>
 <pre>   (end.TIMESTAMP_USECS - start.TIMESTAMP_USECS)</pre> <p>The above can be represented with <b>TIMESTAMP_DELTA_USECS</b> or if nanoseconds are OK, you can use <b>TIMESTAMP_DELTA</b>. That is, the previous select can also be represented by:</p>
 <pre>select start.pid, TIMESTAMP_DELTA_USECS as lat from sched_waking as start JOIN sched_switch as end ON start.pid = end.next_pid</pre> <p>Finally, the <b>WHERE</b> clause can be added, that will let you add filters on either or both events.</p>
 <pre>select start.pid, (end.TIMESTAMP_USECS - start.TIMESTAMP_USECS) as lat from sched_waking as start
   JOIN sched_switch as end ON start.pid = end.next_pid
   WHERE start.prio &lt; 100 &amp;&amp; (!(end.prev_pid &lt; 1 || end.prev_prio &gt; 100) || end.prev_pid == 0)</pre> <p><b>NOTE</b></p>
<p>Although both events can be used together in the <b>WHERE</b> clause, they must not be mixed outside the top most &quot;&amp;&amp;&quot; statements. You can not OR (||) the events together, where a filter of one event is OR’d to a filter of the other event. This does not make sense, as the synthetic event requires both events to take place to be recorded. If one is filtered out, then the synthetic event does not execute.</p>
 <pre>select start.pid, (end.TIMESTAMP_USECS - start.TIMESTAMP_USECS) as lat from sched_waking as start
   JOIN sched_switch as end ON start.pid = end.next_pid
   WHERE start.prio &lt; 100 &amp;&amp; end.prev_prio &lt; 100</pre> <p>The above is valid.</p>
<p>Where as the below is not.</p>
 <pre>select start.pid, (end.TIMESTAMP_USECS - start.TIMESTAMP_USECS) as lat from sched_waking as start
   JOIN sched_switch as end ON start.pid = end.next_pid
   WHERE start.prio &lt; 100 || end.prev_prio &lt; 100</pre> <p>If the kernel supports it, you can pass around a stacktrace between events.</p>
 <pre>select start.prev_pid as pid, (end.TIMESTAMP_USECS - start.TIMESTAMP_USECS) as delta, start.STACKTRACE as stack
   FROM sched_switch as start JOIN sched_switch as end ON start.prev_pid = end.next_pid
   WHERE start.prev_state == 2</pre> <p>The above will record a stacktrace when a task is in the UNINTERRUPTIBLE (blocked) state, and trigger the synthetic event when it is scheduled back in, recording the time delta that it was blocked for. It will record the stacktrace of where it was when it scheduled out along with the delta.</p> <h2>KEYWORDS AS EVENT FIELDS</h2>
<p>In some cases, an event may have a keyword. For example, regcache_drop_region has &quot;from&quot; as a field and the following will not work</p>
 <pre>  select from from regcache_drop_region</pre> <p>In such cases, add a backslash to the conflicting field, and this will tell the parser that the &quot;from&quot; is a field and not a keyword:</p>
 <pre>  select \from from regcache_drop_region</pre> <h2>HISTOGRAMS</h2>
<p>Simple SQL statements without the <b>JOIN</b> <b>ON</b> may also be used, which will create a histogram instead. When doing this, the struct tracefs_hist descriptor can be retrieved from the returned synthetic event descriptor via the <b>tracefs_synth_get_start_hist</b>(3).</p>
<p>In order to utilize the histogram types (see xxx) the CAST command of SQL can be used.</p>
<p>That is:</p>
 <pre>  select CAST(common_pid AS comm), CAST(id AS syscall) FROM sys_enter</pre> <p>Which produces:</p>
 <pre> # echo 'hist:keys=common_pid.execname,id.syscall' &gt; events/raw_syscalls/sys_enter/trigger
 # cat events/raw_syscalls/sys_enter/hist
{ common_pid: bash            [     18248], id: sys_setpgid                   [109] } hitcount:          1
{ common_pid: sendmail        [      1812], id: sys_read                      [  0] } hitcount:          1
{ common_pid: bash            [     18247], id: sys_getpid                    [ 39] } hitcount:          1
{ common_pid: bash            [     18247], id: sys_dup2                      [ 33] } hitcount:          1
{ common_pid: gmain           [     13684], id: sys_inotify_add_watch         [254] } hitcount:          1
{ common_pid: cat             [     18247], id: sys_access                    [ 21] } hitcount:          1
{ common_pid: bash            [     18248], id: sys_getpid                    [ 39] } hitcount:          1
{ common_pid: cat             [     18247], id: sys_fadvise64                 [221] } hitcount:          1
{ common_pid: sendmail        [      1812], id: sys_openat                    [257] } hitcount:          1
{ common_pid: less            [     18248], id: sys_munmap                    [ 11] } hitcount:          1
{ common_pid: sendmail        [      1812], id: sys_close                     [  3] } hitcount:          1
{ common_pid: gmain           [      1534], id: sys_poll                      [  7] } hitcount:          1
{ common_pid: bash            [     18247], id: sys_execve                    [ 59] } hitcount:          1</pre> <p>Note, string fields may not be cast.</p>
<p>The possible types to cast to are:</p>
<p><b>HEX</b> - convert the value to use hex and not decimal</p>
<p><b>SYM</b> - convert a pointer to symbolic (kallsyms values)</p>
<p><b>SYM-OFFSET</b> - convert a pointer to symbolic and include the offset.</p>
<p><b>SYSCALL</b> - convert the number to the mapped system call name</p>
<p><b>EXECNAME</b> or <b>COMM</b> - can only be used with the common_pid field. Will show the task name of the process.</p>
<p><b>LOG</b> or <b>LOG2</b> - bucket the key values in a log 2 values (1, 2, 3-4, 5-8, 9-16, 17-32, ...)</p>
<p>The above fields are not case sensitive, and &quot;LOG2&quot; works as good as &quot;log&quot;.</p>
<p>A special CAST to <i>COUNTER</i> or <i>COUNTER</i> will make the field a value and not a key. For example:</p>
 <pre>  SELECT common_pid, CAST(bytes_req AS _COUNTER_) FROM kmalloc</pre> <p>Which will create</p>
 <pre>  echo 'hist:keys=common_pid:vals=bytes_req' &gt; events/kmem/kmalloc/trigger
  cat events/kmem/kmalloc/hist
{ common_pid:       1812 } hitcount:          1  bytes_req:         32
{ common_pid:       9111 } hitcount:          2  bytes_req:        272
{ common_pid:       1768 } hitcount:          3  bytes_req:       1112
{ common_pid:          0 } hitcount:          4  bytes_req:        512
{ common_pid:      18297 } hitcount:         11  bytes_req:       2004</pre> <h2>RETURN VALUE</h2>
<p>Returns 0 on success and -1 on failure. On failure, if <i>err</i> is defined, it will be allocated to hold a detailed description of what went wrong if it the error was caused by a parsing error, or that an event, field does not exist or is not compatible with what it was combined with.</p> <h2>CREATE A TOOL</h2>
<p>The below example is a functional program that can be used to parse SQL commands into synthetic events.</p>
 <pre>   man tracefs_sql | sed -ne '/^EXAMPLE/,/FILES/ { /EXAMPLE/d ; /FILES/d ; p}' &gt; sqlhist.c
   gcc -o sqlhist sqlhist.c `pkg-config --cflags --libs libtracefs`</pre> <p>Then you can run the above examples:</p>
 <pre>  sudo ./sqlhist 'select start.pid, (end.TIMESTAMP_USECS - start.TIMESTAMP_USECS) as lat from sched_waking as start
                  JOIN sched_switch as end ON start.pid = end.next_pid
                  WHERE start.prio &lt; 100 || end.prev_prio &lt; 100'</pre> <h2>EXAMPLE</h2> <pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;stdarg.h&gt;
#include &lt;string.h&gt;
#include &lt;errno.h&gt;
#include &lt;unistd.h&gt;
#include &lt;tracefs.h&gt;
static void usage(char **argv)
{
        fprintf(stderr, &quot;usage: %s [-ed][-n name][-s][-S fields][-m var][-c var][-T][-t dir][-f file | sql-command-line]\n&quot;
                &quot;  -n name - name of synthetic event 'Anonymous' if left off\n&quot;
                &quot;  -t dir - use dir instead of /sys/kernel/tracing\n&quot;
                &quot;  -e - execute the commands to create the synthetic event\n&quot;
                &quot;  -m - trigger the action when var is a new max.\n&quot;
                &quot;  -c - trigger the action when var changes.\n&quot;
                &quot;  -s - used with -m or -c to do a snapshot of the tracing buffer\n&quot;
                &quot;  -S - used with -m or -c to save fields of the end event (comma deliminated)\n&quot;
                &quot;  -T - used with -m or -c to do both a snapshot and a trace\n&quot;
                &quot;  -f file - read sql lines from file otherwise from the command line\n&quot;
                &quot;            if file is '-' then read from standard input.\n&quot;,
                argv[0]);
        exit(-1);
}
enum action {
        ACTION_DEFAULT          = 0,
        ACTION_SNAPSHOT         = (1 &lt;&lt; 0),
        ACTION_TRACE            = (1 &lt;&lt; 1),
        ACTION_SAVE             = (1 &lt;&lt; 2),
        ACTION_MAX              = (1 &lt;&lt; 3),
        ACTION_CHANGE           = (1 &lt;&lt; 4),
};
#define ACTIONS ((ACTION_MAX - 1))
static int do_sql(const char *instance_name,
                  const char *buffer, const char *name, const char *var,
                  const char *trace_dir, bool execute, int action,
                  char **save_fields)
{
        struct tracefs_synth *synth;
        struct tep_handle *tep;
        struct trace_seq seq;
        enum tracefs_synth_handler handler;
        char *err;
        int ret;
        if ((action &amp; ACTIONS) &amp;&amp; !var) {
                fprintf(stderr, &quot;Error: -s, -S and -T not supported without -m or -c&quot;);
                exit(-1);
        }
        if (!name)
                name = &quot;Anonymous&quot;;
        trace_seq_init(&amp;seq);
        tep = tracefs_local_events(trace_dir);
        if (!tep) {
                if (!trace_dir)
                        trace_dir = &quot;tracefs directory&quot;;
                perror(trace_dir);
                exit(-1);
        }
        synth = tracefs_sql(tep, name, buffer, &amp;err);
        if (!synth) {
                perror(&quot;Failed creating synthetic event!&quot;);
                if (err)
                        fprintf(stderr, &quot;%s&quot;, err);
                free(err);
                exit(-1);
        }
        if (tracefs_synth_complete(synth)) {
                if (var) {
                        if (action &amp; ACTION_MAX)
                                handler = TRACEFS_SYNTH_HANDLE_MAX;
                        else
                                handler = TRACEFS_SYNTH_HANDLE_CHANGE;
                        if (action &amp; ACTION_SAVE) {
                                ret = tracefs_synth_save(synth, handler, var, save_fields);
                                if (ret &lt; 0) {
                                        err = &quot;adding save&quot;;
                                        goto failed_action;
                                }
                        }
                        if (action &amp; ACTION_TRACE) {
                                /*
                                 * By doing the trace before snapshot, it will be included
                                 * in the snapshot.
                                 */
                                ret = tracefs_synth_trace(synth, handler, var);
                                if (ret &lt; 0) {
                                        err = &quot;adding trace&quot;;
                                        goto failed_action;
                                }
                        }
                        if (action &amp; ACTION_SNAPSHOT) {
                                ret = tracefs_synth_snapshot(synth, handler, var);
                                if (ret &lt; 0) {
                                        err = &quot;adding snapshot&quot;;
 failed_action:
                                        perror(err);
                                        if (errno == ENODEV)
                                                fprintf(stderr, &quot;ERROR: '%s' is not a variable\n&quot;,
                                                        var);
                                        exit(-1);
                                }
                        }
                }
                tracefs_synth_echo_cmd(&amp;seq, synth);
                if (execute) {
                        ret = tracefs_synth_create(synth);
                        if (ret &lt; 0) {
                                fprintf(stderr, &quot;%s\n&quot;, tracefs_error_last(NULL));
                                exit(-1);
                        }
                }
        } else {
                struct tracefs_instance *instance = NULL;
                struct tracefs_hist *hist;
                hist = tracefs_synth_get_start_hist(synth);
                if (!hist) {
                        perror(&quot;get_start_hist&quot;);
                        exit(-1);
                }
                if (instance_name) {
                        if (execute)
                                instance = tracefs_instance_create(instance_name);
                        else
                                instance = tracefs_instance_alloc(trace_dir,
                                                                  instance_name);
                        if (!instance) {
                                perror(&quot;Failed to create instance&quot;);
                                exit(-1);
                        }
                }
                tracefs_hist_echo_cmd(&amp;seq, instance, hist, 0);
                if (execute) {
                        ret = tracefs_hist_start(instance, hist);
                        if (ret &lt; 0) {
                                fprintf(stderr, &quot;%s\n&quot;, tracefs_error_last(instance));
                                exit(-1);
                        }
                }
        }
        tracefs_synth_free(synth);
        trace_seq_do_printf(&amp;seq);
        trace_seq_destroy(&amp;seq);
        return 0;
}
int main (int argc, char **argv)
{
        char *trace_dir = NULL;
        char *buffer = NULL;
        char buf[BUFSIZ];
        int buffer_size = 0;
        const char *file = NULL;
        const char *instance = NULL;
        bool execute = false;
        char **save_fields = NULL;
        const char *name;
        const char *var;
        int action = 0;
        char *tok;
        FILE *fp;
        size_t r;
        int c;
        int i;
        for (;;) {
                c = getopt(argc, argv, &quot;ht:f:en:m:c:sS:TB:&quot;);
                if (c == -1)
                        break;
                switch(c) {
                case 'h':
                        usage(argv);
                case 't':
                        trace_dir = optarg;
                        break;
                case 'f':
                        file = optarg;
                        break;
                case 'e':
                        execute = true;
                        break;
                case 'm':
                        action |= ACTION_MAX;
                        var = optarg;
                        break;
                case 'c':
                        action |= ACTION_CHANGE;
                        var = optarg;
                        break;
                case 's':
                        action |= ACTION_SNAPSHOT;
                        break;
                case 'S':
                        action |= ACTION_SAVE;
                        tok = strtok(optarg, &quot;,&quot;);
                        while (tok) {
                                save_fields = tracefs_list_add(save_fields, tok);
                                tok = strtok(NULL, &quot;,&quot;);
                        }
                        if (!save_fields) {
                                perror(optarg);
                                exit(-1);
                        }
                        break;
                case 'T':
                        action |= ACTION_TRACE | ACTION_SNAPSHOT;
                        break;
                case 'B':
                        instance = optarg;
                        break;
                case 'n':
                        name = optarg;
                        break;
                }
        }
        if ((action &amp; (ACTION_MAX|ACTION_CHANGE)) == (ACTION_MAX|ACTION_CHANGE)) {
                fprintf(stderr, &quot;Can not use both -m and -c together\n&quot;);
                exit(-1);
        }
        if (file) {
                if (!strcmp(file, &quot;-&quot;))
                        fp = stdin;
                else
                        fp = fopen(file, &quot;r&quot;);
                if (!fp) {
                        perror(file);
                        exit(-1);
                }
                while ((r = fread(buf, 1, BUFSIZ, fp)) &gt; 0) {
                        buffer = realloc(buffer, buffer_size + r + 1);
                        strncpy(buffer + buffer_size, buf, r);
                        buffer_size += r;
                }
                fclose(fp);
                if (buffer_size)
                        buffer[buffer_size] = '\0';
        } else if (argc == optind) {
                usage(argv);
        } else {
                for (i = optind; i &lt; argc; i++) {
                        r = strlen(argv[i]);
                        buffer = realloc(buffer, buffer_size + r + 2);
                        if (i != optind)
                                buffer[buffer_size++] = ' ';
                        strcpy(buffer + buffer_size, argv[i]);
                        buffer_size += r;
                }
        }
        do_sql(instance, buffer, name, var, trace_dir, execute, action, save_fields);
        free(buffer);
        return 0;
}</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sqlhist/">sqlhist</a></b>(1), <b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1), <b>tracefs_synth_init</b>(3), <b>tracefs_synth_add_match_field</b>(3), <b>tracefs_synth_add_compare_field</b>(3), <b>tracefs_synth_add_start_field</b>(3), <b>tracefs_synth_add_end_field</b>(3), <b>tracefs_synth_append_start_filter</b>(3), <b>tracefs_synth_append_end_filter</b>(3), <b>tracefs_synth_create</b>(3), <b>tracefs_synth_destroy</b>(3), <b>tracefs_synth_free</b>(3), <b>tracefs_synth_echo_cmd</b>(3), <b>tracefs_hist_alloc</b>(3), <b>tracefs_hist_alloc_2d</b>(3), <b>tracefs_hist_alloc_nd</b>(3), <b>tracefs_hist_free</b>(3), <b>tracefs_hist_add_key</b>(3), <b>tracefs_hist_add_value</b>(3), <b>tracefs_hist_add_name</b>(3), <b>tracefs_hist_start</b>(3), <b>tracefs_hist_destory</b>(3), <b>tracefs_hist_add_sort_key</b>(3), <b>tracefs_hist_sort_key_direction</b>(3)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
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
