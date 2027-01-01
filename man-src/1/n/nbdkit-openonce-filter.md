---
title: "nbdkit-openonce-filter(1)"
name: "nbdkit-openonce-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-openonce-filter/"
description: "nbdkit-openonce-filter – open the underlying plugin once"
---

<p>nbdkit-openonce-filter – open the underlying plugin once</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=openonce PLUGIN</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-openonce-filter&quot; is a filter for <b>nbdkit</b>(1) that opens the underlying plugin once (per export). This can be used if the plugin is slow to open/connect (such as <b>nbdkit-ssh-plugin</b>(1) or <b>nbdkit-vddk-plugin</b>(1)).</p>
<p>Some disadvantages are:</p>
<ul> <li>Multiple NBD clients may be sharing one connection to the plugin which might cause performance issues.</li> <li>The plugin stays open until nbdkit shuts down.</li> <li>This defeats multi-conn. If nbdkit advertises multi-conn, NBD clients may make multiple connections but will end up connecting to the same underlying plugin instance. (See also <b>nbdkit-multi-conn-filter</b>(1)).</li>
</ul> <h2>PARAMETERS</h2>
<p>There are no parameters specific to nbdkit-openonce-filter. Any parameters are passed through to and processed by the underlying plugin in the normal way.</p> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-openonce-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-openonce-filter&quot; first appeared in nbdkit 1.44.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-cache-filter</b>(1), <b>nbdkit-multi-conn-filter</b>(1), <b>nbdkit-retry-filter</b>(1), <b>nbdkit-curl-plugin</b>(1), <b>nbdkit-ssh-plugin</b>(1), <b>nbdkit-vddk-plugin</b>(1), <b>nbdkit-filter</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
