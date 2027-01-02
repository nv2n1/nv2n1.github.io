---
title: "nbdkit_set_error(3)"
name: "nbdkit_set_error"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit_set_error/"
description: "nbdkit_error, nbdkit_verror, nbdkit_set_error – return an error from nbdkit plugins"
---

<p>nbdkit_error, nbdkit_verror, nbdkit_set_error – return an error from nbdkit plugins</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;nbdkit-plugin.h&gt;
 void nbdkit_error (const char *fs, ...);
 void nbdkit_verror (const char *fs, va_list args);
 void nbdkit_set_error (int err);</code></pre><h2>DESCRIPTION</h2>
<p>If there is an error in your plugin, the plugin should call &quot;nbdkit_error&quot; to report an error message. Then the callback should return the appropriate error indication, eg. &quot;NULL&quot; or -1.</p>
<p>&quot;nbdkit_error&quot; works like <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3). &quot;nbdkit_verror&quot; works like <b><a href="/docs/linux/man/3-vprintf/">vprintf</a></b>(3).</p>
<p>For convenience, &quot;nbdkit_error&quot; preserves the value of &quot;errno&quot;, and also supports the glibc extension of a single %m in a format string expanding to strerror(errno), even on platforms that don't support that natively.</p> <h3>Example</h3>
<pre> int
 my_pread (void *handle, void *buf, uint32_t count, uint64_t offset,
           uint32_t flags)
 {
   char *bounce_buffer = malloc (SECTOR_SIZE);
   if (bounce_buffer == NULL) {
     nbdkit_error (&quot;malloc: %m&quot;);
     return -1;
   }
   //...
 }
</pre> <h3>Setting errno</h3>
<p>For callbacks which serve data to the client, the plugin may call &quot;nbdkit_set_error&quot; to influence the errno that will be sent back to the client.</p>
<p>If the call to &quot;nbdkit_set_error&quot; is omitted while serving data, then the global variable &quot;errno&quot; may be used. For plugins which have &quot;.errno_is_preserved != 0&quot; the server will use &quot;errno&quot;. In plugins written in non-C languages, we usually cannot trust that &quot;errno&quot; will be preserved when returning from that language to C. In that case, either the plugin must call &quot;nbdkit_set_error&quot; or hard-coded &quot;EIO&quot; is used.</p> <h3>Interaction with <i>--log</i> option</h3>
<p>The nbdkit <i>--log</i> option controls where error messages are sent. The default is to send error messages to stderr, unless nbdkit forks into the background in which case they are sent to syslog. For more information read the description in <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1).</p> <h3>Timestamps</h3>
<p>&quot;nbdkit_error&quot; does not timestamp messages. To add timestamps, see <b>nbdkit_timestamp</b>(3).</p> <h2>LANGUAGE BINDINGS</h2>
<p>Most language bindings do not expose these functions explicitly. Instead you are expected to throw an exception on error which is implicitly turned into a call to &quot;nbdkit_error&quot;. Read the documentation for the language binding to find out how errors are handled.</p> <h2>HISTORY</h2>
<p>&quot;nbdkit_error&quot; and &quot;nbdkit_verror&quot; were present in nbdkit 0.1.0. &quot;nbdkit_set_error&quot; was added in nbdkit 1.2.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit_debug</b>(3), <b>nbdkit_timestamp</b>(3), <b>nbdkit-plugin</b>(3), <b>nbdkit-filter</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
