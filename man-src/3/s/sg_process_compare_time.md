---
title: "sg_process_compare_time(3)"
name: "sg_process_compare_time"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sg_process_compare_time/"
description: "sg_process_compare_time – get process statistics"
---

<p>sg_get_process_stats, sg_get_process_stats_r, sg_get_process_count, sg_get_process_count_of, sg_get_process_count_r, sg_free_process_count, sg_process_compare_name, sg_process_compare_pid, sg_process_compare_uid, sg_process_compare_gid, sg_process_compare_size, sg_process_compare_res, sg_process_compare_cpu, sg_process_compare_time - get process statistics</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;statgrab.h&gt;
sg_process_stats *sg_get_process_stats
(size_t *entries);
sg_process_stats *sg_get_process_stats_r
(size_t *entries);
sg_error sg_free_process_stats
(sg_process_stats *data);
sg_process_count *sg_get_process_count
(void);
sg_process_count *sg_get_process_count_of
(sg_process_count_source pcs);
sg_process_count *sg_get_process_count_r
(sg_process_stats const *whereof);
sg_error sg_free_process_count
(sg_process_count *data);
int sg_process_compare_name
(const void *va, const void *vb);
int sg_process_compare_pid
(const void *va, const void *vb);
int sg_process_compare_uid
(const void *va, const void *vb);
int sg_process_compare_gid
(const void *va, const void *vb);
int sg_process_compare_size
(const void *va, const void *vb);
int sg_process_compare_res
(const void *va, const void *vb);
int sg_process_compare_cpu
(const void *va, const void *vb);
int sg_process_compare_time
(const void *va, const void *vb);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sg_get_process_stats</b> functions provide statistics about the currently running processes. Both functions, <b>sg_get_process_stats</b>() and <b>sg_get_process_stats_r</b>(), take an optional entries parameter, which points (when given) to a size_t to take the number of returned vector entries.</p>
<p>The functions <b>sg_get_process_count_of</b>() and <b>sg_get_process_count_r</b>() provide an aggregated view of the process table - they deliver the amount of processes per process state. The <b>sg_get_process_count</b>() is in fact a preprocessor macro for backward compatibility and calls <b>sg_get_process_count_of</b>() with the parameter pcs of sg_entire_process_count to emulate the behavior until 0.17.</p>
<p><b>API Shortcut</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="border-right-style: solid;">function</td> <td style="border-right-style: solid;">returns</td> <td>data owner</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_process_stats</td> <td style="border-right-style: solid;">sg_process_stats *</td> <td>libstatgrab (thread local)</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_process_stats_r</td> <td style="border-right-style: solid;">sg_process_stats *</td> <td>caller</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_process_count_of</td> <td style="border-right-style: solid;">sg_process_count *</td> <td>libstatgrab (thread local)</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_process_count_r</td> <td style="border-right-style: solid;">sg_process_count *</td> <td>caller</td> </tr>
</table>
<p>The sg_process_stats vectors received from <b>sg_get_process_stats_r</b>() or the sg_process_count summaries received from <b>sg_get_process_count_r</b> must be freed using <b>sg_free_process_stats</b>() or <b>sg_free_process_count</b>(), respectively. The caller is responsible for doing it when the data isn't needed any more.</p>
<p><b>sg_process_compare_name</b> <br/> <b>sg_process_compare_pid</b> <br/> <b>sg_process_compare_uid</b> <br/> <b>sg_process_compare_gid</b> <br/> <b>sg_process_compare_size</b> <br/> <b>sg_process_compare_res</b> <br/> <b>sg_process_compare_cpu</b> <br/> <b>sg_process_compare_time</b></p>
<p>These functions compare two sg_process_stats entries, and return an int to represent which one is greater. The main use of these functions is to be passed to qsort to sort the sg_process_stats by the given type.</p>
<p><b>Example</b></p>

<pre>size_t entries;
sg_process_stats *proc_stats = NULL;
while( NULL != ( proc_stats = sg_get_process_stats_r(&amp;entries) ) ) {
    /* order entries by comparing the process identifier */
    qsort( proc_stats, entries, sizeof(proc_stats[0]), &amp;sg_process_compare_pid );
    show_proc_stats( proc_stats );
    sg_free_process_stats( proc_stats );
}
        </pre> <h2>RETURN VALUES</h2>
<p>The structure returned by sg_get_process_stats is of type sg_process_stats.</p>

<pre>typedef struct {
        char *process_name;
        char *proctitle;
        pid_t pid;    /* process identifier */
        pid_t parent; /* Parent pid */
        pid_t pgid;   /* process id of process group leader */
        pid_t sessid; /* session id of the session the process belongs to */
        uid_t uid;
        uid_t euid;
        gid_t gid;
        gid_t egid;
        unsigned long long context_switches;
        unsigned long long voluntary_context_switches;
        unsigned long long involuntary_context_switches;
        unsigned long long proc_size; /* in bytes */
        unsigned long long proc_resident; /* in bytes */
        time_t start_time; /* When was the process started */
        time_t time_spent; /* time running in seconds */
        double cpu_percent;
        int nice;
        sg_process_state state;
        time_t systime;
} sg_process_stats;
    </pre>

<pre>typedef enum {
        SG_PROCESS_STATE_RUNNING,
        SG_PROCESS_STATE_SLEEPING,
        SG_PROCESS_STATE_STOPPED,
        SG_PROCESS_STATE_ZOMBIE,
        SG_PROCESS_STATE_UNKNOWN
} sg_process_state;
    </pre>
<dl> 
<dt>process_name</dt> 
<dd>The name of the command that was run. The content of this field heavily depends on the underlying operating system, some store the basename the executable passes to the <b>exec</b>(2) system call, some the entire path. Most OS restrict the size of this field - some like the *BSD family to a very low value of 15 bytes. <p>This field is usually immutable for userland processes.</p> </dd> 
<dt>proctitle</dt> 
<dd>The command line (the &quot;title&quot;) of the process. Take note - this can be modified by the process, so isn't guaranteed to be the original command line.</dd> 
<dt>pid</dt> 
<dd>The process ID.</dd> 
<dt>parent</dt> 
<dd>The parent process ID.</dd> 
<dt>pgid</dt> 
<dd>The process ID of the process group leader.</dd> 
<dt>sessid</dt> 
<dd>Session id of the session the process belongs to.</dd> 
<dt>uid</dt> 
<dd>The ID of the user the process is running as.</dd> 
<dt>euid</dt> 
<dd>The ID of the effective user the process is running as.</dd> 
<dt>gid</dt> 
<dd>The ID of the group the process is running as.</dd> 
<dt>egid</dt> 
<dd>The ID of the effective group the process is running as.</dd> 
<dt>context_switches</dt> 
<dd>The number of context switches of this process (voluntary and involuntary).</dd> 
<dt>voluntary_context_switches</dt> 
<dd>The number of voluntary context switches of this process (eg. by calling <b>sched_yield</b>() or <b>sleep</b>()).</dd> 
<dt>involuntary_context_switches</dt> 
<dd>The number of involuntary context switches of this process (eg. time slice exhausted or signal sent).</dd> 
<dt>proc_size</dt> 
<dd>The virtual memory size of the process in bytes.</dd> 
<dt>proc_resident</dt> 
<dd>The size of the process that's resident in memory.</dd> 
<dt>start_time</dt> 
<dd>The time when the process has been started in seconds since epoch.</dd> 
<dt>time_spent</dt> 
<dd>The number of seconds the process has been running (user+system time, without time spent by child processes).</dd> 
<dt>cpu_percent</dt> 
<dd>The current percentage of CPU the process is using.</dd> 
<dt>nice</dt> 
<dd>The nice value of the process.</dd> 
<dt>state</dt> 
<dd>The current state of the process. See sg_process_state for permitted values.</dd> 
<dt>systime</dt> 
<dd>The time in seconds since epoch of the moment where the present statistic has been created. This might be (but doesn't have to be) the same moment for all returned entries, regardless whether they're fetched with one snapshot or puzzled from some kind of procfs.</dd>
</dl>
<p>The structure returned by sg_get_process_count_of and sg_get_process_count_r is of type sg_process_count.</p>

<pre>typedef enum sg_process_count_source {
        sg_entire_process_count,
        sg_last_process_count
} sg_process_count_source;
    </pre>

<pre>typedef struct{
        unsigned long long total;
        unsigned long long running;
        unsigned long long sleeping;
        unsigned long long stopped;
        unsigned long long zombie;
        unsigned long long unknown;
        time_t systime;
}sg_process_count;
    </pre>
<dl> 
<dt>total</dt> 
<dd>The total number of processes.</dd> 
<dt>running</dt> 
<dd>The number of running processes.</dd> 
<dt>sleeping</dt> 
<dd>The number of sleeping processes.</dd> 
<dt>stopped</dt> 
<dd>The number of stopped processes.</dd> 
<dt>zombie</dt> 
<dd>The number of zombie processes.</dd> 
<dt>unknown</dt> 
<dd>The number of processes not matching any of above named categories.</dd> 
<dt>systime</dt> 
<dd>The time in seconds since epoch of the moment where the present statistic has been created.</dd>
</dl> <h2>BUGS</h2>
<p>The very first call of <b>sg_get_process_count_of</b>(sg_last_process_count) will return the same as <b>sg_get_process_count_of</b>(sg_entire_process_count).</p>
<p>The compare functions exist rather for backward compatibility than for functionality enhancements. Limited flexibility (e.g. reverse order) and lack of optimising opportunities for the compiler leads to the recommendation to implement the required compare routines locally.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-statgrab/">statgrab</a></b>(3)</p> <h2>WEBSITE</h2>
<p>⟨https://libstatgrab.org/⟩</p>
