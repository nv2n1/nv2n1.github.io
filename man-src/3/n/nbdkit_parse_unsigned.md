---
title: "nbdkit_parse_unsigned(3)"
name: "nbdkit_parse_unsigned"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit_parse_unsigned/"
description: "nbdkit_parse_unsigned – parse numbers for nbdkit"
---

<p>nbdkit_parse_int, nbdkit_parse_unsigned, nbdkit_parse_int8_t, nbdkit_parse_int16_t, nbdkit_parse_int32_t, nbdkit_parse_int64_t, nbdkit_parse_uint8_t, nbdkit_parse_uint16_t, nbdkit_parse_uint32_t, nbdkit_parse_uint64_t - parse numbers for nbdkit</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;nbdkit-plugin.h&gt;
 int nbdkit_parse_int (const char *what, const char *str, int *r);
 int nbdkit_parse_unsigned (const char *what,
                            const char *str, unsigned *r);
 int nbdkit_parse_int8_t (const char *what,
                          const char *str, int8_t *r);
 int nbdkit_parse_uint8_t (const char *what,
                           const char *str, uint8_t *r);
 int nbdkit_parse_int16_t (const char *what,
                           const char *str, int16_t *r);
 int nbdkit_parse_uint16_t (const char *what,
                            const char *str, uint16_t *r);
 int nbdkit_parse_int32_t (const char *what,
                           const char *str, int32_t *r);
 int nbdkit_parse_uint32_t (const char *what,
                            const char *str, uint32_t *r);
 int nbdkit_parse_int64_t (const char *what,
                           const char *str, int64_t *r);
 int nbdkit_parse_uint64_t (const char *what,
                            const char *str, uint64_t *r);</code></pre><h2>DESCRIPTION</h2>
<p>Parse string &quot;str&quot; into an integer of various types. These functions parse a decimal, hexadecimal (&quot;0x...&quot;) or octal (&quot;0...&quot;) number.</p>
<p>These functions deal correctly with overflow, out of range and parse errors, and you should use them instead of unsafe functions like <b><a href="/docs/linux/man/3-sscanf/">sscanf</a></b>(3), <b><a href="/docs/linux/man/3-atoi/">atoi</a></b>(3) and similar.</p>
<p>The &quot;what&quot; parameter is printed in error messages to provide context. It should usually be a short descriptive string of what you are trying to parse, eg:</p>

<pre> if (nbdkit_parse_int (&quot;random seed&quot;, value, &amp;seed) == -1)
   return -1;
</pre>
<p>might print an error:</p>

<pre> random seed: could not parse number: &quot;lalala&quot;
</pre> <h2>RETURN VALUE</h2>
<p>On success the functions return 0. If &quot;r != NULL&quot;, they set *r to the parsed value. If &quot;r == NULL&quot;, the parsing is done but the result is discarded.</p>
<p>On error, <b>nbdkit_error</b>(3) is called and the functions return -1. On error *r is always unchanged.</p> <h2>HISTORY</h2>
<p>&quot;nbdkit_parse_int&quot; and the others were added in nbdkit 1.16.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit_parse_bool</b>(3), <b>nbdkit_parse_delay</b>(3), <b>nbdkit_parse_probability</b>(3), <b>nbdkit_parse_size</b>(3), <b>nbdkit-plugin</b>(3), <b>nbdkit-filter</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
