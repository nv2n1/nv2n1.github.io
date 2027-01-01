---
title: "nbdkit-truncate-filter(1)"
name: "nbdkit-truncate-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-truncate-filter/"
description: "nbdkit-truncate-filter – change the size of plugins"
---

<p>nbdkit-truncate-filter – change the size of plugins</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=truncate plugin [truncate=SIZE]
                                 [round-up=N] [round-down=N]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-truncate-filter&quot; is a filter that changes the size of the underlying plugin. It can:</p>
<ul> <li>Make the plugin smaller (truncate it). Use the &quot;truncate=SIZE&quot; parameter to set the smaller size.</li> <li>Make the plugin larger (the additional bytes read back as zeroes). Use &quot;truncate=SIZE&quot; to set the larger size.</li> <li>Round the size of the plugin up or down to the next multiple of &quot;N&quot;. Use either &quot;round-up=N&quot; or &quot;round-down=N&quot;.</li>
</ul>
<p>A common use for this filter is to handle NBD clients which have a problem dealing with device sizes which are not a multiple of 512 bytes. Use &quot;round-up=512&quot; to round the size up to the next multiple of 512 bytes. If the size is already a multiple of 512 bytes then this has no effect.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>truncate=</b>SIZE</dt> 
<dd>Set the absolute size in bytes of the apparent device. This may be smaller or larger or the same as the underlying plugin. <p>If the size is larger than the underlying plugin, reading the extra space returns zeroes. Writes are also permitted to the extra space, but you must only write zeroes (any attempts to write non-zero bytes will return an error back to the client).</p> <p>This parameter is optional.</p> </dd> 
<dt><b>round-up=</b>N</dt> 
<dd>Round the size up to the next multiple of &quot;N&quot; bytes. If the size of the underlying plugin is already a multiple of &quot;N&quot; bytes, this has no effect. <p>This option is useful when combined with other filters (such as <b>nbdkit-blocksize-filter</b>(1)) that normally round down due to a larger granularity, in order to access the last few bytes of a file that would otherwise be rendered inaccessible.</p> <p>This parameter is optional.</p> </dd> 
<dt><b>round-down=</b>N</dt> 
<dd>Round the size down to a multiple of &quot;N&quot; bytes. If the size of the underlying plugin is already a multiple of &quot;N&quot; bytes, this has no effect. <p>This parameter is optional.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Serve a file as if it were a block device that insists on 4k alignment, while still allowing access to any unaligned bytes at the end of the file:</p>

<pre> nbdkit --filter=blocksize --filter=truncate file /path/to/file \
 minblock=4k round-up=4k
</pre> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-truncate-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-truncate-filter&quot; first appeared in nbdkit 1.6.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-blocksize-filter</b>(1), <b>nbdkit-blocksize-policy-filter</b>(1), <b>nbdkit-cache-filter</b>(1), <b>nbdkit-cow-filter</b>(1), <b>nbdkit-map-filter</b>(1), <b>nbdkit-offset-filter</b>(1), <b>nbdkit-partition-filter</b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
