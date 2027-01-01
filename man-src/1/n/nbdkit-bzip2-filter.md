---
title: "nbdkit-bzip2-filter(1)"
name: "nbdkit-bzip2-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-bzip2-filter/"
description: "nbdkit-bzip2-filter – decompress a .bz2 file"
---

<p>nbdkit-bzip2-filter – decompress a .bz2 file</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit file --filter=bzip2 FILENAME.bz2</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-bzip2-filter&quot; is a filter for <b>nbdkit</b>(1) which transparently decompresses a bzip2-compressed file. You can place this filter on top of <b>nbdkit-file-plugin</b>(1) to decompress a local <i>.bz2</i> file.</p>
<p>The filter only allows read-only connections.</p>
<p><b>Note</b> that bzip2 files are not very good for random access in large files because seeking to a position in the bzip2 file involves decompressing all data before that point in the file. A more practical method to compress large disk images is to use <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1) or <b><a href="/docs/linux/man/1-plzip/">plzip</a></b>(1). Both <b>nbdkit-xz-filter</b>(1) and <b>nbdkit-lzip-filter</b>(1) support block-level decompression if the file was compressed using the right options.</p>
<p>To allow seeking this filter has to keep the contents of the complete uncompressed file, which it does in a hidden temporary file under $TMPDIR.</p> <h2>PARAMETERS</h2>
<p>There are no parameters specific to this filter.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;TMPDIR&quot;</dt> 
<dd>Because the bzip2 format is not seekable, this filter has to store the complete contents of the compressed file in a temporary file located in <i>/var/tmp</i> by default. You can override this location by setting the &quot;TMPDIR&quot; environment variable before starting nbdkit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-bzip2-filter.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-bzip2-filter&quot; first appeared in nbdkit 1.40. It is derived from the &quot;nbdkit-gzip-filter&quot; which first appeared in nbdkit 1.22.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit-file-plugin</b>(1), <b>nbdkit-gzip-filter</b>(1), <b>nbdkit-lzip-filter</b>(1), <b>nbdkit-tar-filter</b>(1), <b>nbdkit-xz-filter</b>(1), <b>nbdkit</b>(1), <b>nbdkit-plugin</b>(3).</p> <h2>AUTHORS</h2>
<p>Georg Pfuetzenreuter Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Georg Pfuetzenreuter Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
