---
title: "nbdkit_parse_probability(3)"
name: "nbdkit_parse_probability"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit_parse_probability/"
description: "nbdkit_parse_probability – parse probabilities for nbdkit"
---

<p>nbdkit_parse_probability – parse probabilities for nbdkit</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;nbdkit-plugin.h&gt;
 int nbdkit_parse_probability (const char *what, const char *str,
                               double *ret);</code></pre><h2>DESCRIPTION</h2>
<p>Use the &quot;nbdkit_parse_probability&quot; utility function to parse probabilities. Common formats understood include: &quot;0.1&quot;, &quot;1e-1&quot;, &quot;10%&quot;, &quot;1:10&quot; or &quot;1/10&quot;, which all mean a probability of 1 in 10.</p>
<p>The &quot;what&quot; parameter is printed in error messages to provide context. The &quot;str&quot; parameter is the probability string.</p> <h2>RETURN VALUE</h2>
<p>On success the function returns 0. If &quot;ret != NULL&quot;, set *ret to the parsed value. If &quot;ret == NULL&quot;, the parsing is done but the result is discarded.</p>
<p>The probability is always a finite number ≥ 0.0, but <b>note the</b> <b>result may be larger than 1.0</b> (for example if &quot;str == &quot;200%&quot;&quot; then the function will set &quot;*ret = 2.0&quot;). If you want to clamp the upper bound the caller must do that.</p>
<p>On error, <b>nbdkit_error</b>(3) is called and -1 is returned. On error *ret is always unchanged.</p> <h2>LANGUAGE BINDINGS</h2>
<p>In <b>nbdkit-ocaml-plugin</b>(3):</p>

<pre> NBDKit.parse_probability : string -&gt; string -&gt; float
</pre>
<p>In <b><a href="/docs/linux/man/3-nbdkit-python-plugin/">nbdkit-python-plugin</a></b>(3):</p>

<pre> import nbdkit
 size = nbdkit.parse_probability(what, str)
</pre>
<p>In <b>nbdkit-rust-plugin</b>(3):</p>

<pre> use nbdkit::*;
 pub fn parse_probability(what: &amp;str, s: &amp;str) -&gt; Result&lt;f64&gt;
</pre> <h2>HISTORY</h2>
<p>&quot;nbdkit_parse_probability&quot; was added in nbdkit 1.36.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit_parse_bool</b>(3), <b>nbdkit_parse_delay</b>(3), <b>nbdkit_parse_int</b>(3), <b>nbdkit_parse_size</b>(3), <b>nbdkit-plugin</b>(3), <b>nbdkit-filter</b>(3), <b><a href="/docs/linux/man/1-nbdkit-error-filter/">nbdkit-error-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-evil-filter/">nbdkit-evil-filter</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
