---

title: "ares_dup(3)"
name: "ares_dup"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_dup/"
description: "ares_dup – Duplicate a resolver channel"
---

<p>ares_dup – Duplicate a resolver channel</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
int ares_dup(ares_channel_t **dest, const ares_channel_t *source)</code></pre><h2>DESCRIPTION</h2>
<p>The <b><a href="/docs/linux/man/3-ares_dup/">ares_dup</a>(3)</b> function duplicates an existing communications channel for name service lookups. If it returns successfully, <b><a href="/docs/linux/man/3-ares_dup/">ares_dup</a>(3)</b> will set the variable pointed to by <i>dest</i> to a handle used to identify the name service channel. The caller should invoke <i><a href="/docs/linux/man/3-ares_destroy/">ares_destroy</a>(3)</i> on the handle when the channel is no longer needed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_destroy/">ares_destroy</a></b>(3), <b><a href="/docs/linux/man/3-ares_init/">ares_init</a></b>(3), <b><a href="/docs/linux/man/3-ares_library_init/">ares_library_init</a></b>(3)</p> <h2>AVAILABILITY</h2>
<p><i><a href="/docs/linux/man/3-ares_dup/">ares_dup</a>(3)</i> was added in c-ares 1.6.0</p>
