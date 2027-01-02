---
title: "tep_data_comm_from_pid(3)"
name: "tep_data_comm_from_pid"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_data_comm_from_pid/"
description: "tep_register_comm, tep_override_comm, tep_is_pid_registered, tep_data_comm_from_pid, tep_data_pid_from_comm, tep_cmdline_pid – Manage pid to process name mappings."
---

<p>tep_register_comm, tep_override_comm, tep_is_pid_registered, tep_data_comm_from_pid, tep_data_pid_from_comm, tep_cmdline_pid – Manage pid to process name mappings.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
int tep_register_comm(struct tep_handle *tep, const char *comm, int pid);
int tep_override_comm(struct tep_handle *tep, const char *comm, int pid);
bool tep_is_pid_registered(struct tep_handle *tep, int pid);
const char *tep_data_comm_from_pid(struct tep_handle *pevent, int pid);
struct cmdline *tep_data_pid_from_comm(struct tep_handle *pevent, const char *comm, struct cmdline *next);
int tep_cmdline_pid(struct tep_handle *pevent, struct cmdline *cmdline);</code></pre><h2>DESCRIPTION</h2>
<p>These functions can be used to handle the mapping between pid and process name. The library builds a cache of these mappings, which is used to display the name of the process, instead of its pid. This information can be retrieved from tracefs/saved_cmdlines file.</p>
<p>The <b>tep_register_comm()</b> function registers a <i>pid</i> / process name mapping. If a command with the same <i>pid</i> is already registered, an error is returned. The <i>pid</i> argument is the process ID, the <i>comm</i> argument is the process name, <i>tep</i> is the event context. The <i>comm</i> is duplicated internally.</p>
<p>The <b>tep_override_comm()</b> function registers a <i>pid</i> / process name mapping. If a process with the same pid is already registered, the process name string is udapted with the new one. The <i>pid</i> argument is the process ID, the <i>comm</i> argument is the process name, <i>tep</i> is the event context. The <i>comm</i> is duplicated internally.</p>
<p>The <b>tep_is_pid_registered()</b> function checks if a pid has a process name mapping registered. The <i>pid</i> argument is the process ID, <i>tep</i> is the event context.</p>
<p>The <b>tep_data_comm_from_pid()</b> function returns the process name for a given pid. The <i>pid</i> argument is the process ID, <i>tep</i> is the event context. The returned string should not be freed, but will be freed when the <i>tep</i> handler is closed.</p>
<p>The <b>tep_data_pid_from_comm()</b> function returns a pid for a given process name. The <i>comm</i> argument is the process name, <i>tep</i> is the event context. The argument <i>next</i> is the cmdline structure to search for the next pid. As there may be more than one pid for a given process, the result of this call can be passed back into a recurring call in the <i>next</i> parameter, to search for the next pid. If <i>next</i> is NULL, it will return the first pid associated with the <i>comm</i>. The function performs a linear search, so it may be slow.</p>
<p>The <b>tep_cmdline_pid()</b> function returns the pid associated with a given <i>cmdline</i>. The <i>tep</i> argument is the event context.</p> <h2>RETURN VALUE</h2>
<p><b>tep_register_comm()</b> function returns 0 on success. In case of an error -1 is returned and errno is set to indicate the cause of the problem: ENOMEM, if there is not enough memory to duplicate the <i>comm</i> or EEXIST if a mapping for this <i>pid</i> is already registered.</p>
<p><b>tep_override_comm()</b> function returns 0 on success. In case of an error -1 is returned and errno is set to indicate the cause of the problem: ENOMEM, if there is not enough memory to duplicate the <i>comm</i>.</p>
<p><b>tep_is_pid_registered()</b> function returns true if the <i>pid</i> has a process name mapped to it, false otherwise.</p>
<p><b>tep_data_comm_from_pid()</b> function returns the process name as string, or the string &quot;&lt;...&gt;&quot; if there is no mapping for the given pid.</p>
<p><b>tep_data_pid_from_comm()</b> function returns a pointer to a struct cmdline, that holds a pid for a given process, or NULL if none is found. This result can be passed back into a recurring call as the <i>next</i> parameter of the function.</p>
<p><b>tep_cmdline_pid()</b> functions returns the pid for the give cmdline. If <i>cmdline</i> is NULL, then -1 is returned.</p> <h2>EXAMPLE</h2>
<p>The following example registers pid for command &quot;ls&quot;, in context of event <i>tep</i> and performs various searches for pid / process name mappings:</p>
 <pre>#include &lt;event-parse.h&gt;
...
int ret;
int ls_pid = 1021;
struct tep_handle *tep = tep_alloc();
...
        ret = tep_register_comm(tep, &quot;ls&quot;, ls_pid);
        if (ret != 0 &amp;&amp; errno == EEXIST)
                ret = tep_override_comm(tep, &quot;ls&quot;, ls_pid);
        if (ret != 0) {
                /* Failed to register pid / command mapping */
        }
...
        if (tep_is_pid_registered(tep, ls_pid) == 0) {
                /* Command mapping for ls_pid is not registered */
        }
...
        const char *comm = tep_data_comm_from_pid(tep, ls_pid);
        if (comm) {
                /* Found process name for ls_pid */
        }
...
        int pid;
        struct cmdline *cmd = tep_data_pid_from_comm(tep, &quot;ls&quot;, NULL);
        while (cmd) {
                pid = tep_cmdline_pid(tep, cmd);
                /* Found pid for process &quot;ls&quot; */
                cmd = tep_data_pid_from_comm(tep, &quot;ls&quot;, cmd);
        }</pre> <h2>FILES</h2> <pre><b>event-parse.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltraceevent</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;, author of <b>libtraceevent</b>.
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;, author of this man page.</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[3]&gt;</p> <h2>LICENSE</h2>
<p>libtraceevent is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/libs/libtrace/libtraceevent.git/</b></p> <h2>NOTES</h2>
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
