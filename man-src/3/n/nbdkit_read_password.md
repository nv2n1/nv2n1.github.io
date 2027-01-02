---
title: "nbdkit_read_password(3)"
name: "nbdkit_read_password"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit_read_password/"
description: "nbdkit_read_password – read passwords and other secrets for nbdkit"
---

<p>nbdkit_read_password – read passwords and other secrets for nbdkit</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;nbdkit-plugin.h&gt;
 int nbdkit_read_password (const char *value, char **password);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;nbdkit_read_password&quot; utility function can be used to read passwords from config parameters.</p>
<p>The &quot;password&quot; result string is allocated by malloc, and so you may need to free it.</p> <h3>Example</h3>
<pre> char *password = NULL;
 static void
 myplugin_unload (void)
 {
   /* Free password when the plugin is unloaded. */
   free (password);
 }
 static int
 myplugin_config (const char *key, const char *value)
 {
   ..
   if (strcmp (key, &quot;password&quot;) == 0) {
     free (password);
     if (nbdkit_read_password (value, &amp;password) == -1)
       return -1;
   }
   ..
 }
</pre> <h3>Password directly on the command line</h3>
<p>A password may be used directly on the command line, eg:</p>

<pre> nbdkit myplugin password=mostsecret
</pre>
<p>This is insecure since any user on the same machine can see the command line.</p>
<p>&quot;-&quot; and &quot;+&quot; at the beginning of the value have a special meaning (see below). Therefore if the plaintext password begins with a &quot;-&quot; or &quot;+&quot; character then it must be passed in a file.</p> <h3>Password from a file</h3>
<p>Use &quot;+FILENAME&quot; to read from a file:</p>

<pre> nbdkit myplugin password=+/tmp/secret
</pre> <h3>Password from a file descriptor</h3>
<p>Use &quot;-FD&quot; to read the password from a file descriptor inherited by nbdkit (fd=99 in this example):</p>

<pre> nbdkit myplugin password=-99
</pre>
<p>&quot;password=-FD&quot; cannot be used with stdin, stdout or stderr (ie. &quot;password=-0&quot;, &quot;password=-1&quot; or &quot;password=-2&quot;). The reason is that after reading the password the file descriptor is closed, which causes bad stuff to happen.</p> <h3>Read password interactively</h3>
<p>To read a password interactively:</p>

<pre> nbdkit myplugin password=-
</pre>
<p>In nbdkit ≤ 1.46, &quot;password=-&quot; read the password from stdin and did not work with the nbdkit <i>-s</i> option.</p>
<p>In nbdkit ≥ 1.48:</p>
<ul> <li>Except on Windows, &quot;password=-&quot; opens <i>/dev/tty</i>. This works with the <i>-s</i> option or if stdin is redirected.</li> <li>On Windows, &quot;password=-&quot; still reads from the standard input handle and so behaves the same as in earlier versions, including being incompatible with the <i>-s</i> option.</li>
</ul> <h2>RETURN VALUE</h2>
<p>The function returns 0 on success.</p>
<p>If there is an error it calls <b>nbdkit_error</b>(3) and returns -1.</p> <h2>LANGUAGE BINDINGS</h2>
<p>In <b>nbdkit-ocaml-plugin</b>(3):</p>

<pre> NBDKit.read_password : string -&gt; string
</pre>
<p>In <b><a href="/docs/linux/man/3-nbdkit-python-plugin/">nbdkit-python-plugin</a></b>(3):</p>

<pre> import nbdkit
 password = nbdkit.read_password(value)
</pre> <h2>HISTORY</h2>
<p>&quot;nbdkit_read_password&quot; was added in nbdkit 1.12.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit_stdio_safe</b>(3), <b>nbdkit-plugin</b>(3), <b>nbdkit-filter</b>(3), <b><a href="/docs/linux/man/1-nbdkit-luks-filter/">nbdkit-luks-filter</a></b>(1), <b><a href="/docs/linux/man/3-readpassphrase/">readpassphrase</a></b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
