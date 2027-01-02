---
title: "nbdkit_stdio_safe(3)"
name: "nbdkit_stdio_safe"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit_stdio_safe/"
description: "nbdkit_stdio_safe – is it safe to interact with stdin and stdout"
---

<p>nbdkit_stdio_safe – is it safe to interact with stdin and stdout</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;nbdkit-plugin.h&gt;
 int nbdkit_stdio_safe (void);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;nbdkit_stdio_safe&quot; utility function returns whether or not it is safe to interact with stdin and stdout during the configuration phase.</p>
<p>This is needed because when the nbdkit <i>-s</i> option is used the plugin must not directly interact with stdin, because that would interfere with network communication.</p>
<p>The result of this function only matters in callbacks up to &quot;.config_complete&quot;. Once nbdkit reaches &quot;.get_ready&quot;, the plugin should assume that nbdkit may have closed the original stdin and stdout in order to become a daemon.</p>
<p><b><a href="/docs/linux/man/3-nbdkit-sh-plugin/">nbdkit-sh-plugin</a></b>(3) uses this function to determine whether it is safe to support &quot;script=-&quot; to read a script from stdin. Also constructs like &quot;password=-&quot; (see <b>nbdkit_read_password</b>(3)) are disabled when reading from stdio is not safe.</p> <h2>RETURN VALUE</h2>
<p>The function returns 1 (safe) or 0 (not safe).</p>
<p>It cannot return an error.</p> <h2>LANGUAGE BINDINGS</h2>
<p>In <b>nbdkit-ocaml-plugin</b>(3):</p>

<pre> NBDKit.stdio_safe : unit -&gt; bool
</pre>
<p>In <b><a href="/docs/linux/man/3-nbdkit-python-plugin/">nbdkit-python-plugin</a></b>(3):</p>

<pre> import nbdkit
 is_safe = nbdkit.stdio_safe()
</pre>
<p>In <b>nbdkit-rust-plugin</b>(3):</p>

<pre> use nbdkit::*;
 pub fn is_stdio_safe() -&gt; bool
</pre> <h2>HISTORY</h2>
<p>&quot;nbdkit_stdio_safe&quot; was added in nbdkit 1.20.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit_read_password</b>(3), <b>nbdkit-plugin</b>(3), <b>nbdkit-filter</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
