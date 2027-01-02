---
title: "nbdkit_parse_size(3)"
name: "nbdkit_parse_size"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit_parse_size/"
description: "nbdkit_parse_size – parse human-readable size strings for nbdkit"
---

<p>nbdkit_parse_size – parse human-readable size strings for nbdkit</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;nbdkit-plugin.h&gt;
 int64_t nbdkit_parse_size (const char *str);</code></pre><h2>DESCRIPTION</h2>
<p>Use the &quot;nbdkit_parse_size&quot; utility function to parse human-readable size strings such as &quot;100M&quot; into the size in bytes.</p>
<p>The &quot;str&quot; parameter is a string in a number of common formats.</p> <h2>RETURN VALUE</h2>
<p>The function returns the size in bytes.</p>
<p>If there is an error it calls <b>nbdkit_error</b>(3) and returns -1.</p> <h2>LANGUAGE BINDINGS</h2>
<p>In <b>nbdkit-ocaml-plugin</b>(3):</p>

<pre> NBDKit.parse_size : string -&gt; int64
</pre>
<p>In <b><a href="/docs/linux/man/3-nbdkit-python-plugin/">nbdkit-python-plugin</a></b>(3):</p>

<pre> import nbdkit
 size = nbdkit.parse_size(str)
</pre>
<p>In <b>nbdkit-rust-plugin</b>(3):</p>

<pre> use nbdkit::*;
 pub fn parse_size(s: &amp;str) -&gt; Result&lt;i64&gt;
</pre>
<p>In <b><a href="/docs/linux/man/3-nbdkit-sh-plugin/">nbdkit-sh-plugin</a></b>(3), &quot;nbdkit_parse_size&quot; is called implicitly to parse the output of &quot;get_size&quot; and other methods.</p> <h2>HISTORY</h2>
<p>&quot;nbdkit_parse_size&quot; was present in nbdkit 0.1.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit_parse_bool</b>(3), <b>nbdkit_parse_delay</b>(3), <b>nbdkit_parse_int</b>(3), <b>nbdkit_parse_probability</b>(3), <b>nbdkit-plugin</b>(3), <b>nbdkit-filter</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
