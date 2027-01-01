---
title: "nbdkit-blocksize-policy-filter(1)"
name: "nbdkit-blocksize-policy-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-blocksize-policy-filter/"
description: "nbdkit-blocksize-policy-filter – set minimum, preferred and maximum block size, and apply error policy"
---

<p>nbdkit-blocksize-policy-filter – set minimum, preferred and maximum block size, and apply error policy</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=blocksize-policy PLUGIN
        [blocksize-error-policy=allow|error|strict-error]
        [blocksize-minimum=N]
        [blocksize-preferred=N]
        [blocksize-maximum=N]
        [blocksize-write-disconnect=N]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-blocksize-policy-filter&quot; is an <b>nbdkit</b>(1) filter that can add block size constraints to plugins which don't already support them. It can also enforce an error policy for badly behaved clients which do not obey the block size constraints.</p>
<p>For more information about block size constraints, see section &quot;Block size constraints&quot; in https://github.com/NetworkBlockDevice/nbd/blob/master/doc/proto.md.</p>
<p>The simplest usage is to place this filter on top of any plugin which does not advertise block size constraints, and set the &quot;blocksize-minimum&quot;, &quot;blocksize-preferred&quot; and &quot;blocksize-maximum&quot; parameters with the desired constraints. For example:</p>

<pre> nbdkit --filter=blocksize-policy memory 1G \
        blocksize-preferred=32K
</pre>
<p>would adjust <b>nbdkit-memory-plugin</b>(1) so that clients should prefer 32K requests. You can query the NBD server advertised constraints using <b>nbdinfo</b>(1):</p>

<pre> $ nbdinfo nbd://localhost
 [...]
     block_size_minimum: 1
     block_size_preferred: 32768
     block_size_maximum: 4294967295
</pre>
<p>The second part of this filter is adjusting the error policy when badly behaved clients do not obey the minimum or maximum request size. Normally nbdkit permits these requests, leaving it up to the plugin whether it rejects the request with an error or tries to process the request (eg. trying to split an over-large request or doing a read-modify-write for an unaligned write). With this filter you can use &quot;blocksize-error-policy=error&quot; to reject these requests in the filter with an EINVAL error. The plugin will not see them.</p>
<p>Normally, nbdkit will accept write requests up to 64M in length, and reply with a gracful error message rather than a hard disconnect for a buffer up to twice that large. But many other servers (for example, qemu-nbd) will give a hard disconnect for a write request larger than 32M. With this filter you can use &quot;blocksize-write-disconnect=32M&quot; to emulate the behavior of other servers.</p> <h3>Combining with <b>nbdkit-truncate-filter</b>(1)</h3>
<p>This filter does not alter the underlying size of the plugin, even when that size is not a multiple of the minimum block size. When the plugin size is unaligned, &quot;blocksize-error-policy=error&quot; will permit unaligned lengths for requests that extend through the end of the plugin size, so that the client may attempt to access those last few bytes of the image; &quot;blocksize-error-policy=strict-error&quot; prevents any access to the unaligned tail. However, it may be more convenient to ensure that the client sees an image size that is a multiple of the minimum block size, at which point there is no difference between the &quot;error&quot; and &quot;strict-error&quot; policies.</p>
<p>It is possible to combine this filter with the truncate filter to ensure that the client need only worry about aligned requests (note that the order of the filters is important). It is possible to either ignore the unaligned tail:</p>

<pre>  nbdkit --filter=blocksize-policy \
         --filter=truncate \
         PLUGIN ... \
         blocksize-error-policy=error \
         blocksize-minimum=512 round-down=512
</pre>
<p>or to expose a larger image, where the extra bytes are forced to zero:</p>

<pre>  nbdkit --filter=blocksize-policy \
         --filter=truncate \
         PLUGIN ... \
         blocksize-error-policy=error \
         blocksize-minimum=512 round-up=512
</pre> <h3>Combining with <b>nbdkit-blocksize-filter</b>(1)</h3>
<p>A related filter is <b>nbdkit-blocksize-filter</b>(1). That filter can split and combine requests for plugins that cannot handle requests under or over a particular size.</p>
<p>Both filters may be used together like this (note that the order of the filters is important):</p>

<pre>  nbdkit --filter=blocksize-policy \
         --filter=blocksize \
         PLUGIN ... \
         blocksize-error-policy=allow \
         blocksize-minimum=64K minblock=64K
</pre>
<p>This says to advertise a minimum block size of 64K. Well-behaved clients will obey this. Badly behaved clients will send requests &lt; 64K which will be converted to slow 64K read-modify-write cycles to the underlying plugin. In either case the plugin will only see requests on 64K (or multiples of 64K) boundaries.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>blocksize-error-policy=allow</b></dt> 
 
<dt><b>blocksize-error-policy=error</b></dt> 
<dd>If a client sends a request which is smaller than the permitted minimum size or larger than the permitted maximum size, or not aligned to the minimum size, &quot;blocksize-error-policy&quot; chooses what the filter will do. The default (and also nbdkit's default) is &quot;allow&quot; which means pass the request through to the plugin. <p>Use &quot;error&quot; to return an EINVAL error back to the client. The plugin will not see the badly formed request in this case.</p> </dd> 
<dt><b>blocksize-error-policy=strict-error</b></dt> 
<dd>(nbdkit ≥ 1.44) <p>The &quot;strict-error&quot; policy is like the &quot;error&quot; policy except when the image size advertised to the plugin is not a multiple of the minimum block size. In that case, the normal &quot;error&quot; policy permits unaligned lengths that coincide with the end of the image (offsets must still be aligned, and any unaligned length that does not reach to the end of the image is still rejected), while &quot;strict-error&quot; also prevents any attempt to access the unaligned tail of the image.</p> </dd> 
<dt><b>blocksize-write-disconnect=</b>N</dt> 
<dd>(nbdkit ≥ 1.34) <p>If a client sends a write request which is larger than the specified <i>size</i> (using the usual size modifiers like &quot;32M&quot;), abruptly close the connection. This can be used to emulate qemu's behavior of disconnecting for write requests larger than 32M, rather than nbdkit's default of keeping the connection alive for write requests up to 128M (although nbdkit does not let the plugin see requests larger than 64M). The write disconnect size is independent of any advertised maximum block size or its accompanying error policy.</p> </dd> 
<dt><b>blocksize-minimum=</b>N</dt> 
 
<dt><b>blocksize-preferred=</b>N</dt> 
 
<dt><b>blocksize-maximum=</b>N</dt> 
<dd>Advertise minimum, preferred and/or maximum block size to the client. Well-behaved clients should obey these constraints. <p>For each parameter, you can specify it as a size (using the usual modifiers like &quot;4K&quot;).</p> <p>If the parameter is omitted then either the constraint advertised by the plugin itself is used, or a sensible default for plugins which do not advertise block size constraints.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-blocksize-policy-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-limit-filter&quot; first appeared in nbdkit 1.30.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-blocksize-filter</b>(1), <b>nbdkit-truncate-filter</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-plugin</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
