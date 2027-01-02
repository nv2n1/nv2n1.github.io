---
title: "nbdkit_debug_hexdiff(3)"
name: "nbdkit_debug_hexdiff"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit_debug_hexdiff/"
description: "nbdkit_debug_hexdump, nbdkit_debug_hexdiff – display buffer in hexdump format"
---

<p>nbdkit_debug_hexdump, nbdkit_debug_hexdiff – display buffer in hexdump format</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;nbdkit-plugin.h&gt;
 void nbdkit_debug_hexdump (const void *buf, size_t len,
                            const char *prefix, uint64_t start);
 void nbdkit_debug_hexdiff (const void *buf1, const void *buf2,
                            size_t len,
                            const char *prefix, uint64_t start);</code></pre><h2>DESCRIPTION</h2>
<p><b>nbdkit_debug_hexdump</b> displays a buffer of binary data in canonical hexdump format, sending the output to the same place as <b>nbdkit_debug</b>(3). For example:</p>

<pre> char buf[33] = &quot;12345678123456781234567812345678&quot;;
 nbdkit_debug_hexdump (buf, 32, &quot;data: &quot;, 0);
</pre>
<p>would produce output similar to this:</p>

<pre> data: 00000000: 31 32 33 34 35 36 37 38  31 32 33 34 35 36 37 38  |1234567812345678|
 data: 00000010: 31 32 33 34 35 36 37 38  31 32 33 34 35 36 37 38  |1234567812345678|
</pre>
<p>An optional &quot;prefix&quot; may be given which prefixes the string on each line of output. (This may be &quot;NULL&quot; or &quot;&quot; for no prefix).</p>
<p>An optional &quot;start&quot; may be given which changes the first offset displayed in the output.</p>
<p><b>nbdkit_debug_hexdiff</b> displays the differences between two binary buffers (of the same length).</p>
<p>For rows which are the same in both buffers, the output is the same as above. For rows which are different it shows the first buffer in the first row (prefixed with &quot;-&quot;) and the differences in the second buffer in the second row (prefixed with &quot;+&quot;):</p>

<pre> -00000000: 31 32 33 34 35 36 37 38  31 32 33 34 35 36 37 38  |1234567812345678|
 +00000000:                          39 38 37 36    34 33 32  |        9876 432|
</pre> <h2>LANGUAGE BINDINGS</h2>
<p>In <b>nbdkit-ocaml-plugin</b>(3):</p>

<pre> NBDKit.debug_hexdump : NBDKit.buf -&gt; string option -&gt; int64 -&gt; unit
 NBDKit.debug_hexdiff : NBDKit.buf -&gt; NBDKit.buf -&gt; string option -&gt;
                        int64 -&gt; unit
</pre>
<p>In <b><a href="/docs/linux/man/3-nbdkit-python-plugin/">nbdkit-python-plugin</a></b>(3):</p>

<pre> import nbdkit
 nbdkit.debug_hexdump(bytes, prefix, start)
 nbdkit.debug_hexdiff(bytes, bytes, prefix, start)
</pre>
<p>In <b>nbdkit-rust-plugin</b>(3):</p>

<pre> use nbdkit::*;
 debug_hexdump(buf, prefix, start);
 debug_hexdiff(buf1, buf2, prefix, start);
</pre> <h2>HISTORY</h2>
<p>&quot;nbdkit_debug_hexdump&quot; was added in nbdkit 1.46.</p>
<p>&quot;nbdkit_debug_hexdiff&quot; was added in nbdkit 1.48.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit_debug</b>(3), <b>nbdkit-plugin</b>(3), <b>nbdkit-filter</b>(3), <b><a href="/docs/linux/man/1-nbdkit-checkwrite-filter/">nbdkit-checkwrite-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-evil-filter/">nbdkit-evil-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbddump/">nbddump</a></b>(1), <b><a href="/docs/linux/man/1-hexdump/">hexdump</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
