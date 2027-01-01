---
title: "nbdkit-extentlist-filter(1)"
name: "nbdkit-extentlist-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-extentlist-filter/"
description: "nbdkit-extentlist-filter – place extent list over a plugin"
---

<p>nbdkit-extentlist-filter – place extent list over a plugin</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit -r --filter=extentlist plugin extentlist=FILENAME</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-extentlist-filter&quot; is an nbdkit filter that lets you place a static list of extents on top of an existing plugin. Extents record whether or not specific parts of the disk are allocated or sparse.</p>
<p>You can use this with plugins which cannot get extent information themselves, but where you can get this information from another source. One place where it is useful is with <b>nbdkit-ssh-plugin</b>(1) because the sftp protocol does not support reading sparseness information, but you may be able to get this information directly from the source disk on the remote server using commands such as <b><a href="/docs/linux/man/8-xfs_bmap/">xfs_bmap</a></b>(8). A similar situation applies to <b>nbdkit-curl-plugin</b>(1).</p>
<p>Note that the extent list is read-only. This filter does not monitor writes and trims in order to update the extent list. What can happen is that you would write to a “hole” in the disk, but would not be able to read it back because the NBD client would still think that part of the disk is a hole. So it is generally only safe to use this filter in read-only mode (<i>-r</i> option).</p> <h2>FILE FORMAT</h2>
<p>The list of extents is specified in a text file. There is one extent specified per line. Each line, other than blank lines or comment lines beginning with &quot;#&quot;, has the format:</p>

<pre> offset length type
</pre>
<p>The &quot;offset&quot; and &quot;length&quot; fields may use any format understood by <b>nbdkit_parse_size</b>(3). The optional &quot;type&quot; field may be an integer, missing (same as 0), or a comma-separated list of the words &quot;hole&quot; and &quot;zero&quot;. (The fields correspond to the inputs of the &quot;nbdkit_add_extent&quot; function, see <b>nbdkit-plugin</b>(3)).</p>
<p>An example of a valid set of extents covering a &quot;10M&quot; disk where the first megabyte only is allocated data:</p>

<pre> 0  1M
 1M 9M  hole,zero
</pre>
<p>Or you could omit the &quot;hole,zero&quot; extent since any gaps are assumed to be holes with that type:</p>

<pre> 0  1M
</pre>
<p>The extent list need not cover the whole disk, and does not need to be in ascending order, but it must <i>not</i> contain overlapping extents.</p> <h3>Parsing qemu-img map</h3>
<p>The output of <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1) map is a list of allocated blocks like this:</p>

<pre> Offset          Length          Mapped to       File
 0               0x10000         0               disk.img
 0x100000        0x20000         0x100000        disk.img
</pre>
<p>The third and fourth columns can be ignored, and the header line removed, to produce input which can be directly imported into this filter.</p>
<p>For example, to make a disk which has the same &quot;shape&quot; (but different data) as an existing disk image:</p>

<pre> disk=disk.img
 size=$( qemu-img info $disk --output=json | jq '.[&quot;virtual-size&quot;]' )
 qemu-img map $disk |
     tr -s &quot; &quot; | cut -d &quot; &quot; -f 1-2 | tail -n +2 &gt; extents.txt
 nbdkit -r ones $size --filter=extentlist extentlist=extents.txt
</pre> <h2>PARAMETERS</h2>
<dl> 
<dt><b>extentlist=</b>FILENAME</dt> 
<dd>Specify the file containing the extent list, in the format described in &quot;FILE FORMAT&quot; above.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-extentlist-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-extentlist-filter&quot; first appeared in nbdkit 1.18.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-noextents-filter</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-plugin</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
