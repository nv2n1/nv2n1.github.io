---

title: "iv_event_raw_unregister(3)"
name: "iv_event_raw_unregister"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iv_event_raw_unregister/"
description: "IV_EVENT_RAW_INIT, iv_event_raw_register, iv_event_raw_unregister, iv_event_raw_post – manage ivykis objects for event notification"
---

<p>IV_EVENT_RAW_INIT, iv_event_raw_register, iv_event_raw_unregister, iv_event_raw_post – manage ivykis objects for event notification</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iv_event_raw.h&gt;
struct iv_event_raw {
        void            *cookie;
        void            (*handler)(void *);
};
void IV_EVENT_RAW_INIT(struct iv_event_raw *this);
int iv_event_raw_register(struct iv_event_raw *this);
void iv_event_raw_unregister(struct iv_event_raw *this);
void iv_event_raw_post(const struct iv_event_raw *this);</code></pre><h2>DESCRIPTION</h2>
<p><b>iv_event_raw</b> provides a way for delivering events to <b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3) recipients across thread and process boundaries.</p>
<p>The intended event recipient calls <b>IV_EVENT_RAW_INIT</b> on a <b>struct iv_event_raw</b> object, fills in <b>-&gt;cookie</b> and <b>-&gt;handler,</b> and then calls <b>iv_event_raw_register</b> on the object.</p>
<p>To generate an event, call <b>iv_event_raw_post</b> on the previously initialized <b>struct iv_event_raw</b> object. This will cause the callback specified by <b>-&gt;handler</b> to be called in the thread that the <b>struct iv_event_raw</b> object was registered in, with <b>-&gt;cookie</b> as its sole argument.</p>
<p>To deinitialize a <b>struct iv_event_raw</b> object, call <b>iv_event_raw_unregister</b> from the same thread that <b>iv_event_raw_register</b> was called from on that object.</p>
<p>It is permitted to unregister a <b>struct iv_event_raw</b> object from any ivykis callback function in the thread it was registered in, including from a callback function triggered by this object, and it is permitted to free the memory corresponding to an unregistered object from its own callback function.</p>
<p><b>iv_event_raw_post</b> can be called from the same thread that <b>iv_event_raw_register</b> was called from, from a different thread in the same process, or even from a different process, and can safely be called from signal handlers.</p>
<p>If posting an event only ever needs to be done from within the same process, see <b><a href="/docs/linux/man/3-iv_event/">iv_event</a></b>(3) for a lighter-weight alternative to <b>iv_event_raw.</b></p>
<p>Internally, <b>iv_event_raw</b> is implemented by registering a file descriptor (a struct <b><a href="/docs/linux/man/3-iv_fd/">iv_fd</a></b>(3)) with the recipient thread's ivykis event loop, and by causing that file descriptor to become readable upon a call to <b>iv_event_raw_post.</b></p>
<p>If <b><a href="/docs/linux/man/2-eventfd/">eventfd</a></b>(2) is available, it will be used to procure the abovementioned file descriptor. If not, <b>iv_event_raw</b> will fall back to <b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2) as the source of its file descriptors. <b><a href="/docs/linux/man/2-eventfd/">eventfd</a></b>(2) is preferred as it requires only one file descriptor table entry (while <b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2) requires two), and has much less kernel overhead than <b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2) has.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3), <b><a href="/docs/linux/man/3-iv_event/">iv_event</a></b>(3), <b><a href="/docs/linux/man/2-eventfd/">eventfd</a></b>(2), <b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2)</p>
