---

title: "ares_fds(3)"
name: "ares_fds"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_fds/"
description: "ares_fds – return file descriptors to select on (deprecated)"
---

<p>ares_fds – return file descriptors to select on (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
int ares_fds(const ares_channel_t *channel,
             fd_set *read_fds,
             fd_set *write_fds)</code></pre><h2>DESCRIPTION</h2>
<p>See the <b>NOTES</b> section on issues with this function and alternatives.</p>
<p>The <b><a href="/docs/linux/man/3-ares_fds/">ares_fds</a>(3)</b> function retrieves the set of file descriptors which the calling application should <b><a href="/docs/linux/man/2-select/">select</a>(2)</b> on for reading and writing for the processing of name service queries pending on the name service channel identified by <i>channel</i>. Should not be used with <b>ARES_OPT_EVENT_THREAD</b> is passed to <i><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a>(3)</i>.</p>
<p>File descriptors will be set in the file descriptor sets pointed to by <i>read_fds</i> and <i>write_fds</i> as appropriate. File descriptors already set in <i>read_fds</i> and <i>write_fds</i> will remain set; initialization of the file descriptor sets (using <b>FD_ZERO</b>) is the responsibility of the caller.</p> <h2>RETURN VALUES</h2>
<p><b><a href="/docs/linux/man/3-ares_fds/">ares_fds</a>(3)</b> returns a value that is one greater than the number of the highest socket set in either <i>read_fds</i> or <i>write_fds</i>. If no queries are active, <b><a href="/docs/linux/man/3-ares_fds/">ares_fds</a>(3)</b> returns 0.</p>
 <h2>NOTES</h2>
<p>The <b><a href="/docs/linux/man/2-select/">select</a>(2)</b> call which takes the <i>fd_set</i> parameter has significant limitations which can impact modern systems. The limitations can vary from system to system, but in general if the file descriptor value itself is greater than 1024 (not the count but the actual value), this can lead to <b><a href="/docs/linux/man/3-ares_fds/">ares_fds</a>(3)</b> writing out of bounds which will cause a system crash. In modern networking clients, it is not unusual to have file descriptor values above 1024, especially when a library is pulled in as a dependency into a larger project.</p>
<p>c-ares does not attempt to detect this condition to prevent crashes due to both implementation-defined behavior in the OS as well as integrator-controllable tunables which may impact the limits.</p>
<p>It is recommended to use <b>ARES_OPT_EVENT_THREAD</b> passed to <i><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a>(3)</i>, or socket state callbacks (<b>ARES_OPT_SOCK_STATE_CB</b>) registered via <i><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a>(3)</i> and use more modern methods to check for socket readable/writable state such as <i><a href="/docs/linux/man/2-poll/">poll</a>(2)</i>, <i>epoll(2)</i>, or <i>kqueue(2)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a></b>(3), <b><a href="/docs/linux/man/3-ares_timeout/">ares_timeout</a></b>(3), <b><a href="/docs/linux/man/3-ares_process/">ares_process</a></b>(3)</p>
