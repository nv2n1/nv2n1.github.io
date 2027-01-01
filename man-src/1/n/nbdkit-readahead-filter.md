---
title: "nbdkit-readahead-filter(1)"
name: "nbdkit-readahead-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-readahead-filter/"
description: "nbdkit-readahead-filter – prefetch data ahead of sequential reads"
---

<p>nbdkit-readahead-filter – prefetch data ahead of sequential reads</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=readahead PLUGIN
 nbdkit --filter=readahead --filter=cache PLUGIN
 nbdkit --filter=readahead --filter=cow PLUGIN cow-on-cache=true</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-readahead-filter&quot; is a filter that prefetches data when the client is reading.</p>
<p>When the client issues a read, this filter issues a parallel prefetch (&quot;.cache&quot;) for subsequent data. Plugins which support this command will prefetch the data, making sequential reads faster. For plugins which do not support this command, you can inject <b>nbdkit-cache-filter</b>(1) below (after) this filter, giving approximately the same effect. <b>nbdkit-cow-filter</b>(1) can be used instead of nbdkit-cache-filter, if you add the &quot;cow-on-cache=true&quot; option.</p>
<p>The filter uses a simple adaptive algorithm which accelerates sequential reads and requires no further configuration.</p>
<p>A similar filter is <b>nbdkit-scan-filter</b>(1) which reads ahead over the whole disk, useful if you know that the client will be reading sequentially across most or all of the disk.</p> <h3>Limitations</h3>
<p>In a number of significant cases this filter will do nothing. The filter will print a warning message if this happens.</p>
<dl> 
<dt>Thread model must be parallel</dt> 
<dd>Use &quot;nbdkit PLUGIN --dump-plugin&quot; to find the thread model of the underlying plugin. If it does not support the &quot;parallel&quot; thread model, this filter cannot perform prefetches in parallel with the read requests. <p>We may be able to lift this restriction in future.</p> </dd> 
<dt>Underlying filters or plugin must support &quot;.cache&quot; (prefetch)</dt> 
<dd>Very many plugins do not have the concept of prefetching and/or do not implement the &quot;.cache&quot; callback, and so there is no way for this filter to issue prefetches. <p>You can usually get around this by adding <i>--filter=cache</i> after this filter as explained above. It may be necessary to limit the total size of the cache (see &quot;CACHE MAXIMUM SIZE&quot; in <b>nbdkit-cache-filter</b>(1)).</p> </dd> 
<dt>Clients and kernels may do readahead already</dt> 
<dd>It may be the case that NBD clients are already issuing &quot;NBD_CMD_CACHE&quot; (NBD prefetch) commands. It may also be the case that your plugin is using local file functions where the kernel is doing readahead. In such cases this filter is not necessary and may be pessimal.</dd>
</dl> <h2>PARAMETERS</h2>
<p>There are no parameters specific to nbdkit-readahead-filter. Any parameters are passed through to and processed by the underlying plugin in the normal way.</p> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-readahead-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-readahead-filter&quot; first appeared in nbdkit 1.12.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-cache-filter</b>(1), <b>nbdkit-cow-filter</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-retry-filter</b>(1), <b>nbdkit-scan-filter</b>(1), <b>nbdkit-torrent-plugin</b>(1), <b>nbdkit-vddk-plugin</b>(1), <b>nbdkit-filter</b>(3), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
