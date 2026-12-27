---
title: "ne_buffer_snprintf(3)"
name: "ne_buffer_snprintf"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_buffer_snprintf/"
description: "ne_buffer_append, ne_buffer_zappend, ne_buffer_qappend, ne_buffer_concat, ne_buffer_snprintf – append data to a string buffer"
---

<p>ne_buffer_append, ne_buffer_zappend, ne_buffer_qappend, ne_buffer_concat, ne_buffer_snprintf – append data to a string buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_string.h&gt;
void ne_buffer_append(ne_buffer *buf, const char *string, size_t len);
void ne_buffer_zappend(ne_buffer *buf, const char *string);
void ne_buffer_qappend(ne_buffer *buf, const char *string, size_t len);
void ne_buffer_concat(ne_buffer *buf, ...);
size_t ne_buffer_snprintf(ne_buffer *buf, size_t max, const char *format, ...);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_buffer_append</b> and <b>ne_buffer_zappend</b> functions append a string to the end of a buffer; extending the buffer as necessary. The <i>len</i> passed to <b>ne_buffer_append</b> specifies the length of the string to append; there must be no NUL terminator in the first <i>len</i> bytes of the string. <b>ne_buffer_zappend</b> must be passed a NUL-terminated string.</p>
<p>The <b>ne_buffer_qappend</b> function behaves similarly to <b>ne_buffer_append</b>, except that any non-ASCII characters or ASCII control characters are escaped using C-style hex escaping. For example, the C string &quot;foo&lt;TAB&gt;bar&quot;, where TAB represents ASCII character 9, would be appended as &quot;foo\x09bar&quot;. Any NUL bytes within the length specified are also escaped. This function is useful to make strings from untrusted sources safe for logging or output in a user interface.</p>
<p>The <b>ne_buffer_concat</b> function takes a variable-length argument list; each argument must be a <b>char *</b> pointer to a NUL-terminated string. A NULL pointer must be given as the last argument to mark the end of the list. The strings are appended to the buffer in the order given. None of the strings passed to <b>ne_buffer_concat</b> are modified.</p>
<p>The <b>ne_buffer_snprintf</b> function behaves like <b>snprintf</b>, appending the output string formatted according to the <i>format</i> parameter. At most <i>max</i> bytes are written including the trailing NUL terminator.</p> <h2>RETURN VALUE</h2>
<p>The <b>ne_buffer_snprintf</b> function returns the number of bytes appended <i>excluding</i> the trailing NUL terminator.</p> <h2>EXAMPLES</h2>
<p>The following code will output &quot;Hello, world. And goodbye.&quot;.</p>
 <pre>ne_buffer *buf = ne_buffer_create();
ne_buffer_zappend(buf, &quot;Hello&quot;);
ne_buffer_concat(buf, &quot;, world. &quot;, &quot;And &quot;, NULL);
ne_buffer_snprintf(buf, 10, &quot;%s.&quot;, &quot;goodbye&quot;);
puts(buf-&gt;data);
ne_buffer_destroy(buf);</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_buffer/">ne_buffer</a></b>(3), <b><a href="/docs/linux/man/3-ne_buffer_create/">ne_buffer_create</a></b>(3), <b><a href="/docs/linux/man/3-ne_buffer_destroy/">ne_buffer_destroy</a></b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
