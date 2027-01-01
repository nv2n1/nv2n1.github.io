---
title: "nbdkit-cache-filter(1)"
name: "nbdkit-cache-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-cache-filter/"
description: "nbdkit-cache-filter – nbdkit caching filter"
---

<p>nbdkit-cache-filter – nbdkit caching filter</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=cache plugin [plugin-args...]
                              [cache=writeback|writethrough|unsafe]
                              [cache-min-block-size=SIZE]
                              [cache-max-size=SIZE]
                              [cache-high-threshold=N]
                              [cache-low-threshold=N]
                              [cache-on-read=true|false|/PATH]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-cache-filter&quot; is a filter that adds caching on top of a plugin.</p>
<p>This is useful if a plugin is slow or expensive to use, because nbdkit will try to minimize requests to the plugin by caching previous requests. You should use &quot;cache-on-read=true&quot; (not the default) to cache reads from slow plugins.</p>
<p>Note that many NBD <i>clients</i> are able to do caching, and because the caching happens on the client side it will usually be more effective than caching inside the server. This filter can be used if the client does not have effective caching, or (with &quot;cache=unsafe&quot;) to defeat flush requests from the client (which is unsafe and can cause data loss, as the name suggests).</p>
<p>This filter only caches image contents. To accelerate sequential reads, use <b>nbdkit-readahead-filter</b>(1) or <b>nbdkit-scan-filter</b>(1) on top of this filter.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>cache=writeback</b></dt> 
<dd>Store writes in the cache. They are not written to the plugin unless an explicit flush is done by the client. <p>This is the default caching mode, and is safe if your client issues flush requests correctly (which is true for modern Linux and other well-written NBD clients).</p> </dd> 
<dt><b>cache=writethrough</b></dt> 
<dd>Always force writes through to the plugin. <p>This makes the cache less effective, but is necessary if your client does not issue correct flush requests.</p> </dd> 
<dt><b>cache=unsafe</b></dt> 
<dd>Ignore flush requests. Never write to the plugin unless the cache grows too large. <p>This is dangerous and can cause data loss, but this may be acceptable if you only use it for testing or with data that you don't care about or can cheaply reconstruct.</p> </dd> 
<dt><b>cache-min-block-size=</b>SIZE</dt> 
<dd>Set the minimum block size used by the cache. This must be a power of 2 and ≥ 4096. <p>The default is 64K, or the block size of the filesystem which contains the temporary file storing the cache (whichever is larger).</p> </dd> 
<dt><b>cache-max-size=</b>SIZE</dt> 
 
<dt><b>cache-high-threshold=</b>N</dt> 
 
<dt><b>cache-low-threshold=</b>N</dt> 
<dd>(nbdkit ≥ 1.10) <p>Limit the size of the cache to &quot;SIZE&quot;. See &quot;CACHE MAXIMUM SIZE&quot; below.</p> </dd> 
<dt><b>cache-on-read=true</b></dt> 
<dd>(nbdkit ≥ 1.10) <p>Cache read requests as well as write and cache requests. Any time a block is read from the plugin, it is saved in the cache (if there is sufficient space) so the same data can be served more quickly later.</p> <p>Note that if the underlying data served by the plugin can be modified by some other means (eg. something else can write to a file which is being served by <b>nbdkit-file-plugin</b>(1)), this option will cause nbdkit to serve stale data because reads won't always go through to the plugin.</p> </dd> 
<dt><b>cache-on-read=false</b></dt> 
<dd>Do not cache read requests (this is the default).</dd> 
<dt><b>cache-on-read=/PATH</b></dt> 
<dd>(nbdkit ≥ 1.28) <p>When <i>/PATH</i> (which must be an absolute path) exists, this behaves like &quot;cache-on-read=true&quot;, and when it does not exist like &quot;cache-on-read=false&quot;. This allows you to control the cache-on-read behaviour while nbdkit is running.</p> </dd>
</dl> <h2>CACHE MAXIMUM SIZE</h2>
<p>By default the cache can grow to any size (although not larger than the virtual size of the underlying plugin) and you have to ensure there is sufficient space in $TMPDIR for it.</p>
<p>Using the parameters &quot;cache-max-size&quot;, &quot;cache-high-threshold&quot; and &quot;cache-low-threshold&quot; you can limit the maximum size of the cache.</p>
<p>This requires kernel and filesystem support (for <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2) &quot;FALLOC_FL_PUNCH_HOLE&quot;), so it may not work on all platforms.</p>
<p>Some examples:</p>
<dl> 
<dt>&quot;cache-max-size=1G&quot;</dt> 
<dd>The cache is limited to around 1 gigabyte.</dd> 
<dt>&quot;cache-max-size=1G cache-high-threshold=95 cache-low-threshold=80&quot;</dt> 
<dd>Once the cache size reaches 972M (95% of 1G), blocks are reclaimed from the cache until the size is reduced to 819M (80% of 1G).</dd>
</dl>
<p>The way this works is once the size of the cache exceeds &quot;SIZE&quot; ✕ the high threshold, the filter works to reduce the size of the cache until it is less than &quot;SIZE&quot; ✕ the low threshold. Once the size is below the low threshold, no more reclaim work is done until the size exceeds the high threshold again.</p>
<p>The default thresholds are high 95% and low 80%. You must set 0 &lt; low &lt; high. The thresholds are expressed as integer percentages of &quot;cache-max-size&quot;.</p>
<p>Least recently used blocks are discarded first.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;TMPDIR&quot;</dt> 
<dd>The cache is stored in a temporary file located in <i>/var/tmp</i> by default. You can override this location by setting the &quot;TMPDIR&quot; environment variable before starting nbdkit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-cache-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-cache-filter&quot; first appeared in nbdkit 1.2.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-cow-filter</b>(1), <b>nbdkit-readahead-filter</b>(1), <b>nbdkit-filter</b>(3), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
