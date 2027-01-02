---
title: "nbdkit_name(3)"
name: "nbdkit_name"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit_name/"
description: "nbdkit_name – get the name of the nbdkit instance"
---

<p>nbdkit_name – get the name of the nbdkit instance</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;nbdkit-plugin.h&gt;
 const char *nbdkit_name (void);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit_name&quot; returns the name of the nbdkit instance. This is the string which was set through the nbdkit <i>--name</i> parameter. If the name was not set, this returns &quot;NULL&quot;.</p> <h2>RETURN VALUE</h2>
<p>The function returns a constant string, valid for the lifetime of the process, or &quot;NULL&quot;. Note that returning &quot;NULL&quot; is not an error.</p> <h2>LANGUAGE BINDINGS</h2>
<p>In <b>nbdkit-ocaml-plugin</b>(3):</p>

<pre> NBDKit.name : unit -&gt; string option
</pre>
<p>In <b><a href="/docs/linux/man/3-nbdkit-python-plugin/">nbdkit-python-plugin</a></b>(3):</p>

<pre> import nbdkit
 name = nbdkit.name()
</pre>
<p>In <b>nbdkit-rust-plugin</b>(3):</p>

<pre> use nbdkit::*;
 pub fn name() -&gt; Option&lt;String&gt;
</pre> <h2>HISTORY</h2>
<p>&quot;nbdkit_name&quot; was added in nbdkit 1.48.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-filter</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
