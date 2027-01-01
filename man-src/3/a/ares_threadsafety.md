---
title: "ares_threadsafety(3)"
name: "ares_threadsafety"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_threadsafety/"
description: "ares_threadsafety – Query if c-ares was built with thread-safety"
---

<p>ares_threadsafety – Query if c-ares was built with thread-safety</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
ares_bool_t ares_threadsafety(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_threadsafety(3)</b> function returns if the library was built with thread safety enabled or not.</p>
<p>As of c-ares 1.23.0, this simply means that every public function which references an <i>ares_channel_t</i> object will lock the channel on entry and release the lock on exit of the function. This will prevent concurrent thread access to the channel, thus ensuring no corruption can occur.</p>
<p>As of c-ares 1.26.0, this also indicates if <b>ARES_OPT_EVENT_THREAD</b> can be passed to <i><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a>(3)</i>.</p>
 <h2>RETURN VALUES</h2>
<p><i>ares_threadsafety(3)</i> can return any of the following values:</p>
<dl> 
<dt><b>ARES_TRUE</b></dt> 
<dd>Built with thread safety.</dd> 
<dt><b>ARES_FALSE</b></dt> 
<dd>Built without thread safety</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function was first introduced in c-ares version 1.23.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_init/">ares_init</a></b>(3), <b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a></b>(3), <b><a href="/docs/linux/man/3-ares_destroy/">ares_destroy</a></b>(3), <b><a href="/docs/linux/man/3-ares_dup/">ares_dup</a></b>(3), <b><a href="/docs/linux/man/3-ares_library_init/">ares_library_init</a></b>(3), <b><a href="/docs/linux/man/3-ares_set_servers/">ares_set_servers</a></b>(3)</p>
