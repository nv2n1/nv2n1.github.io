---
title: "nbdkit-map-filter(1)"
name: "nbdkit-map-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-map-filter/"
description: "nbdkit-map-filter – remap disk blocks"
---

<p>nbdkit-map-filter – remap disk blocks</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=map PLUGIN [map=START-END:DEST [map=...]]
                            [map-size=SIZE]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-map-filter&quot; is an <b>nbdkit</b>(1) filter which can remap parts of the underlying plugin, such as moving a sector or partition.</p>
<p>To select part of a disk, use <b>nbdkit-offset-filter</b>(1) instead. To select a partition, use <b>nbdkit-partition-filter</b>(1). Although this filter can change the size of the disk, <b>nbdkit-truncate-filter</b>(1) is easier to use.</p> <h2>EXAMPLES</h2> <h3>Swap over the first two sectors in a disk</h3>
<p>Using two &quot;map&quot; parameters, this remaps the first sector (bytes &quot;0-511&quot;) on to the second sector (starting at 512), and the second sector (bytes &quot;512-1023&quot;) on to the first sector (0).</p>

<pre> nbdkit --filter=map file orig.img map=0-511:512 map=512-1023:0
</pre> <h2>PARAMETERS</h2>
<dl> 
<dt><b>map=</b>START<b>-</b>END<b>:</b>DEST</dt> 
<dd>Map bytes in the range &quot;START&quot; to &quot;END&quot; (inclusive) to &quot;DEST&quot; in the underlying plugin. The destination range ends at:  <pre> DEST_END = DEST+END-START
    </pre> <p>This means that when the byte at offset &quot;START&quot; is read or written (or any other operation such as trim), the request is redirected to the byte at offset &quot;DEST&quot; in the underlying plugin, and so on for the following bytes up to and including offset &quot;END&quot; which is mapped to &quot;DEST_END&quot;.</p> <p>&quot;DEST&quot; through to &quot;DEST_END&quot; must exist in the underlying plugin. Attempts to map requests beyond the end of the underlying plugin will return I/O errors.</p> <p>You can give this parameter multiple times. If overlapping ranges are described then the first matching range on the command line takes precedence. There is an implicit 1-1 mapping covering parts of the disk not covered by explicit &quot;map&quot; parameters.</p> <p>If you have a large number of mappings, consider using the nbdkit @PATH parameter to read them from an external file (see &quot;@PATH&quot; in <b>nbdkit</b>(1)).</p> </dd> 
<dt><b>map-size=</b>SIZE</dt> 
<dd>If this parameter is set, the size of the disk is set to &quot;SIZE&quot;. Note if &quot;SIZE&quot; is larger than the underlying plugin then you must map areas of the disk beyond the plugin up to &quot;SIZE&quot;, otherwise accesses will return I/O errors. <p>If this parameter is not set, the size of the underlying plugin is used.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-map-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-map-filter&quot; first appeared in nbdkit 1.46.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-extentlist-filter</b>(1), <b>nbdkit-offset-filter</b>(1), <b>nbdkit-partition-filter</b>(1), <b>nbdkit-protect-filter</b>(1), <b>nbdkit-truncate-filter</b>(1), <b>nbdkit-filter</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
