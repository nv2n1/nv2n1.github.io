---
title: "nbdkit_parse_bool(3)"
name: "nbdkit_parse_bool"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit_parse_bool/"
description: "nbdkit_parse_bool – parse human-readable boolean strings for nbdkit"
---

<p>nbdkit_parse_bool – parse human-readable boolean strings for nbdkit</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;nbdkit-plugin.h&gt;
 int nbdkit_parse_bool (const char *str);</code></pre><h2>DESCRIPTION</h2>
<p>Use the &quot;nbdkit_parse_bool&quot; utility function to parse human-readable strings such as &quot;on&quot;, &quot;off&quot;, &quot;true&quot;, &quot;no&quot; etc into a boolean value.</p> <h2>RETURN VALUE</h2>
<p>The function returns 0 or 1 if the parse was successful.</p>
<p>If there is an error it calls <b>nbdkit_error</b>(3) and returns -1.</p> <h2>LANGUAGE BINDINGS</h2>
<p>In <b>nbdkit-ocaml-plugin</b>(3):</p>

<pre> NBDKit.parse_bool : string -&gt; bool
</pre>
<p>In <b><a href="/docs/linux/man/3-nbdkit-python-plugin/">nbdkit-python-plugin</a></b>(3):</p>

<pre> import nbdkit
 bool = nbdkit.parse_bool(str)
</pre>
<p>In <b>nbdkit-rust-plugin</b>(3):</p>

<pre> use nbdkit::*;
 pub fn parse_bool(s: &amp;str) -&gt; Result&lt;bool&gt;
</pre> <h2>HISTORY</h2>
<p>&quot;nbdkit_parse_bool&quot; was added in nbdkit 1.8.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit_parse_delay</b>(3), <b>nbdkit_parse_int</b>(3), <b>nbdkit_parse_probability</b>(3), <b>nbdkit_parse_size</b>(3), <b>nbdkit-plugin</b>(3), <b>nbdkit-filter</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
