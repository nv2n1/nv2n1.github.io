---

title: "iv_signal_unregister(3)"
name: "iv_signal_unregister"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iv_signal_unregister/"
description: "IV_SIGNAL_INIT, iv_signal_register, iv_signal_unregister – ivykis signal handling"
---

<p>IV_SIGNAL_INIT, iv_signal_register, iv_signal_unregister – ivykis signal handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iv_signal.h&gt;
struct iv_signal {
        int             signum;
        unsigned int    flags;
        void            *cookie;
        void            (*handler)(void *);
};
void IV_SIGNAL_INIT(struct iv_signal *this);
int iv_signal_register(struct iv_signal *this);
void iv_signal_unregister(struct iv_signal *this);</code></pre><h2>DESCRIPTION</h2>
<p><b>iv_signal</b> provides a way for <b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3) applications to handle POSIX signals, by integrating them with the ivykis event loop.</p>
<p>An ivykis application desiring signal notification registers a <b>struct iv_signal</b> object by calling <b>iv_signal_register,</b> after having initialised it with <b>IV_SIGNAL_INIT</b> and subsequently having filled in the <b>-&gt;signum,</b> <b>-&gt;cookie</b> and <b>-&gt;handler</b> members.</p>
<p>Once the signal indicated by <b>-&gt;signum</b> is delivered to any thread in the current process, the callback specified by <b>-&gt;handler</b> is scheduled to be called in the thread that the <b>struct iv_signal</b> object was registered in, with <b>-&gt;cookie</b> as its sole argument.</p>
<p>If the same signal arrives again while the callback function is still running, the callback function is guaranteed to be called again after it returns.</p>
<p>It is permitted to register multiple <b>struct iv_signal</b> objects for the same signal number. If all such objects are registered with <b>IV_SIGNAL_FLAG_EXCLUSIVE</b> in <b>-&gt;flags</b> unset, then all objects will have their callback functions called upon arrival of the signal, in no guaranteed order.</p>
<p>Invoking callback functions stops at the first <b>struct iv_signal</b> object with <b>IV_SIGNAL_FLAG_EXCLUSIVE</b> in <b>-&gt;flags</b> set, so that if all objects have <b>IV_SIGNAL_FLAG_EXCLUSIVE</b> set, only one callback function will be invoked.</p>
<p>To deinitialize a <b>struct iv_signal</b> object, call <b>iv_signal_unregister</b> from the same thread that <b>iv_signal_register</b> was called from on that object.</p>
<p>It is permitted to unregister a <b>struct iv_signal</b> object from any ivykis callback function in the thread it was registered in, including from a callback function triggered by this object, and it is permitted to free the memory corresponding to an unregistered object from its own callback function.</p>
<p>It is guaranteed that signals delivered to child processes that were created by <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) but that have not yet called <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) will not cause <b>iv_signal</b> callbacks to be invoked in the parent process.</p>
<p>Internally, <b>iv_signal</b> is implemented using <b><a href="/docs/linux/man/3-iv_event_raw/">iv_event_raw</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3), <b><a href="/docs/linux/man/3-iv_event_raw/">iv_event_raw</a></b>(3), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2)</p>
