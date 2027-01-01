---
title: "nbdkit-pattern-plugin(1)"
name: "nbdkit-pattern-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-pattern-plugin/"
description: "nbdkit-pattern-plugin – plugin to serve a fixed pattern of data for testing"
---

<p>nbdkit-pattern-plugin – plugin to serve a fixed pattern of data for testing</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit pattern [size=]SIZE [stride=BLOCK_SIZE]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-pattern-plugin&quot; is a plugin for <b>nbdkit</b>(1) which serves a fixed pattern of data, read only. This is used for testing nbdkit filters and NBD clients.</p>
<p>To create test disks filled with other repeated patterns use <b>nbdkit-data-plugin</b>(1) or <b>nbdkit-ones-plugin</b>(1) instead. To create disks filled with random data, use <b>nbdkit-random-plugin</b>(1) or <b>nbdkit-sparse-random-plugin</b>(1).</p>
<p>The fixed pattern is the offset, as a 64 bit big endian integer, every 8 bytes. In hexadecimal this looks like:</p>

<pre> offset                         data
  0000:   00 00 00 00 00 00 00 00   00 00 00 00 00 00 00 08
  0010:   00 00 00 00 00 00 00 10   00 00 00 00 00 00 00 18
  0020:   00 00 00 00 00 00 00 20   00 00 00 00 00 00 00 28
                                  ↗ └──────────┬──────────┘
              byte at offset 0x28              │
                                               │
                                     64 bit big endian int
                                     encoding offset 0x28
</pre>
<p>The size of the virtual disk must be specified using the &quot;size&quot; parameter. If the size is not a multiple of 8 then the last 8 byte offset in the pattern is truncated.</p> <h3>Upper bits</h3>
<p>The &quot;upper&quot; parameter can be used to set the top 16 bits of each word in the pattern. This can be used to distinguish between different instances of nbdkit-pattern-plugin, or when testing copies to ensure that different data is copied each time. For example setting &quot;upper=0x1234&quot; changes the pattern to:</p>

<pre> offset                         data
  0000:   12 34 00 00 00 00 00 00   12 34 00 00 00 00 00 08
  0010:   12 34 00 00 00 00 00 10   12 34 00 00 00 00 00 18
  0020:   12 34 00 00 00 00 00 20   12 34 00 00 00 00 00 28
</pre>
<p>The upper value is XOR-ed into the top 16 bits, the default is 0.</p> <h3>Strides</h3>
<p>Using the &quot;stride&quot; parameter you can create a pattern where each block of data has a unique number. This is useful for tracking down disk corruption where blocks of data may be transposed. For example, with 4096 byte block-based storage, using &quot;stride=4k&quot; will produce a pattern like this:</p>

<pre> offset                         data
  0000:   00 00 00 00 00 00 00 00   00 00 00 00 00 00 00 00
  0010:   00 00 00 00 00 00 00 00   00 00 00 00 00 00 00 00
  ...
  ...                          block at offset 0x1000 (4k)
  ...                        ↙
  1000:   00 00 00 00 00 00 10 00   00 00 00 00 00 00 00 00
  1010:   00 00 00 00 00 00 00 00   00 00 00 00 00 00 00 00
  ...
  ...                          block at offset 0x2000 (8k)
  ...                        ↙
  2000:   00 00 00 00 00 00 20 00   00 00 00 00 00 00 00 00
  2010:   00 00 00 00 00 00 00 00   00 00 00 00 00 00 00 00
</pre> <h3>Writes and testing copying</h3>
<p>Writing to the disk is possible. If you do this the plugin will check that what you are writing exactly matches what would be read at the same offset (if not, it returns EIO error). You can use this to test copying programs by making the source and destination NBD URIs be the same:</p>

<pre> nbdkit pattern size=100M --run 'nbdcopy &quot;$uri&quot; &quot;$uri&quot;'
</pre>
<p>&quot;qemu-img convert&quot; could be used in place of nbdcopy. See also <b>nbdkit-checkwrite-filter</b>(1).</p> <h3>Largest possible size</h3>
<p>nbdkit itself limits plugins to 2⁶³-1 bytes (decimal: 9223372036854775807, hexadecimal: 0x7fff_ffff_ffff_ffff).</p>
<p>To test if NBD clients are free of bugs (not to mention nbdkit itself) you can use:</p>

<pre> nbdkit pattern 9223372036854775807
</pre>
<p>Note this is too large for qemu to open.</p> <h3>Little endian pattern</h3>
<p>To get a little endian pattern instead of big endian apply <b>nbdkit-swab-filter</b>(1) on top of this plugin:</p>

<pre> nbdkit pattern 1G --filter=swab swab-bits=64
</pre> <h2>PARAMETERS</h2>
<dl> 
<dt>[<b>size=</b>]SIZE</dt> 
<dd>Specify the virtual size of the disk image. <p>This parameter is required.</p> <p>&quot;size=&quot; prefix may be omitted in most cases. See &quot;Magic parameters&quot; in <b>nbdkit</b>(1).</p> </dd> 
<dt><b>stride=</b>BLOCK_SIZE</dt> 
<dd>Instead of writing the 64 bit integers sequentially, place them at the beginning of each &quot;BLOCK_SIZE&quot; block. See &quot;Strides&quot; above. <p>The minimum, and default, stride is 8 which places the integers sequentially with no gaps. The stride must be a power of two.</p> </dd> 
<dt><b>upper=</b>N</dt> 
<dd>XOR &quot;N&quot; (N=0..65535) with the top 16 bits of the pattern word. You can prefix the value with &quot;0x&quot; for hexadecimal. The default is 0.</dd> 
<dt><b>upper=random</b></dt> 
<dd>On each run of nbdkit, a random number in the range 1..65535 (not 0) is chosen for the upper 16 bits of each word.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-pattern-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-pattern-plugin&quot; first appeared in nbdkit 1.6.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-checkwrite-filter</b>(1), <b>nbdkit-data-plugin</b>(1), <b>nbdkit-full-plugin</b>(1), <b>nbdkit-null-plugin</b>(1), <b>nbdkit-ones-plugin</b>(1), <b>nbdkit-offset-filter</b>(1), <b>nbdkit-random-plugin</b>(1), <b>nbdkit-sparse-random-plugin</b>(1), <b>nbdkit-swab-filter</b>(1), <b>nbdkit-xor-filter</b>(1), <b>nbdkit-zero-plugin</b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
