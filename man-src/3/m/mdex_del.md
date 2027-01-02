---
title: "mdex_del(3)"
name: "mdex_del"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdex_del/"
description: "mdex_del – delete an entry from a multicast index"
---

<p>mdex_del – delete an entry from a multicast index</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/mdex.h&gt;
int mdex_del(mdex_t *mdex, unsigned char *hash, size_t hashlen);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>mdex_del</b> function deletes an entry from the multicast index <i>mdex</i> using <i>hash</i> (of length <i>hashlen</i>) as the key. If no matching entry is found in the index, -1 is returned and errno is set to <b>ENOENT</b>.</p>
<p><i>hashlen</i> can be shorter than the full length of the hash stored with <b>mdex_put</b>(3) and will delete the first entry matching the truncated hash. This allows us to store the full 32 byte hash in the index, but still match against the truncated hash derived from, say, the 14 bytes of an IPv6 multicast group address.</p> <h2>RETURN VALUE</h2>
<p><b>mdex_put</b>() returns zero on success. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid argument. Both <i>mdex</i> and <i>hash</i> are required (not NULL), and <i>hashlen</i> &gt; 0.</dd>
</dl>
<p><b>ENOENT</b> No entry found matching <i>hash</i>.</p> <h2>SEE ALSO</h2>
<p><b>mdex_init</b>(3), <b>mdex_free</b>(3), <b>mdex_get</b>(3), <b>mdex_put</b>(3), <b>lc_share</b>(3)</p>
