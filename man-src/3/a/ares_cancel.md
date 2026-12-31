---

title: "ares_cancel(3)"
name: "ares_cancel"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_cancel/"
description: "ares_cancel – Cancel a resolve"
---

<p>ares_cancel – Cancel a resolve</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
void ares_cancel(ares_channel_t *channel)</code></pre><h2>DESCRIPTION</h2>
<p>The <b><a href="/docs/linux/man/3-ares_cancel/">ares_cancel</a>(3)</b> function cancels all lookups/requests made on the the name service channel identified by <i>channel</i>. <b><a href="/docs/linux/man/3-ares_cancel/">ares_cancel</a>(3)</b> invokes the callbacks for each pending query on the channel, passing a status of <b>ARES_ECANCELLED</b>. These calls give the callbacks a chance to clean up any state which might have been stored in their arguments. If such a callback invocation adds a new request to the channel, that request will <i>not</i> be cancelled by the current invocation of <b><a href="/docs/linux/man/3-ares_cancel/">ares_cancel</a>(3)</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_init/">ares_init</a></b>(3) <b><a href="/docs/linux/man/3-ares_destroy/">ares_destroy</a></b>(3)</p> <h2>NOTES</h2>
<p>This function was added in c-ares 1.2.0</p>
<p>c-ares 1.6.0 and earlier pass a status of <b>ARES_ETIMEOUT</b> instead of <b>ARES_ECANCELLED</b>.</p>
