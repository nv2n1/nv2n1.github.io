---
title: "mdex_getalias(3)"
name: "mdex_getalias"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdex_getalias/"
description: "mdex_get – retrieve an entry from a multicast index"
---

<p>mdex_get – retrieve an entry from a multicast index</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/mdex.h&gt;
int mdex_get(mdex_t *mdex, unsigned char *hash, size_t hashlen, mdex_entry_t *entry);
int mdex_getalias(mdex_t *mdex, const char *path, mdex_entry_t *entry);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>mdex_get</b> function retrieves an entry from the multicast index <i>mdex</i> using <i>hash</i> (of length <i>hashlen</i>) as the key, and returns a copy of the data in <i>entry</i> if provided. If <i>entry</i> is NULL, the return value can be used to check if an entry exists in the index without retrieving it.</p>
<p>If no matching entry is found in the index, -1 is returned and errno is set to <b>ENOENT</b>.</p>
<p><i>hashlen</i> can be shorter than the full length of the hash stored with <b>mdex_put</b>(3) and will return the first entry matching the truncated hash. This allows us to store the full 32 byte hash in the index, but still match against the truncated hash derived from, say, the 14 bytes of an IPv6 multicast group address.</p>
<p>The <b>mdex_getalias()</b> function is a wrapper which calls <b>mdex_get()</b> with the hash of the NUL-terminated string <i>path</i>, returning the result.</p> <h2>RETURN VALUE</h2>
<p><b>mdex_get</b>() returns zero on success. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid argument. Both <i>mdex</i> and <i>hash</i> are required (not NULL), and <i>hashlen</i> &gt; 0.</dd>
</dl>
<p><b>ENOENT</b> No entry found matching <i>hash</i>.</p>
<dl> 
<dt><b>ELOOP</b></dt> 
<dd>Infinite loop. Alias points to itself.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mdex_init</b>(3), <b>mdex_free</b>(3), <b>mdex_put</b>(3), <b>mdex_del</b>(3), <b>lc_share</b>(3)</p>
