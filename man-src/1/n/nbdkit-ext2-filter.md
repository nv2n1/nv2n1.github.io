---
title: "nbdkit-ext2-filter(1)"
name: "nbdkit-ext2-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-ext2-filter/"
description: "nbdkit-ext2-filter – read and write files inside ext2, ext3 or ext4 filesystems"
---

<p>nbdkit-ext2-filter – read and write files inside ext2, ext3 or ext4 filesystems</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=ext2 file fs.img ext2file=/disks/disk.raw
 nbdkit --filter=ext2 --filter=partition file fs.img \
    partition=1 ext2file=exportname</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-ext2-filter&quot; is an nbdkit filter which can read and write files inside ext2, ext3 or ext4 filesystem images.</p>
<p>Suppose you have an ext2/3/4 filesystem image called <i>fs.img</i> which contains inside itself a file called <i>disk.raw</i> inside a directory on the filesystem called <i>/disks</i>, then you could serve that file over NBD using:</p>

<pre> nbdkit --filter=ext2 file fs.img ext2file=/disks/disk.raw
</pre>
<p>Commonly disk images are partitioned. In that case, you must select just the partition of a disk image that contains an ext2 filesystem, by using <b>nbdkit-partition-filter</b>(1):</p>

<pre> nbdkit --filter=ext2 --filter=partition file fs.img \
    partition=1 ext2file=/disks/disk.raw
</pre>
<p>This filter can both read and write to the file inside the filesystem. Use the <i>-r</i> flag to force a readonly connection, but note this does <i>not</i> guarantee that no writes are made to the filesystem. In particular we may have to replay the ext3 journal in order to open a filesystem even read-only.</p>
<p>The filter is implemented using the ext2fs library which is provided in most Linux distros, and also available as part of the e2fsprogs project.</p>
<p><b>nbdkit-guestfs-plugin</b>(1) is a more generic plugin which can read files from all kinds of different filesystem types, even if they are partitioned or use logical volumes. It uses libguestfs instead of e2fsprogs.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>ext2file=</b>PATH</dt> 
<dd>The full path of the file within the filesystem that will be exposed over NBD. The path must be absolute (starts with &quot;/&quot;).</dd> 
<dt><b>ext2file=exportname</b></dt> 
<dd>The plugin will expose the path within the filesystem chosen by the exportname passed by the client. Note that this mode allows the client to deduce which files exist within the disk image, which may be a security risk in some situations. <p>At present, when using this mode, the server does not advertise any particular exports; however, you may use <b>nbdkit-exportname-filter</b>(1) to perform that task. Similarly, the underlying plugin must support the default export name, &quot;&quot;.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-ext2-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-ext2-filter&quot; first appeared in nbdkit 1.18, replacing &quot;nbdkit-ext2-plugin&quot; which was added in nbdkit 1.4 and removed in nbdkit 1.22.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-exportname-filter</b>(1), <b>nbdkit-partition-filter</b>(1), <b>nbdkit-guestfs-plugin</b>(1), http://e2fsprogs.sourceforge.net/, <b>fuse2fs</b>(1).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
