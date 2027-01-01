---
title: "nbdkit-full-plugin(1)"
name: "nbdkit-full-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-full-plugin/"
description: "nbdkit-full-plugin – nbdkit plugin which is always full"
---

<p>nbdkit-full-plugin – nbdkit plugin which is always full</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit full [size=]SIZE</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-full-plugin&quot; is a plugin for <b>nbdkit</b>(1). Reads from this virtual disk return zeroes. All writes and similar operations like zero and trim fail with &quot;ENOSPC&quot; (No space left on device) error.</p>
<p>In other words this behaves like a sparse (thin-provisioned) virtual disk which has run out of space on the host.</p> <h3>Equivalent nbdkit-error-filter command</h3>
<p>Although this is a standalone plugin, it is equivalent to using <b>nbdkit-error-filter</b>(1):</p>

<pre> nbdkit --filter=error null SIZE \
                       error-pwrite=ENOSPC error-pwrite-rate=100% \
                       error-trim=ENOSPC error-trim-rate=100% \
                       error-zero=ENOSPC error-zero-rate=100%
</pre>
<p>nbdkit-error-filter can be more flexible because you can place it on top of other plugins and you can control when to inject errors.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>[<b>size=</b>]SIZE</dt> 
<dd>Specify the virtual size of the disk image. <p>This parameter is required.</p> <p>&quot;size=&quot; prefix may be omitted in most cases. See &quot;Magic parameters&quot; in <b>nbdkit</b>(1).</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-full-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-full-plugin&quot; first appeared in nbdkit 1.10.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-error-filter</b>(1), <b>nbdkit-null-plugin</b>(1), <b>nbdkit-ones-plugin</b>(1), <b>nbdkit-pattern-plugin</b>(1), <b>nbdkit-random-plugin</b>(1). <b>nbdkit-readonly-filter</b>(1), <b>nbdkit-sparse-random-plugin</b>(1), <b>nbdkit-zero-plugin</b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
