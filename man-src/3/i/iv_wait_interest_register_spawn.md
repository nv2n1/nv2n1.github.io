---

title: "iv_wait_interest_register_spawn(3)"
name: "iv_wait_interest_register_spawn"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iv_wait_interest_register_spawn/"
description: "IV_WAIT_INTEREST_INIT, iv_wait_interest_register, iv_wait_interest_register_spawn, iv_wait_interest_unregister, iv_wait_interest_kill – ivykis wait4(2) wrapper"
---

<p>IV_WAIT_INTEREST_INIT, iv_wait_interest_register, iv_wait_interest_register_spawn, iv_wait_interest_unregister, iv_wait_interest_kill – ivykis <b><a href="/docs/linux/man/2-wait4/">wait4</a></b>(2) wrapper</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iv_wait.h&gt;
struct iv_wait_interest {
        pid_t           pid;
        void            *cookie;
        void            (*handler)(void *cookie, int status,
                                   const struct rusage *rusage);
};
void IV_WAIT_INTEREST_INIT(struct iv_wait_interest *this);
int iv_wait_interest_register(struct iv_wait_interest *this);
int iv_wait_interest_register_spawn(struct iv_wait_interest *this, void (*fn)(void *), void *cookie);
void iv_wait_interest_unregister(struct iv_wait_interest *this);
int iv_wait_interest_kill(const struct iv_wait_interest *this, int sig);</code></pre><h2>DESCRIPTION</h2>
<p><b>iv_wait</b> is an <b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3) wrapper around <b><a href="/docs/linux/man/2-wait4/">wait4</a></b>(2), integrating process state change notification with the ivykis event loop.</p>
<p>An ivykis application desiring process state change notifications registers a <b>struct iv_wait_interest</b> object by calling <b>iv_wait_interest_register,</b> after having initialised it with <b>IV_WAIT_INTEREST_INIT</b> and subsequently having filled in the <b>-&gt;pid,</b> <b>-&gt;cookie</b> and <b>-&gt;handler</b> members.</p>
<p>Alternatively, an ivykis application can use <b>iv_wait_interest_register_spawn</b> to atomically fork off a child process and register a <b>struct iv_wait_interest</b> for it. In this context, 'atomically' means that the call to <b>iv_wait_interest_register_spawn</b> will be serialised with respect to invocations of <b><a href="/docs/linux/man/2-wait4/">wait4</a></b>(2), which closes the race where process state change notifications can occur and be delivered between forking off the child process and registering a <b>struct iv_wait_interest</b> for the child's pid. The child process will run the function given by the <b>iv_wait_interest_register_spawn</b> argument <b>fn,</b> with argument <b>cookie</b> as its argument.</p>
<p>Once a process state change occurs (as indicated by delivery of a SIGCHLD signal to the current process), <b>iv_wait</b> calls <b><a href="/docs/linux/man/2-wait4/">wait4</a></b>(2) to return information about the process state change, looks up the returned process ID in the set of registered <b>struct iv_wait_interest</b> objects, and if there is a registered interest with a matching <b>-&gt;pid</b> field, arranges for that object's callback function to be called in the thread that the object was registered in.</p>
<p>Process state change notifications will continue to be delivered to the object's callback function until <b>iv_wait_interest_unregister</b> is called on the object or until a WIFEXITED or WIFSIGNALED status for this pid is returned by <b><a href="/docs/linux/man/2-wait4/">wait4</a></b>(2).</p>
<p>Delivery of a WIFEXITED or WIFSIGNALED status does not automatically unregister the object, this always needs to be done explicitly.</p>
<p>Unregistering a <b>struct iv_wait_interest</b> object can only be done from the thread that that object was registered in, but within that thread, can safely be done from (and its underlying memory allocation can safely be freed from) its own callback function.</p>
<p>Registering multiple <b>struct iv_wait_interest</b> objects for the same process ID will produce undefined behavior.</p>
<p>To send a signal to a child process, use <b>iv_wait_interest_kill.</b> This function will internally serialise with invocations of <b><a href="/docs/linux/man/2-wait4/">wait4</a>(2),</b> to avoid the race between sending a signal to a process and collecting a termination notification for that process (which makes its pid available for reuse).</p>
<p>Internally, <b>iv_wait</b> is implemented using <b><a href="/docs/linux/man/3-iv_signal/">iv_signal</a></b>(3) and <b><a href="/docs/linux/man/3-iv_event/">iv_event</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3), <b><a href="/docs/linux/man/3-iv_signal/">iv_signal</a></b>(3), <b><a href="/docs/linux/man/3-iv_event/">iv_event</a></b>(3), <b><a href="/docs/linux/man/2-wait4/">wait4</a></b>(2)</p>
