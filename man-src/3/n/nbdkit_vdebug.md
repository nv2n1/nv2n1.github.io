---
title: "nbdkit_vdebug(3)"
name: "nbdkit_vdebug"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit_vdebug/"
description: "nbdkit_debug, nbdkit_vdebug – print debugging messages for nbdkit"
---

<p>nbdkit_debug, nbdkit_vdebug – print debugging messages for nbdkit</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;nbdkit-plugin.h&gt;
 void nbdkit_debug (const char *fs, ...);
 void nbdkit_vdebug (const char *fs, va_list args);</code></pre><h2>DESCRIPTION</h2>
<p>Use &quot;nbdkit_debug&quot; or &quot;nbdkit_vdebug&quot; to print debug messages from your plugin or filter.</p>
<p>These functions send the debug message to stderr. Debug messages are only emitted when the server is in verbose mode (nbdkit <i>-v</i> option)</p>
<p>&quot;nbdkit_debug&quot; works like <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3). &quot;nbdkit_vdebug&quot; works like <b><a href="/docs/linux/man/3-vprintf/">vprintf</a></b>(3).</p>
<p>For convenience both these functions preserve the value of &quot;errno&quot;, and also support the glibc extension of a single %m in a format string expanding to strerror(errno), even on platforms that don't support that natively.</p>
<p>&quot;nbdkit_debug&quot; does not timestamp messages. To add timestamps, see <b>nbdkit_timestamp</b>(3).</p> <h2>LANGUAGE BINDINGS</h2>
<p>In <b>nbdkit-golang-plugin</b>(3):</p>

<pre> import &quot;libguestfs.org/nbdkit&quot;
 nbdkit.Debug(msg)
</pre>
<p>In <b>nbdkit-ocaml-plugin</b>(3):</p>

<pre> NBDKit.debug : ('a, unit, string, unit) format4 -&gt; 'a
</pre>
<p>In <b>nbdkit-perl-plugin</b>(3):</p>

<pre> Nbdkit::debug ($msg);
</pre>
<p>In <b><a href="/docs/linux/man/3-nbdkit-python-plugin/">nbdkit-python-plugin</a></b>(3):</p>

<pre> import nbdkit
 nbdkit.debug(str)
</pre>
<p>In <b>nbdkit-rust-plugin</b>(3):</p>

<pre> use nbdkit::*;
 debug!(fs, ...);
</pre> <h2>HISTORY</h2>
<p>&quot;nbdkit_debug&quot; was present in nbdkit 0.1.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit_debug_hexdiff</b>(3), <b>nbdkit_debug_hexdump</b>(3), <b>nbdkit_error</b>(3), <b>nbdkit_timestamp</b>(3), <b>nbdkit-plugin</b>(3), <b>nbdkit-filter</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
