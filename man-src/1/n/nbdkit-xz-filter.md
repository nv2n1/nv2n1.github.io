---
title: "nbdkit-xz-filter(1)"
name: "nbdkit-xz-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-xz-filter/"
description: "nbdkit-xz-filter – nbdkit xz filter"
---

<p>nbdkit-xz-filter – nbdkit xz filter</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=xz file FILENAME.xz
 nbdkit --filter=xz curl https://example.com/FILENAME.xz</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-xz-filter&quot; is a filter for <b>nbdkit</b>(1) which uncompresses the underlying plugin on the fly. The filter only supports read-only connections.</p> <h3>Getting best random access performance from xz</h3>
<p><b><a href="/docs/linux/man/1-xz/">xz</a></b>(1) files are split into streams and blocks. Most xz files contain only one stream which contains one or more blocks. You can find out how many streams and blocks are in an xz file by doing:</p>

<pre> $ xz --list winxp.img.xz
 Strms  Blocks   Compressed Uncompressed  Ratio  Check   Filename
     1       1  2,100.0 MiB  6,144.0 MiB  0.342  CRC64   winxp.img.xz
    ↑↑↑     ↑↑↑
  streams  blocks
</pre>
<p>xz files are seekable on block boundaries only. Seeking is done by seeking directly to the lower block boundary, then uncompressing data until the precise byte is reached. As uncompressing xz data is slow, <b>to get best random access performance, you must prepare your xz</b> <b>files with many small blocks.</b></p>
<p>Use the <i>--block-size</i> option with a small-ish block size. For example this is the same image compressed with a 16 MB block size:</p>

<pre> $ xz --best --block-size=16777216 winxp.img
             ─────────────────────
 $ xz --list winxp.img.xz
 Strms  Blocks   Compressed Uncompressed  Ratio  Check   Filename
     1     384  2,120.1 MiB  6,144.0 MiB  0.345  CRC64   winxp.img.xz
           ↑↑↑
          blocks
</pre>
<p>This file can be accessed randomly. At most 16 MB will have to be uncompressed to seek to any byte.</p>
<p>As you would expect, xz cannot compress as efficiently when using a smaller block size. The space penalty in the above example is &lt; 1% of the compressed file size.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>xz-max-block=</b>SIZE</dt> 
<dd>The maximum block size that the filter will read. The filter will refuse to read xz files that contain any block larger than this size. <p>See the discussion above about creating xz files with small block sizes in order to reduce memory usage and increase performance.</p> <p>This parameter is optional. If not specified it defaults to 512M.</p> </dd> 
<dt><b>xz-max-depth=</b>N</dt> 
<dd>Maximum number of blocks stored in the LRU block cache. <p>This parameter is optional. If not specified it defaults to 8.</p> <p>The filter may allocate up to maximum block size in file × maxdepth bytes of memory <i>per connection</i>.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-xz-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-xz-filter&quot; first appeared in nbdkit 1.10. It is derived from an earlier plugin that first appeared in nbdkit 1.0.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-curl-plugin</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-gzip-filter</b>(1), <b>nbdkit-lzip-filter</b>(1), <b>nbdkit-bzip2-filter</b>(1), <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
