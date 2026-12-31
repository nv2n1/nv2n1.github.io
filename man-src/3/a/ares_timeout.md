---

title: "ares_timeout(3)"
name: "ares_timeout"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_timeout/"
description: "ares_timeout – return maximum time to wait"
---

<p>ares_timeout – return maximum time to wait</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
struct timeval *ares_timeout(const ares_channel_t *channel,
                             struct timeval *maxtv,
                             struct timeval *tv)</code></pre><h2>DESCRIPTION</h2>
<p>The <b><a href="/docs/linux/man/3-ares_timeout/">ares_timeout</a>(3)</b> function determines the maximum time for which the caller should wait before invoking <i><a href="/docs/linux/man/3-ares_process/">ares_process</a>(3)</i> to process timeouts. The parameter <i>maxtv</i> specifies a existing maximum timeout, or <b>NULL</b> if the caller does not wish to apply a maximum timeout. The parameter <i>tv</i> must point to a writable buffer of type <b>struct timeval</b> It is valid for <i>maxtv</i> and <i>tv</i> to have the same value.</p>
<p>If no queries have timeouts pending sooner than the given maximum timeout, <b><a href="/docs/linux/man/3-ares_timeout/">ares_timeout</a>(3)</b> returns the value of <i>maxtv</i>; otherwise <b><a href="/docs/linux/man/3-ares_timeout/">ares_timeout</a>(3)</b> stores the appropriate timeout value into the buffer pointed to by <i>tv</i> and returns the value of <i>tv</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_fds/">ares_fds</a></b>(3), <b><a href="/docs/linux/man/3-ares_process/">ares_process</a></b>(3), <b>ares_process_fd</b>(3)</p>
