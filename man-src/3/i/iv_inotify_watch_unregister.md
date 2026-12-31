---

title: "iv_inotify_watch_unregister(3)"
name: "iv_inotify_watch_unregister"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iv_inotify_watch_unregister/"
description: "IV_INOTIFY_INIT, iv_inotify_register, iv_inotify_unregister, IV_INOTIFY_WATCH_INIT, iv_inotify_watch_register, iv_inotify_watch_unregister – ivykis inotify(7) wrapper"
---

<p>IV_INOTIFY_INIT, iv_inotify_register, iv_inotify_unregister, IV_INOTIFY_WATCH_INIT, iv_inotify_watch_register, iv_inotify_watch_unregister – ivykis <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7) wrapper</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iv_inotify.h&gt;
struct iv_inotify {
};
void IV_INOTIFY_INIT(struct iv_inotify *inotify);
int iv_inotify_register(struct iv_inotify *inotify);
void iv_inotify_unregister(struct iv_inotify *inotify);
struct iv_inotify_watch {
        struct iv_inotify       *inotify;
        const char              *pathname;
        uint32_t                mask;
        void                    *cookie;
        void                    (*handler)(void *, struct inotify_event *);
};
void IV_INOTIFY_WATCH_INIT(struct iv_inotify_watch *watch);
int iv_inotify_watch_register(struct iv_inotify_watch *watch);
int iv_inotify_watch_unregister(struct iv_inotify_watch *watch);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>iv_inotify_register</b> function registers an <b>iv_inotify</b> instance with the <b><a href="/docs/linux/man/3-iv_inotify/">iv_inotify</a></b>(3) module. The <b>inotify</b> parameter is a pointer to the <b>iv_inotify</b> structure to be registered.</p>
<p>The <b>iv_inotify_unregister</b> function unregisters an <b>iv_inotify</b> instance from the <b><a href="/docs/linux/man/3-iv_inotify/">iv_inotify</a></b>(3) module. The <b>inotify</b> parameter is a pointer to the <b>iv_inotify</b> structure to be unregistered.</p>
<p>The <b>iv_inotify_watch_register</b> function adds a watch to the registered <b>iv_inotify</b> instance specified by the <b>-&gt;inotify</b> member.</p>
<p>The <b>iv_inotify_watch_unregister</b> function removes a watch from the <b>iv_inotify</b> instance specified by the <b>-&gt;inotify</b> member.</p>
<p>In the <b>iv_inotify_watch</b> structure used in these functions, the <b>-&gt;pathname</b> and <b>-&gt;mask</b> members correspond to the members of struct inotify_watch as described in <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7). <b>-&gt;handler</b> is the event handler called when this watch triggers. The arguments to this handler function are the pointer stored in the <b>-&gt;cookie</b> member of the <b>iv_inotify_watch</b> structure and a pointer to an inotify_event structure as described in <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7).</p> <h2>RETURN VALUE</h2>
<p><b>iv_inotify_register</b> and <b>iv_inotify_watch_register</b> return zero on success. On error, -1 is returned, and errno is set appropriately.</p> <h2>ERRORS</h2>
<p>iv_inotify will return errors returned by <b>inotify_init</b>(3) and <b>inotify_add_watch</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3), <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7), <b>inotify_init</b>(3), <b>inotify_add_watch</b>(3), <b>inotify_rm_watch</b>(3)</p>
