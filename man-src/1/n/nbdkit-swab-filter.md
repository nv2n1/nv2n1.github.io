---
title: "nbdkit-swab-filter(1)"
name: "nbdkit-swab-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-swab-filter/"
description: "nbdkit-swab-filter – nbdkit filter for swapping byte order"
---

<p>nbdkit-swab-filter – nbdkit filter for swapping byte order</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=swab PLUGIN [PLUGIN-ARGS...] [swab-bits=8|16|32|64]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-swab-filter&quot; is a filter for <b>nbdkit</b>(1) which swaps bytes in the underlying plugin.</p>
<p>One use for this is to read disk images which were formatted on the Atari Falcon, where the IDE controller is wired in reverse order.</p> <h2>EXAMPLE</h2> <h3>Swap bytes from a disk image</h3>
<pre> nbdkit --filter=swab file file=disk.img
</pre>
<p>The above command serves the disk image <i>disk.img</i>, swapping even and odd bytes:</p>

<pre> disk.img   0   1   2   3   4   5 ...
              ╳       ╳       ╳
   output   1   0   3   2   5   4 ...
</pre>
<p>This filter truncates the size of the plugin down to the alignment determined by swab-bits (since operating on an unaligned tail would be awkward). If you need to round the image size up instead to access the last few bytes, combine this filter with <b>nbdkit-truncate-filter</b>(1); fortunately, sector-based disk images are already suitably sized.</p>
<p>Note that this filter fails operations where the offset or count are not aligned to the swab-bits boundaries; if you need byte-level access, apply the <b>nbdkit-blocksize-filter</b>(1) before this one, to get read-modify-write access to individual bytes.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>swab-bits=8</b></dt> 
<dd>This turns off the filter.</dd> 
<dt><b>swab-bits=16</b></dt> 
<dd>This is the default setting which swaps pairs of bytes. This is suitable when reading and writing to Atari Falcon drives.</dd> 
<dt><b>swab-bits=32</b></dt> 
<dd>This swaps the endianness of each 4 byte word in the disk, ie:  <pre>  input    0   1   2   3   4   5   6   7
    </pre>  <pre> output    3   2   1   0   7   6   5   4
    </pre> </dd> 
<dt><b>swab-bits=64</b></dt> 
<dd>This swaps the endianness of each 8 byte word in the disk, ie:  <pre>  input    0   1   2   3   4   5   6   7
    </pre>  <pre> output    7   6   5   4   3   2   1   0
    </pre> <p>This can be used to make <b>nbdkit-pattern-plugin</b>(1) little endian instead of big endian.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-swab-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-swab-filter&quot; first appeared in nbdkit 1.22.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-pattern-plugin</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-blocksize-filter</b>(1). <b>nbdkit-truncate-filter</b>(1), <b>nbdkit-xor-filter</b>(1).</p> <h2>AUTHORS</h2>
<p>François Revol</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2020 François Revol</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
