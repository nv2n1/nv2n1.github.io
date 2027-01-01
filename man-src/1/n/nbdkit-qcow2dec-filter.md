---
title: "nbdkit-qcow2dec-filter(1)"
name: "nbdkit-qcow2dec-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-qcow2dec-filter/"
description: "nbdkit-qcow2dec-filter – decode qcow2 files"
---

<p>nbdkit-qcow2dec-filter – decode qcow2 files</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=qcow2dec PLUGIN</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-qcow2dec-filter&quot; is a filter for <b>nbdkit</b>(1) that can decode some qcow2 files. You can use it on top of plugins that provide qcow2 data, such as <b>nbdkit-file-plugin</b>(1) or <b>nbdkit-curl-plugin</b>(1). For example to expose a local qcow2 file as raw format over NBD:</p>

<pre> nbdkit -r --filter=qcow2dec file image.qcow2
</pre>
<p>This filter can only decode qcow2 files, it cannot write to them, and it has other limitations. See &quot;LIMITATIONS&quot; below. The NBD export will be read-only unless you use <b>nbdkit-cow-filter</b>(1) on top.</p>
<p><b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8) is an alternate NBD server with native support for qcow2.</p> <h2>LIMITATIONS</h2>
<p>This filter has several limitations, and some of them we never intend to implement. For general qcow2 access, especially creating and writing to qcow2 files, it is always better to use qemu and tools such as <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1) and <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8).</p>
<dl> 
<dt>Read-only</dt> 
<dd>This filter only supports decoding qcow2 into raw format. You cannot write to the qcow2 file. The NBD export will be read-only.</dd> 
<dt>Versions 2 and 3 only</dt> 
<dd>Only qcow2 subversions 2 and 3 (a.k.a. &quot;compat=0.10&quot; and &quot;compat=1.1&quot;) are supported.</dd> 
<dt>Deflate or Zstd compression only</dt> 
<dd>The most common types of qcow2 compression are supported if nbdkit was built with the correct libraries. To find out which types of compression are supported, use:  <pre> $ nbdkit null --filter=qcow2dec --dump-plugin
 ...
 qcow2dec_deflate=yes       # printed if Deflate (zlib) is supported
 qcow2dec_zstd=yes          # printed if Zstd is supported
    </pre> </dd> 
<dt>No snapshots</dt> 
<dd>We may add the ability to extract an internal snapshot in future.</dd> 
<dt>No bitmaps</dt> 
<dd>It may be possible to support bitmaps in future.</dd> 
<dt>No backing files</dt> 
 
<dt>No dirty or corrupted qcow2 files</dt> 
 
<dt>No encryption</dt> 
 
<dt>No extended L2 entries</dt> 
 
<dt>No external data files</dt> 
<dd>These features are not currently supported and unlikely to be supported in future.</dd>
</dl> <h2>PARAMETERS</h2>
<p>There are no parameters specific to this filter. Parameters are passed through to the underlying plugin.</p> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-qcow2dec-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-qcow2dec-filter&quot; first appeared in nbdkit 1.36.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-cow-filter</b>(1), <b>nbdkit-curl-plugin</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-filter</b>(3), https://github.com/qemu/qemu/blob/master/docs/interop/qcow2.txt, https://web.archive.org/web/20201006212750/https://people.gnome.org/~markmc/qcow-image-format-version-1.html, <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1), <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
