---
title: "nbdkit_disconnect(3)"
name: "nbdkit_disconnect"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit_disconnect/"
description: "nbdkit_shutdown, nbdkit_disconnect – request shutdown or client disconnection"
---

<p>nbdkit_shutdown, nbdkit_disconnect – request shutdown or client disconnection</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;nbdkit-plugin.h&gt;
 void nbdkit_shutdown (void);
 void nbdkit_disconnect (int force);</code></pre><h2>DESCRIPTION</h2>
<p>Plugins and filters can call <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3) in the configuration phase (before and including &quot;.get_ready&quot;, but not in connected callbacks).</p>
<p>Once nbdkit has started serving connections, plugins and filters should not call <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3). However they may instruct nbdkit to shut down by calling &quot;nbdkit_shutdown&quot;, or to disconnect a single client by calling &quot;nbdkit_disconnect&quot;.</p> <h3>nbdkit_shutdown</h3>
<p>&quot;nbdkit_shutdown&quot; requests nbdkit to shut down asynchronously and returns (<b>note</b> that it does <b>not</b> exit the process immediately).</p>
<p>It ensures that the plugin and all filters are unloaded cleanly which may take some time. Further callbacks from nbdkit into the plugin or filter may occur after you have called this.</p> <h3>nbdkit_disconnect</h3>
<p>&quot;nbdkit_disconnect&quot; requests that the current client connection be disconnected. It does not affect other connections, and it does not stop the same client from trying to reconnect.</p>
<p>It is only useful from connected callbacks — that is, after (but not including) &quot;.open&quot;, and before &quot;.close&quot;. To reject a client in &quot;.preconnect&quot;, &quot;.open&quot; or &quot;.list_exports&quot; you should return an error instead.</p>
<p>If &quot;force&quot; is true, nbdkit will disconnect the client immediately, and the client will not receive any response to the current command or any other commands in flight in parallel threads. If &quot;force&quot; is false, nbdkit will not accept any new commands from the client (failing all commands other than &quot;NBD_CMD_DISC&quot; with &quot;ESHUTDOWN&quot;), but will allow existing commands to complete gracefully. Either way, the next callback for the current connection should be &quot;.close&quot;.</p> <h2>LANGUAGE BINDINGS</h2>
<p>In <b>nbdkit-ocaml-plugin</b>(3):</p>

<pre> NBDKit.shutdown : unit -&gt; unit
 NBDKit.disconnect : bool -&gt; unit
</pre>
<p>In <b><a href="/docs/linux/man/3-nbdkit-python-plugin/">nbdkit-python-plugin</a></b>(3):</p>

<pre> import nbdkit
 nbdkit.shutdown()
 nbdkit.disconnect(force)
</pre>
<p>In <b>nbdkit-rust-plugin</b>(3):</p>

<pre> use nbdkit::*;
 pub fn shutdown()
 pub fn disconnect(force: bool)
</pre>
<p>In <b><a href="/docs/linux/man/3-nbdkit-sh-plugin/">nbdkit-sh-plugin</a></b>(3), there are various magic error codes that can be returned to indicate that shutdown or disconnection is needed. See that documentation for a full description.</p> <h2>HISTORY</h2>
<p>&quot;nbdkit_shutdown&quot; was added in nbdkit 1.20. &quot;nbdkit_disconnect&quot; was added in nbdkit 1.34.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-filter</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
