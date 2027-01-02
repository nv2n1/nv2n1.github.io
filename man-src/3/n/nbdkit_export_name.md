---
title: "nbdkit_export_name(3)"
name: "nbdkit_export_name"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit_export_name/"
description: "nbdkit_export_name – get the NBD export name for nbdkit"
---

<p>nbdkit_export_name – get the NBD export name for nbdkit</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;nbdkit-plugin.h&gt;
 const char *nbdkit_export_name (void);</code></pre><h2>DESCRIPTION</h2>
<p>Return the optional NBD export name if one was negotiated with the current client (this uses thread-local magic so no parameter is required).</p>
<p>The export name is a free-form text string, it is not necessarily a path or filename and it does not need to begin with a '/' character. The NBD protocol describes the empty string (&quot;&quot;) as a representing a &quot;default export&quot; or to be used in cases where the export name does not make sense.</p>
<p><b>The export name is untrusted client data, be cautious when parsing it.</b></p> <h2>RETURN VALUE</h2>
<p>The function returns a string. The returned string is valid at least through the &quot;.close&quot; of the current connection, but if you need to store it in the plugin for use by more than one client you must copy it.</p>
<p>If there is an error it calls <b>nbdkit_error</b>(3) and returns &quot;NULL&quot;.</p> <h2>LANGUAGE BINDINGS</h2>
<p>In <b>nbdkit-ocaml-plugin</b>(3):</p>

<pre> NBDKit.export_name : unit -&gt; string
</pre>
<p>In <b><a href="/docs/linux/man/3-nbdkit-python-plugin/">nbdkit-python-plugin</a></b>(3):</p>

<pre> import nbdkit
 name = nbdkit.export_name()
</pre>
<p>In <b>nbdkit-rust-plugin</b>(3):</p>

<pre> use nbdkit::*;
 pub fn export_name() -&gt; std::result::Result&lt;String, Box&lt;dyn error::Error&gt;&gt;
</pre>
<p>In <b><a href="/docs/linux/man/3-nbdkit-sh-plugin/">nbdkit-sh-plugin</a></b>(3) the export name is available as parameter $3 of the &quot;open&quot; method.</p> <h2>HISTORY</h2>
<p>&quot;nbdkit_export_name&quot; was added in nbdkit 1.16.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit_is_tls</b>(3), <b>nbdkit-plugin</b>(3), <b>nbdkit-filter</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
