---
title: "nbdkit-nocache-filter(1)"
name: "nbdkit-nocache-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-nocache-filter/"
description: "nbdkit-nocache-filter – nbdkit nocache filter"
---

<p>nbdkit-nocache-filter – nbdkit nocache filter</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=nocache plugin [cache-mode=MODE] [plugin-args...]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-nocache-filter&quot; is a filter that intentionally disables efficient handling of advisory client cache requests across the NBD protocol. It is mainly useful for evaluating timing differences to determine the impact of caching requests.</p>
<p>Note that the effects of this filter (in crippling handling of client cache requests) is somewhat orthogonal from that of the <b>nbdkit-cache-filter</b>(1) (adding local caching of client read/write requests); the two filters can be run together to experiment with timings.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>cache-mode=none</b></dt> 
 
<dt><b>cache-mode=emulate</b></dt> 
 
<dt><b>cache-mode=nop</b></dt> 
 
<dt><b>cachemode=none</b></dt> 
 
<dt><b>cachemode=emulate</b></dt> 
 
<dt><b>cachemode=nop</b></dt> 
<dd>Optional, controls which mode the filter will use. Mode <b>none</b> (default) means that cache support is not advertised to the client. Mode <b>emulate</b> means that cache support is emulated by the filter using the plugin's &quot;pread&quot; callback, regardless of whether the plugin itself implemented the &quot;cache&quot; callback. Mode <b>nop</b> means that cache requests are always accepted and immediately ignored, rather than having any actual impact.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Serve the file <i>disk.img</i>, but prevent &quot;NBD_CMD_CACHE&quot; requests altogether, to get a baseline timing of behavior when the client is unable to make cache requests:</p>

<pre> nbdkit --filter=nocache file disk.img
</pre>
<p>Serve the file <i>disk.img</i>, but with cache requests silently ignored, rather than being forwarded on to the file plugin (which attempts to use <b><a href="/docs/linux/man/3-posix_fadvise/">posix_fadvise</a></b>(3)), to compare against the timings without the filter and determine whether the file plugin caching was worthwhile:</p>

<pre> nbdkit --filter=nocache file disk.img cache-mode=nop
</pre> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-nocache-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-nocache-filter&quot; first appeared in nbdkit 1.14.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-cache-filter</b>(1), <b>nbdkit-fua-filter</b>(1), <b>nbdkit-multi-conn-filter</b>(1), <b>nbdkit-noextents-filter</b>(1), <b>nbdkit-noparallel-filter</b>(1), <b>nbdkit-nozero-filter</b>(1).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
