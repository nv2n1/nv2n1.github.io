---
title: "uuid_time(3)"
name: "uuid_time"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uuid_time/"
description: "uuid_time – extract the time at which the UUID was created"
---

<p>uuid_time – extract the time at which the UUID was created</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;uuid.h&gt;
time_t uuid_time(const uuid_t uu, struct timeval
    *ret_tv)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>uuid_time</b>() function extracts the time at which the supplied time-based UUID <i>uu</i> was created. Note that the UUID creation time is only encoded within certain types of UUIDs. This function can only reasonably expect to extract the creation time for UUIDs created with the <b><a href="/docs/linux/man/3-uuid_generate_time/">uuid_generate_time</a></b>(3) and <b><a href="/docs/linux/man/3-uuid_generate_time_safe/">uuid_generate_time_safe</a></b>(3) functions. It may or may not work with UUIDs created by other mechanisms.</p> <h2>RETURN VALUE</h2>
<p>The time at which the UUID was created, in seconds since January 1, 1970 GMT (the epoch), is returned (see <b><a href="/docs/linux/man/2-time/">time</a></b>(2)). The time at which the UUID was created, in seconds and microseconds since the epoch, is also stored in the location pointed to by <i>ret_tv</i> (see <b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2)).</p> <h2>AUTHORS</h2>
<p>Theodore Y. Ts’o</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-uuid/">uuid</a></b>(3), <b><a href="/docs/linux/man/3-uuid_clear/">uuid_clear</a></b>(3), <b><a href="/docs/linux/man/3-uuid_compare/">uuid_compare</a></b>(3), <b><a href="/docs/linux/man/3-uuid_copy/">uuid_copy</a></b>(3), <b><a href="/docs/linux/man/3-uuid_generate/">uuid_generate</a></b>(3), <b><a href="/docs/linux/man/3-uuid_is_null/">uuid_is_null</a></b>(3), <b><a href="/docs/linux/man/3-uuid_parse/">uuid_parse</a></b>(3), <b><a href="/docs/linux/man/3-uuid_unparse/">uuid_unparse</a></b>(3)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>libuuid</b> library is part of the util-linux package since version 2.15.1. It can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
