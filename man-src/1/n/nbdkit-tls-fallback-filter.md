---
title: "nbdkit-tls-fallback-filter(1)"
name: "nbdkit-tls-fallback-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-tls-fallback-filter/"
description: "nbdkit-tls-fallback-filter – nbdkit TLS protection filter"
---

<p>nbdkit-tls-fallback-filter – nbdkit TLS protection filter</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --tls=on --filter=tls-fallback plugin [plugin-args...]
        [tlsreadme=MESSAGE]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-tls-fallback-filter&quot; is designed to be used when offering a connection that allows but does not require TLS from clients, in order to offer safe alternative content to plaintext clients, only exposing the underlying plugin to authenticated users. This may provide a nicer failure mode for plaintext clients than the harsher &quot;nbdkit --tls=require&quot;.</p>
<p>When this filter detects a plaintext connection, it ignores the client's export name, and provides a single read-only export with 512 bytes of data and content that defaults to the message &quot;This NBD server requires TLS authentication before it will serve useful data.&quot;</p>
<p>When using this filter, it is recommended to place this filter first in the command line, to reduce the chance that any work done by &quot;.open&quot; in earlier filters can be exploited by plaintext connections as a denial of service attack to starve further authenticated connections. Note that this filter will fail to load if the plugin requests the &quot;SERIALIZE_CONNECTIONS&quot; thread model, as a plaintext client holding its connection open indefinitely would be such a starvation.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>tlsreadme=</b>MESSAGE</dt> 
<dd>This optional parameter can be used to use &quot;MESSAGE&quot; as the contents of the dummy export exposed to plaintext clients, using trailing NUL bytes to round the size up to 512 bytes.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-tls-fallback-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-tls-fallback-filter&quot; first appeared in nbdkit 1.22.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-tls</b>(1), <b>nbdkit-filter</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
