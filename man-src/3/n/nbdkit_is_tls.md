---
title: "nbdkit_is_tls(3)"
name: "nbdkit_is_tls"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit_is_tls/"
description: "nbdkit_is_tls – get TLS status of the connection for nbdkit"
---

<p>nbdkit_is_tls – get TLS status of the connection for nbdkit</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;nbdkit-plugin.h&gt;
 int nbdkit_is_tls (void);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit_is_tls&quot; returns true if and only if TLS negotiation has been completed on the current connection. An <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1) plugin may use &quot;nbdkit_is_tls&quot; to limit connections according to whether the client connection is protected by TLS. This function uses thread-local magic so no parameter is required</p>
<p><b><a href="/docs/linux/man/1-nbdkit-tls-fallback-filter/">nbdkit-tls-fallback-filter</a></b>(1) and the nbdkit <i>--tls=require</i> option are other alternatives.</p> <h2>RETURN VALUE</h2>
<p>The function returns 1 (true) if TLS negotiation has been completed, or 0 (false) if not.</p>
<p>If there is an error it calls <b>nbdkit_error</b>(3) and returns -1.</p> <h2>LANGUAGE BINDINGS</h2>
<p>In <b>nbdkit-ocaml-plugin</b>(3):</p>

<pre> NBDKit.is_tls : unit -&gt; bool
</pre>
<p>In <b><a href="/docs/linux/man/3-nbdkit-python-plugin/">nbdkit-python-plugin</a></b>(3):</p>

<pre> import nbdkit
 tls = nbdkit.is_tls()
</pre>
<p>In <b>nbdkit-rust-plugin</b>(3):</p>

<pre> use nbdkit::*;
 pub fn is_tls() -&gt; Result&lt;bool&gt;
</pre>
<p>In <b><a href="/docs/linux/man/3-nbdkit-sh-plugin/">nbdkit-sh-plugin</a></b>(3) the TLS flag is available as parameter $4 of the &quot;open&quot; method.</p> <h2>HISTORY</h2>
<p>&quot;nbdkit_is_tls&quot; was added in nbdkit 1.22.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit_export_name</b>(3), <b>nbdkit-plugin</b>(3), <b>nbdkit-filter</b>(3), <b><a href="/docs/linux/man/1-nbdkit-tls/">nbdkit-tls</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-tls-fallback-filter/">nbdkit-tls-fallback-filter</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
