---
title: "nbdkit-scan-filter(1)"
name: "nbdkit-scan-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-scan-filter/"
description: "nbdkit-scan-filter – scan disk prefetching data ahead of sequential reads"
---

<p>nbdkit-scan-filter – scan disk prefetching data ahead of sequential reads</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=scan PLUGIN [scan-ahead=false] [scan-clock=false]
                             [scan-forever=true] [scan-size=]NN
 nbdkit --filter=scan --filter=cache PLUGIN
 nbdkit --filter=scan --filter=cow PLUGIN cow-on-cache=true</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-scan-filter&quot; is a filter that scans the disk prefetching data. It is sometimes useful if you expect that the client will read the disk sequentially.</p>
<p>The basic operation of the filter is that when a client connects, the filter will start issuing &quot;.cache&quot; (prefetch) requests to the plugin across the whole disk. Plugins which support this command will prefetch the data, making subsequent reads faster. For plugins which do not support this command, you can inject <b>nbdkit-cache-filter</b>(1) below (after) this filter, giving approximately the same effect. <b>nbdkit-cow-filter</b>(1) can be used instead of nbdkit-cache-filter, if you add the &quot;cow-on-cache=true&quot; option.</p>
<p>Various parameters can be used to tune scanning, although the defaults should be suitable in most cases.</p>
<p>A similar filter is <b>nbdkit-readahead-filter</b>(1).</p> <h3>Limitations</h3>
<p>In a number of significant cases this filter will do nothing. The filter will print a warning message if this happens.</p>
<dl> 
<dt>Thread model must be parallel¹</dt> 
<dd>Use &quot;nbdkit PLUGIN --dump-plugin&quot; to find the thread model of the underlying plugin. If it does not support the &quot;parallel&quot; thread model, this filter cannot perform prefetches in parallel with the read requests.</dd> 
<dt>Only scans while clients are connected¹</dt> 
<dd>The current filter only scans while there is at least one client connected.</dd> 
<dt>Only scans the default export¹</dt> 
<dd>The current filter only scans the default export and ignores all clients connecting to the non-default export name. <p>¹ We may be able to lift these restrictions in future.</p> </dd> 
<dt>Underlying filters or plugin must support &quot;.cache&quot; (prefetch)</dt> 
<dd>Very many plugins do not have the concept of prefetching and/or do not implement the &quot;.cache&quot; callback, and so there is no way for this filter to issue prefetches. <p>You can usually get around this by adding <i>--filter=cache</i> after this filter as explained above.</p> </dd> 
<dt>Prefetching the whole disk may load it all into cache</dt> 
<dd>In particular if you use this filter together with <b>nbdkit-cache-filter</b>(1) or <b>nbdkit-cow-filter</b>(1), they will cache the whole content of the plugin into a temporary file. This may be many gigabytes of data, consuming all space in <i>/var/tmp</i>. Of course this is the whole point of using this filter, but you should be aware of it. <p>If using the cache filter, the total size of the cache can be limited (see &quot;CACHE MAXIMUM SIZE&quot; in <b>nbdkit-cache-filter</b>(1)).</p> </dd>
</dl> <h2>PARAMETERS</h2>
<dl> 
<dt><b>scan-ahead=false</b></dt> 
<dd>By default the filter tries to stay ahead of incoming read requests. That is to say, it starts prefetching at the beginning of the disk and continues incrementally, but if the client issues a read beyond the current prefetch point then the filter skips forward and begins prefetching after the read. <p>However if you set this parameter to false, then this behaviour is disabled. The filter simply prefetches sequentially regardless of client requests.</p> </dd> 
<dt><b>scan-clock=false</b></dt> 
<dd>By default, if all clients disconnect and then another client connects, prefetching resumes at the same place in the disk. (Like stopping and starting a clock.) <p>If you set this parameter to false, then the filter starts prefetching from the beginning of the disk again.</p> </dd> 
<dt><b>scan-forever=true</b></dt> 
<dd>By default the filter scans over the disk once and then stops. <p>If you set this parameter to true, then after the disk has been prefetched completely, the filter goes back to the beginning and starts over, repeating this for as long as nbdkit is running and there are clients connected.</p> </dd> 
<dt><b>scan-size=</b>NN</dt> 
<dd>This parameter controls the prefetch block size. The default is &quot;2M&quot;. This must be a power of 2 and most plugins will have their own limits on the amount of data they can prefetch in a single request.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-scan-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-scan-filter&quot; first appeared in nbdkit 1.32.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-cache-filter</b>(1), <b>nbdkit-cow-filter</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-readahead-filter</b>(1), <b>nbdkit-retry-filter</b>(1), <b>nbdkit-torrent-plugin</b>(1), <b>nbdkit-vddk-plugin</b>(1), <b>nbdkit-filter</b>(3), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
