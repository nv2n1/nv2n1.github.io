---
title: "nbdkit-protect-filter(1)"
name: "nbdkit-protect-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-protect-filter/"
description: "nbdkit-protect-filter – write-protect parts of a plugin"
---

<p>nbdkit-protect-filter – write-protect parts of a plugin</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=protect plugin protect=START-END [protect=...]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-protect-filter&quot; is a filter for <b>nbdkit</b>(1) that lets you write-protect parts of the underlying plugin. This prevents clients from modifying ranges of the plugin, while still allowing the NBD connection to be writable in general.</p>
<p>One use for this is to prevent clients from adding a phony header to the data to make it look like a non-raw disk format (like adding a qcow2 header), since that can be used in some exploits.</p>
<p>To make the whole plugin readonly, use the nbdkit <i>-r</i> option on the command line, or <b>nbdkit-readonly-filter</b>(1). To give selective access to the server, use <b>nbdkit-ip-filter</b>(1). To serve only a subset of the plugin use <b>nbdkit-offset-filter</b>(1) or <b>nbdkit-partition-filter</b>(1).</p> <h2>EXAMPLES</h2> <h3>Protect the boot sector</h3>
<p>Protect the first part of the boot sector from writes, but allow the MBR partition table to be updated:</p>

<pre> nbdkit --filter=protect file disk.img protect=0-0x1bd
</pre> <h3>Protect everything except a single partition</h3>
<p>Allow clients to write to a single partition on the disk, but prevent modifications to the partition table, boot sector, other partitions, or any other metadata outside the partition:</p>

<pre> $ fdisk -l disk.img
 Device    Boot  Start       End  Sectors Size Id Type
 disk.img1 *      2048  12580863 12578816   6G 83 Linux
 $ start=$((2048*512))
 $ end=$((12580863*512+511))
 $ nbdkit --filter=protect file disk.img protect=~$start-$end
</pre>
<p>Notes:</p>
<ul> <li>Data in other partitions and parts of the disk is still readable.</li> <li>The '~' character complements the range protected. You might need to escape it from the shell using quotes or backslash.</li> <li>This is different from <b>nbdkit-partition-filter</b>(1) — that filter exposes the partition as a whole device.</li>
</ul> <h2>PARAMETERS</h2>
<dl> 
<dt><b>protect=</b>START<b>-</b>END</dt> 
<dd>Protect the bytes starting at offset &quot;START&quot; through to offset &quot;END&quot; (inclusive). Reads are permitted. Writes to the protected range are only permitted if they do not change the content. If an attempt is made to change the content, then the error &quot;NBD_EPERM&quot; (Operation not permitted) is returned to the client. <p>&quot;START&quot; and &quot;END&quot; can be expressed in decimal, octal (&quot;0NN&quot;) or hexadecimal (&quot;0xNN&quot;). If omitted then they default to the start and end of the underlying plugin respectively.</p> <p>This parameter can be given multiple times to protect several ranges.</p> </dd> 
<dt><b>protect=~</b>START<b>-</b>END</dt> 
<dd>This protects the complement of the range &quot;START&quot; to &quot;END&quot;.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-protect-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-protect-filter&quot; first appeared in nbdkit 1.30.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-ip-filter</b>(1), <b>nbdkit-map-filter</b>(1), <b>nbdkit-offset-filter</b>(1), <b>nbdkit-partition-filter</b>(1), <b>nbdkit-readonly-filter</b>(1), <b>nbdkit-filter</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
