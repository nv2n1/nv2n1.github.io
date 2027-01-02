---
title: "nbdkit_absolute_path(3)"
name: "nbdkit_absolute_path"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit_absolute_path/"
description: "nbdkit_realpath, nbdkit_absolute_path – convert relative to absolute paths for nbdkit"
---

<p>nbdkit_realpath, nbdkit_absolute_path – convert relative to absolute paths for nbdkit</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;nbdkit-plugin.h&gt;
 char *nbdkit_realpath (const char *filename);
 char *nbdkit_absolute_path (const char *filename);</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1) usually (not always) changes directory to <i>/</i> before it starts serving connections. This means that any relative paths passed during configuration will not work when the server is running. In a naive implementation of a plugin, a configuration like</p>

<pre> nbdkit plugin file=disk.img
</pre>
<p>might attempt to open <i>/disk.img</i> instead of the file in the user's current directory.</p>
<p>To avoid this problem, you can:</p>
<ul> <li>convert relative paths to absolute paths using one of the functions described here, or</li> <li>open the file at configure time and store the file descriptor.</li>
</ul> <h3>nbdkit_realpath</h3>
<p>The utility function &quot;nbdkit_realpath&quot; converts any path to an absolute path, resolving symlinks. Under the hood it uses the <b><a href="/docs/linux/man/3-realpath/">realpath</a></b>(3) function, and thus it fails if the path does not exist, or it is not possible to access components of the path.</p>
<p>This function works <i>only</i> when used in the &quot;.config&quot;, &quot;.config_complete&quot; and &quot;.get_ready&quot; callbacks.</p> <h3>nbdkit_absolute_path</h3>
<p>The utility function &quot;nbdkit_absolute_path&quot; converts any path to an absolute path: if it is relative, then all this function does is prepend the current working directory to the path, with no extra checks.</p>
<p>Unlike &quot;nbdkit_realpath&quot;, this function does not check that the file exists.</p>
<p>This function works <i>only</i> when used in the &quot;.config&quot;, &quot;.config_complete&quot; and &quot;.get_ready&quot; callbacks.</p> <h2>RETURN VALUE</h2>
<p>On success these functions return a newly allocated string. The returned string must be freed by the caller.</p>
<p>On error these call <b>nbdkit_error</b>(3) and return &quot;NULL&quot;.</p> <h2>LANGUAGE BINDINGS</h2>
<p>In <b>nbdkit-ocaml-plugin</b>(3):</p>

<pre> NBDKit.realpath : string -&gt; string
</pre> <h2>HISTORY</h2>
<p>&quot;nbdkit_absolute_path&quot; was present in nbdkit 0.1.0.</p>
<p>&quot;nbdkit_realpath&quot; was added in nbdkit 1.4.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-filter</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
