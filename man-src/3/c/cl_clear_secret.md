---
title: "cl_clear_secret(3)"
name: "cl_clear_secret"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cl_clear_secret/"
description: "cl_clear_secret – Overwrite secret data in memory with libcanlock"
---

<p>cl_clear_secret – Overwrite secret data in memory with libcanlock</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libcanlock-3/canlock.h&gt;
int cl_clear_secret(void *sec, size_t sec_size,
                    size_t buf_size);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cl_clear_secret</b>() function tries to overwrite <i>sec_size</i> bytes of memory starting at the address specified by the <i>sec</i> parameter.</p>
<p>The size <i>buf_size</i> must be set to the size of the whole buffer.</p>
<p>If the operating system provides <b>memset_s</b>(), it is called with both length values. Otherwise nonportable functions like <b>explicit_memset</b>() are used if available. <br/> If neither <b>memset_s</b>() nor a nonportable replacement is available, a call to <b>memset</b>() is used instead, but the compiler maybe optimize this attempt to NOP. A positive value is returned as warning.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion zero is returned. <br/> Negative values indicate an error. <br/> Positive values indicate a warning.</p>
<p>The value -1 is returned if the parameter <i>sec</i> is NULL or if <i>sec_size</i> is greater than <i>buf_size</i>.</p>
<p>The value 1 indicates missing support for explicit memory access from the operating system.</p> <h2>AUTHORS</h2>
<p>Michael Baeuerle</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;mailto:michael.baeuerle@gmx.net&gt;.</p> <h2>STANDARDS</h2>
<p><b>libcanlock</b> tries to comply with the following standards:</p>
<p>RFC 5537, RFC 6234, RFC 8315</p> <h2>SEE ALSO</h2>
<p><b>cl_get_key</b>(3), <b>cl_get_lock</b>(3), <b>cl_split</b>(3), <b>cl_verify</b>(3), <b>cl_verify_multi</b>(3), <b>canlock</b>(1), <b><a href="/docs/linux/man/3-memset/">memset</a></b>(3), <b>memset_s</b>(3)</p>
