---
title: "nbdkit_strndup_intern(3)"
name: "nbdkit_strndup_intern"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit_strndup_intern/"
description: "nbdkit_strdup_intern, nbdkit_strndup_intern, nbdkit_printf_intern, nbdkit_vprintf_intern – create a string with limited lifetime for nbdkit"
---

<p>nbdkit_strdup_intern, nbdkit_strndup_intern, nbdkit_printf_intern, nbdkit_vprintf_intern – create a string with limited lifetime for nbdkit</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;nbdkit-plugin.h&gt;
 const char *nbdkit_strdup_intern (const char *str);
 const char *nbdkit_strndup_intern (const char *str, size_t n);
 const char *nbdkit_printf_intern (const char *fmt, ...);
 const char *nbdkit_vprintf_intern (const char *fmt, va_list ap);</code></pre><h2>DESCRIPTION</h2>
<p>Some callbacks are specified to return &quot;const char *&quot;, even when a plugin may not have a suitable compile-time constant to return. Returning dynamically-allocated memory for such a callback would induce a memory leak or otherwise complicate the plugin to perform additional bookkeeping. For these cases, nbdkit provides several convenience functions for creating a copy of a string for better lifetime management.</p> <h3>nbdkit_strdup_intern</h3> <h3>nbdkit_strndup_intern</h3>
<p>Returns a copy of &quot;str&quot;, possibly limited to a maximum of &quot;n&quot; bytes. After calling this, the plugin may free &quot;str&quot; and use this copy in its place.</p>
<p>If the copy is created outside the scope of a connection (such as during &quot;.load&quot; or &quot;.config&quot;), the lifetime of the copy will last at least through &quot;.unload&quot;.</p>
<p>If the copy is created after a client has triggered a connection (such as during &quot;.preconnect&quot; or &quot;.open&quot;), the lifetime will last at least through &quot;.close&quot;, but the copy is not safe to share with other connections.</p> <h3>&quot;nbdkit_printf_intern&quot;</h3> <h3>&quot;nbdkit_vprintf_intern&quot;</h3>
<p>Return a string created from a format template, with a lifetime longer than the current connection. These are shorthand for passing &quot;fmt&quot; to <b><a href="/docs/linux/man/3-asprintf/">asprintf</a></b>(3) on a temporary string, then passing that result to &quot;nbdkit_strdup_intern&quot;.</p> <h2>RETURN VALUE</h2>
<p>These functions return a string. This returned string <i>must not</i> be freed by the caller. It will be freed by nbdkit.</p>
<p>If there is an error they call <b>nbdkit_error</b>(3) and return -1.</p> <h2>HISTORY</h2>
<p>The intern functions were added in nbdkit 1.24.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-filter</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
