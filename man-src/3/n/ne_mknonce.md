---
title: "ne_mknonce(3)"
name: "ne_mknonce"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_mknonce/"
description: "ne_mknonce – generate a nonce"
---

<p>ne_mknonce – generate a nonce</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_string.h&gt;
int ne_mknonce(unsigned char *nonce, size_t len, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>ne_mknonce</b> fills the buffer pointed to by <i>nonce</i> with <i>len</i> bytes of random data suitable for use as a nonce. The value of <i>len</i> must be greater than zero and no greater than 256.</p>
<p>The <i>flags</i> parameter is reserved for future use and must be set to zero.</p>
<p>The caller is responsible for ensuring that the buffer pointed to by <i>nonce</i> is at least <i>len</i> bytes in size.</p> <h2>RETURN VALUE</h2>
<p><b>ne_mknonce</b> returns zero on success. On error, a non-zero <b>errno</b> value is returned indicating the cause of the failure; the buffer contents are undefined.</p> <h2>EXAMPLE</h2>
<p>The following example generates a 16-byte nonce and encodes it as a hexadecimal string.</p>
 <pre>unsigned char buf[16];
unsigned char hex[33];
int i, err;
err = ne_mknonce(buf, sizeof buf, 0);
if (err) {
    fprintf(stderr, &quot;ne_mknonce failed: %s\n&quot;, strerror(err));
    return -1;
}
for (i = 0; i &lt; 16; i++)
    sprintf(hex + 2 * i, &quot;%02x&quot;, buf[i]);
hex[32] = '\0';</pre> <h2>HISTORY</h2>
<p><b>ne_mknonce</b> is available in neon 0.37.0 and later.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
