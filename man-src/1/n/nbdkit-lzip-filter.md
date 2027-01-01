---
title: "nbdkit-lzip-filter(1)"
name: "nbdkit-lzip-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-lzip-filter/"
description: "nbdkit-lzip-filter – nbdkit lzip filter"
---

<p>nbdkit-lzip-filter – nbdkit lzip filter</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=lzip file FILENAME.lz
 nbdkit --filter=lzip curl https://example.com/FILENAME.lz</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-lzip-filter&quot; is a filter for <b>nbdkit</b>(1) which transparently decompresses an <b><a href="/docs/linux/man/1-lzip/">lzip</a></b>(1)-compressed file. You can place this filter on top of <b>nbdkit-file-plugin</b>(1) to decompress a local <i>.lz</i> file, or on top of other plugins such as <b>nbdkit-curl-plugin</b>(1):</p>

<pre> nbdkit curl --filter=lzip https://example.com/disk.lz
</pre>
<p>With <b>nbdkit-partition-filter</b>(1) it can be used to mount a specific partition of a compressed disk image:</p>

<pre> nbdkit curl --filter=partition --filter=lzip \
        https://example.com/disk.img.lz partition=2
</pre>
<p>The filter only supports read-only connections.</p>
<p><b>Note</b> that this filter was made primarily for multi-member files. Single-member files are currently only supported up to a size of &quot;lzip-max-block&quot; and their contents are kept in memory.</p> <h3>Single-member files and multi-member files</h3>
<p>An lzip-compressed file consists of one or more members, with each member containing an LZMA stream and some metadata. Most lzip files consist of only a single member holding all of the compressed data. You can find out the number of members in an lzip file by doing:</p>

<pre> $ lzip --list --verbose lfs.img.lz
   dict   memb  trail   uncompressed   compressed   saved  name
   8 MiB     1      0    10737418240   1808781538  83.15%  lfs.img.lz
           ↑↑↑
          members
</pre>
<p>Seeking an lzip file is done by seeking directly to the lower member boundary, then decompressing data until the precise byte is reached. Because of this, <b>single-member files are not seekable and must be</b> <b>decompressed entirely</b>.</p> <h3>Getting the best random access performance</h3>
<p>Use the <b><a href="/docs/linux/man/1-plzip/">plzip</a></b>(1) parallel compressor with the <i>--data-size</i> option set to a small-ish block size. plzip first splits the input file into <i>fixed-size</i> data blocks before compressing each block as a separate member. For example this is the same image as above compressed with plzip on default settings, resulting in a block size of 16 MiB:</p>

<pre> $ lzip --list --verbose lfs.img.lz
   dict   memb  trail   uncompressed   compressed   saved  name
   8 MiB   640      0    10737418240   1839569039  82.87%  lfs.img.lz
           ↑↑↑
          members
</pre>
<p>This file allows <b>random access in constant time</b>. At most 16 MiB will have to be decompressed to seek to any byte. The position of the member that needs to be decompressed can be computed directly.</p>
<p>If you don't have access to plzip, you can achieve the same result using the <b><a href="/docs/linux/man/1-split/">split</a></b>(1) utility together with regular lzip.</p>

<pre> $ split -b 16m disk.img disk.img.part
 $ lzip disk.img.part*
 $ cat disk.img.part*.lz &gt; disk.img.lz
</pre>
<p>Do <i>not</i> just use lzip with the <i>--member-size</i> option, since that option refers to member size, not data block size.</p> <h3>Multi-member files with variable-size data blocks</h3>
<p>Some ways of creating multi-member lzip files, such as the <i>--member-size</i> option or the <b>tarlz</b>(1) utility, result in data blocks of varying sizes. In this case, seeking requires a binary search on the member index and random access takes logarithmic time.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>lzip-max-block=</b>SIZE</dt> 
<dd>The maximum block size that the filter will read. The filter will refuse to read lzip files that contain any data block larger than this size. This value refers to size of the uncompressed block, not the size of the member holding it. <p>This parameter is optional. If not specified it defaults to 512M.</p> </dd> 
<dt><b>lzip-max-depth=</b>N</dt> 
<dd>Maximum number of blocks stored in the LRU block cache. <p>This parameter is optional. If not specified it defaults to 8.</p> <p>The filter may allocate up to maximum block size in file × maxdepth bytes of memory <i>per connection</i>.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-lzip-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-lzip-filter&quot; first appeared in nbdkit 1.42. It is derived from &quot;nbdkit-xz-filter&quot; which first appeared in nbdkit 1.10.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-curl-plugin</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-bzip2-filter</b>(1), <b>nbdkit-gzip-filter</b>(1), <b>nbdkit-partition-filter</b>(1), <b>nbdkit-xz-filter</b>(1), <b><a href="/docs/linux/man/1-lzip/">lzip</a></b>(1), <b><a href="/docs/linux/man/1-plzip/">plzip</a></b>(1), <b>tarlz</b>(1).</p> <h2>AUTHORS</h2>
<p>Jan Felix Langenbach</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Jan Felix Langenbach</p>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
