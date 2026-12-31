---

title: "ares_destroy(3)"
name: "ares_destroy"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_destroy/"
description: "ares_destroy – Destroy a resolver channel"
---

<p>ares_destroy – Destroy a resolver channel</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
void ares_destroy(ares_channel_t *channel)</code></pre><h2>DESCRIPTION</h2>
<p>The <b><a href="/docs/linux/man/3-ares_destroy/">ares_destroy</a>(3)</b> function destroys the name service channel identified by <i>channel</i>, freeing all memory and closing all sockets used by the channel.</p>
<p><b><a href="/docs/linux/man/3-ares_destroy/">ares_destroy</a>(3)</b> invokes the callbacks for each pending query on the channel, passing a status of <i>ARES_EDESTRUCTION</i>. These calls give the callbacks a chance to clean up any state which might have been stored in their arguments. A callback must not add new requests to a channel being destroyed.</p>
<p>There is no ability to make this function thread-safe. No additional calls using this channel may be made once this function is called.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_init/">ares_init</a></b>(3), <b><a href="/docs/linux/man/3-ares_cancel/">ares_cancel</a></b>(3), <b>ares_threadsafety</b>(3)</p>
