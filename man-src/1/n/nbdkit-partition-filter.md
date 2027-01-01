---
title: "nbdkit-partition-filter(1)"
name: "nbdkit-partition-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-partition-filter/"
description: "nbdkit-partition-filter – nbdkit partition filter"
---

<p>nbdkit-partition-filter – nbdkit partition filter</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=partition plugin partition=PART [plugin-args...]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-partition-filter&quot; is a filter that limits requests to a single partition within a disk image that is served by another plugin.</p>
<p>Partition numbers are specified by the required &quot;partition&quot; parameter, and count from 1.</p>
<p>This works like the &quot;qemu-nbd -P&quot; option.</p>
<p>The opposite of this filter is <b>nbdkit-partitioning-plugin</b>(1) which adds a virtual partition table to a file or files.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>partition=</b>PART</dt> 
<dd>The partition number to serve, counting from 1. <p>This parameter is required.</p> </dd> 
<dt><b>partition-sectorsize=</b>SECTOR_SIZE</dt> 
<dd>The default for this parameter is chosen according to the minimum block size advertised by the underlying device. If it is 512 or 4K, then the sector size is set to that. If the underlying device does not advertise a minimum block size, or it is something other than 512 or 4K, the default is 512 bytes. <p>The user may specify 512 or 4096 as the sector size manually via config.</p> <p>However set, this parameter instructs the partition table logic to treat the underlying storage as having the indicated sector size. This is important for MBR and GPT logic using LBA (logical block addressing).</p> </dd>
</dl> <h2>EXAMPLE</h2>
<p><i>disk.img</i> is a partitioned disk image (eg. a virtual machine disk image). To serve the first partition only use:</p>

<pre> nbdkit --filter=partition file disk.img partition=1
</pre> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-partition-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-partition-filter&quot; first appeared in nbdkit 1.2.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-map-filter</b>(1), <b>nbdkit-offset-filter</b>(1), <b>nbdkit-partitioning-plugin</b>(1), <b>nbdkit-protect-filter</b>(1), <b>nbdkit-truncate-filter</b>(1), <b><a href="/docs/linux/man/8-parted/">parted</a></b>(8).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
