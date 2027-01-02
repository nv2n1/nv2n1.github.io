---
title: "nbdkit_nanosleep(3)"
name: "nbdkit_nanosleep"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit_nanosleep/"
description: "nbdkit_nanosleep – suspend the current thread for nbdkit"
---

<p>nbdkit_nanosleep – suspend the current thread for nbdkit</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;nbdkit-plugin.h&gt;
 int nbdkit_nanosleep (unsigned sec, unsigned nsec);</code></pre><h2>DESCRIPTION</h2>
<p>The utility function &quot;nbdkit_nanosleep&quot; suspends the current <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1) thread for &quot;sec&quot; seconds plus &quot;nsec&quot; nanoseconds.</p>
<p>Plugins or filters that need to sleep may call <b>sleep</b>(2), <b><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></b>(2) and similar. However that can cause nbdkit to delay excessively when shutting down (since the server must wait for any plugin or filter which is sleeping). The purpose of this function is to provide a way for sleeps to be interrupted when nbdkit is shutting down.</p>
<p>Use <b>nbdkit_parse_delay</b>(3) to parse delays and sleeps from configuration parameters for use by this function.</p> <h2>RETURN VALUE</h2>
<p>This function returns 0 if it slept at least as many seconds and nanoseconds as requested.</p>
<p>If there is an error it calls <b>nbdkit_error</b>(3) and returns -1. Attempts to sleep more than &quot;INT_MAX&quot; seconds are treated as an error.</p> <h2>LANGUAGE BINDINGS</h2>
<p>In <b>nbdkit-ocaml-plugin</b>(3):</p>

<pre> NBDKit.nanosleep : int -&gt; int -&gt; unit
</pre>
<p>In <b><a href="/docs/linux/man/3-nbdkit-python-plugin/">nbdkit-python-plugin</a></b>(3):</p>

<pre> import nbdkit
 nbdkit.nanosleep(sec, nsec)
</pre> <h2>HISTORY</h2>
<p>&quot;nbdkit_nanosleep&quot; was added in nbdkit 1.16.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit_shutdown</b>(3), <b>nbdkit-plugin</b>(3), <b>nbdkit-filter</b>(3), <b><a href="/docs/linux/man/1-nbdkit-delay-filter/">nbdkit-delay-filter</a></b>(1), <b>nbdkit_parse_delay</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
