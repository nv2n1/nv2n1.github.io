---
title: "nbdkit-offset-filter(1)"
name: "nbdkit-offset-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-offset-filter/"
description: "nbdkit-offset-filter – nbdkit offset filter"
---

<p>nbdkit-offset-filter – nbdkit offset filter</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=offset plugin offset=OFFSET range=LENGTH [plugin-args...]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-offset-filter&quot; is a filter that limits requests to the byte range &quot;[offset .. offset+range-1]&quot; within another plugin.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>offset=</b>OFFSET</dt> 
<dd>The start offset. The offset must be ≥ 0. <p>This parameter is optional. If not given then &quot;offset=0&quot; is assumed.</p> </dd> 
<dt><b>range=</b>LENGTH</dt> 
<dd>The length of data to serve. <p>This parameter is optional. If not given then the range is served starting from the offset through to the end of the underlying file/device.</p> </dd>
</dl>
<p>Note it is an error if the offset and/or range specify data which lies beyond the end of the underlying device. Use <b>nbdkit-truncate-filter</b>(1) to truncate or extend the size of plugins.</p> <h2>EXAMPLES</h2> <h3>Serve part of a file</h3>
<p>Using <b>nbdkit-file-plugin</b>(1), serve the file &quot;disk.img&quot; starting at offset &quot;1M&quot;. The total length served is &quot;100M&quot; (the underlying file must therefore be at least &quot;101M&quot; in length):</p>

<pre> nbdkit --filter=offset file disk.img offset=1M range=100M
</pre> <h3>Serve a single partition</h3>
<p><i>An easier way to do this is with </i><b><i>nbdkit-partition-filter</i></b><i>(1).</i></p>
<p>One way to serve a single partition from a disk is to find the start and length of the partition, eg using:</p>

<pre> $ parted disk.img -- unit b print
 ...
 Number  Start   End         Size        Type     File system  Flags
  1      65536B  104792575B  104727040B  primary  ext2
</pre>
<p>You can then serve the partition only using:</p>

<pre> nbdkit --filter=offset file disk.img offset=65536 range=104727040
</pre> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-offset-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-offset-filter&quot; first appeared in nbdkit 1.2.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-map-filter</b>(1), <b>nbdkit-partition-filter</b>(1), <b>nbdkit-protect-filter</b>(1), <b>nbdkit-tar-filter</b>(1), <b>nbdkit-truncate-filter</b>(1).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
