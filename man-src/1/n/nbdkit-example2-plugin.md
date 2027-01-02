---
title: "nbdkit-example2-plugin(1)"
name: "nbdkit-example2-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-example2-plugin/"
description: "nbdkit-example2-plugin – example nbdkit plugin"
---

<p>nbdkit-example2-plugin – example nbdkit plugin</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit example2 file=FILENAME</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-example2-plugin&quot; is an example <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1) plugin.</p>
<p>It serves the named &quot;FILENAME&quot; over NBD, readonly.</p>
<p>Mainly this is useful for testing nbdkit and as an example for writing nbdkit plugins (<b>nbdkit-plugin</b>(3)).</p>
<p>There are two variations of this plugin which can be found in the source directory. <i>example2.c</i> is the regular plugin for Linux and other Unix-like systems. <i>winexample2.c</i> is the same plugin written for Windows using Win32 APIs to access the file.</p> <h2>DEBUG FLAGS</h2>
<p>For extra debugging (only useful for developers) use <i>-D example2.extra=1</i></p> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-example2-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-example2-plugin&quot; first appeared in nbdkit 1.0.</p> <h2>SEE ALSO</h2>
<p>https://gitlab.com/nbdkit/nbdkit/blob/master/plugins/example2/example2.c, https://gitlab.com/nbdkit/nbdkit/blob/master/plugins/example2/winexample2.c, <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit-plugin</b>(3)</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
