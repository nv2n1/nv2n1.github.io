---

title: "iv_timer_registered(3)"
name: "iv_timer_registered"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iv_timer_registered/"
description: "iv_timer_register, iv_timer_unregister, iv_timer_registered – deal with ivykis timers"
---

<p>iv_timer_register, iv_timer_unregister, iv_timer_registered – deal with ivykis timers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iv.h&gt;
struct iv_timer {
        struct timespec         expires;
        void                    *cookie;
        void                    (*handler)(void *);
};
void IV_TIMER_INIT(struct iv_timer *timer);
void iv_timer_register(struct iv_timer *timer);
void iv_timer_unregister(struct iv_timer *timer);
int iv_timer_registered(const struct iv_timer *timer);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>iv_timer_register</b> and <b>iv_timer_unregister</b> register, respectively unregister, a timer with the current thread's ivykis event loop. <b>iv_timer_registered</b> on a timer returns true if that timer is currently registered with ivykis.</p>
<p>When a timer that is registered becomes 'ready', due to the current system clock value becoming greater than or equal to the timer's <b>-&gt;expires</b> member field, the callback function specified by <b>-&gt;handler</b> is called in the thread that the timer was registered in, with <b>-&gt;cookie</b> as its first and sole argument. When this happens, the timer is transparently unregistered.</p>
<p>The application is allowed to change the <b>-&gt;cookie</b> and <b>-&gt;handler</b> members at any time. The application is not allowed to change the <b>-&gt;expires</b> member while the timer is registered.</p>
<p>A given <b>struct iv_timer</b> can only be registered in one thread at a time, and a timer can only be unregistered in the thread that it was registered from.</p>
<p>There is no limit on the number of timers registered at once.</p>
<p>See <b><a href="/docs/linux/man/3-iv_examples/">iv_examples</a></b>(3) for programming examples.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3), <b><a href="/docs/linux/man/3-iv_examples/">iv_examples</a></b>(3)</p>
