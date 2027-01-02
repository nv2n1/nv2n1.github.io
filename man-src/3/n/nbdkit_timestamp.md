---
title: "nbdkit_timestamp(3)"
name: "nbdkit_timestamp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit_timestamp/"
description: "nbdkit_timestamp – generate a timestamp for log messages"
---

<p>nbdkit_timestamp – generate a timestamp for log messages</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;nbdkit-plugin.h&gt;
 const char *nbdkit_timestamp (void);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit_timestamp&quot; generates a timestamp as a printable string which may be added to debug or error messages (see <b>nbdkit_debug</b>(3), <b>nbdkit_error</b>(3)).</p>
<p>It can be used like this:</p>

<pre> nbdkit_debug (&quot;%s: this is a debug message&quot;, nbdkit_timestamp ());
</pre>
<p>which would produce a debug message like this:</p>

<pre> debug: 2026-01-01 12:00:00.000333: this is a debug message
</pre>
<p>The timestamps show the wallclock time in approximately ISO 8601 format, but less ugly. They are always shown in UTC, in 24 hour notation, to the nearest microsecond. (On Windows, timestamps use the same format but are rounded to the nearest millisecond.)</p>
<p>You can also separate the <b>nbdkit_timestamp()</b> call from the place where it is used, allowing you to accurately timestamp, for example, the point when a system call was invoked:</p>

<pre> const char *ts = nbdkit_timestamp ();
 int r = pwrite (fd, ...);
 if (r == -1) {
   /* The error message shows the time that pwrite started. */
   nbdkit_error (&quot;%s: pwrite: %m&quot;, ts);
   return -1;
 }
</pre> <h2>RETURN VALUE</h2>
<p>The function returns a constant string allocated in thread-local storage. The string is valid until the next call to &quot;nbdkit_timestamp&quot; in the same thread.</p>
<p>It never returns &quot;NULL&quot;. In the (very unlikely) case that there was an error generating the timestamp, the string &quot;!&quot; is returned.</p> <h2>LANGUAGE BINDINGS</h2>
<p>In <b>nbdkit-ocaml-plugin</b>(3):</p>

<pre> NBDKit.timestamp : unit -&gt; string
</pre>
<p>In <b><a href="/docs/linux/man/3-nbdkit-python-plugin/">nbdkit-python-plugin</a></b>(3):</p>

<pre> import nbdkit
 ts = nbdkit.timestamp()
</pre>
<p>In <b>nbdkit-rust-plugin</b>(3):</p>

<pre> use nbdkit::*;
 pub fn timestamp() -&gt; String
</pre> <h2>HISTORY</h2>
<p>&quot;nbdkit_timestamp&quot; was added in nbdkit 1.48.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit_debug</b>(3), <b>nbdkit_error</b>(3), <b>nbdkit-plugin</b>(3), <b>nbdkit-filter</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
