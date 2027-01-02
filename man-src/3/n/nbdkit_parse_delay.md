---
title: "nbdkit_parse_delay(3)"
name: "nbdkit_parse_delay"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit_parse_delay/"
description: "nbdkit_parse_delay – parse human-readable delays and sleeps for nbdkit"
---

<p>nbdkit_parse_delay – parse human-readable delays and sleeps for nbdkit</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;nbdkit-plugin.h&gt;
 int nbdkit_parse_delay (const char *what, const char *str,
                         unsigned *sec, unsigned *nsec);</code></pre><h2>DESCRIPTION</h2>
<p>The utility function &quot;nbdkit_parse_delay&quot; can be used to parse configuration parameters on the <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1) command line specifying delays and sleeps.</p>
<p>The &quot;str&quot; parameter is a string in one of the following formats:</p>
<dl> 
<dt>1</dt> 
 
<dt>1.2</dt> 
 
<dt>&quot;1.2s&quot;</dt> 
<dd>Seconds</dd> 
<dt>&quot;1.2ms&quot;</dt> 
 
<dt>&quot;120ms&quot;</dt> 
<dd>Milliseconds</dd> 
<dt>&quot;1.2us&quot;</dt> 
 
<dt>&quot;1.2μs&quot;</dt> 
 
<dt>&quot;120μs&quot;</dt> 
<dd>Microseconds</dd> 
<dt>&quot;1ns&quot;</dt> 
<dd>Nanoseconds, the smallest possible time division for this function.</dd>
</dl>
<p>The &quot;what&quot; parameter is printed in error messages to provide context.</p>
<p>The output (&quot;sec&quot;, &quot;nsec&quot;) can be passed straight to <b>nbdkit_nanosleep</b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success the function returns 0. If &quot;sec != NULL&quot;, set *sec to the parsed seconds. If &quot;nsec != NULL&quot;, set *nsec to the parsed nanoseconds. If either &quot;sec == NULL&quot; or &quot;nsec == NULL&quot;, the parsing is done but the corresponding result is discarded.</p>
<p>If there is an error it calls <b>nbdkit_error</b>(3) and returns -1. On error *sec and *nsec are always unchanged.</p> <h2>LANGUAGE BINDINGS</h2>
<p>In <b>nbdkit-ocaml-plugin</b>(3):</p>

<pre> NBDKit.parse_delay : string -&gt; string -&gt; int * int
</pre>
<p>In <b><a href="/docs/linux/man/3-nbdkit-python-plugin/">nbdkit-python-plugin</a></b>(3):</p>

<pre> import nbdkit
 (sec, nsec) = nbdkit.parse_delay(what, str)
</pre> <h2>HISTORY</h2>
<p>&quot;nbdkit_parse_delay&quot; was added in nbdkit 1.40.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit_parse_bool</b>(3), <b>nbdkit_parse_int</b>(3), <b>nbdkit_parse_probability</b>(3), <b>nbdkit_parse_size</b>(3), <b>nbdkit_nanosleep</b>(3), <b>nbdkit-plugin</b>(3), <b>nbdkit-filter</b>(3), <b><a href="/docs/linux/man/1-nbdkit-delay-filter/">nbdkit-delay-filter</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
