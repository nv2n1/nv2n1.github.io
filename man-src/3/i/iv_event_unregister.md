---

title: "iv_event_unregister(3)"
name: "iv_event_unregister"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iv_event_unregister/"
description: "IV_EVENT_INIT, iv_event_register, iv_event_unregister, iv_event_post – manage ivykis objects for event notification"
---

<p>IV_EVENT_INIT, iv_event_register, iv_event_unregister, iv_event_post – manage ivykis objects for event notification</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iv_event.h&gt;
struct iv_event {
        void            *cookie;
        void            (*handler)(void *);
};
int IV_EVENT_INIT(struct iv_event *this);
int iv_event_register(struct iv_event *this);
void iv_event_unregister(struct iv_event *this);
void iv_event_post(struct iv_event *this);</code></pre><h2>DESCRIPTION</h2>
<p><b>iv_event</b> provides a way for delivering events to <b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3) recipients across thread boundaries.</p>
<p>The intended event recipient calls <b>IV_EVENT_INIT</b> on a <b>struct iv_event</b> object, fills in <b>-&gt;cookie</b> and <b>-&gt;handler,</b> and then calls <b>iv_event_register</b> on the object.</p>
<p>To generate an event, call <b>iv_event_post</b> on the previously initialized <b>struct iv_event</b> object. This will cause the callback specified by <b>-&gt;handler</b> to be called in the thread that the <b>struct iv_event</b> object was registered in, with <b>-&gt;cookie</b> as its sole argument.</p>
<p>To deinitialize a <b>struct iv_event</b> object, call <b>iv_event_unregister</b> from the same thread that <b>iv_event_register</b> was called from on that object.</p>
<p>It is permitted to unregister a <b>struct iv_event</b> object from any ivykis callback function in the thread it was registered in, including from a callback function triggered by this object, and it is permitted to free the memory corresponding to an unregistered object from its own callback function.</p>
<p><b>iv_event_post</b> can be called from the same thread that <b>iv_event_register</b> was called from, or from a different thread within the same process, but can not be called from a different process, and can not be called from signal handlers. If you need this functionality, look at <b><a href="/docs/linux/man/3-iv_event_raw/">iv_event_raw</a></b>(3).</p>
<p>Internally, <b>iv_event</b> is implemented as a wrapper around <b><a href="/docs/linux/man/3-iv_event_raw/">iv_event_raw</a></b>(3), and multiplexes multiple <b>struct iv_event</b> objects over per-thread <b>struct iv_event_raw</b> objects, to save file descriptors and kernel resources.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3), <b><a href="/docs/linux/man/3-iv_event_raw/">iv_event_raw</a></b>(3)</p>
