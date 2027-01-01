---
title: "nbdkit-xor-filter(1)"
name: "nbdkit-xor-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-xor-filter/"
description: "nbdkit-xor-filter – obfuscate contents of a plugin with XOR"
---

<p>nbdkit-xor-filter – obfuscate contents of a plugin with XOR</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=xor [PLUGIN ARGS ...] xor=VALUE xorlen=LENBYTES
 nbdkit --filter=xor [PLUGIN ARGS ...] xor=rand[:SEED]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-xor-filter&quot; is a filter for <b>nbdkit</b>(1) which XORs (exclusive or) a value across all of the data in the underlying plugin. This can be used to obfuscate the contents of a plugin or as a trivial, insecure, but fast type of encryption. For proper encryption, see <b>nbdkit-luks-filter</b>(1).</p>
<p>This filter has two modes. You can XOR with a fixed repeating pattern:</p>

<pre> nbdkit file disk.img --filter=xor xor=0xDEADBEEF xorlen=4
</pre>
<p>Or you can XOR with the output of a pseudo-random number generator (PRNG) with an optional seed by using &quot;xor=rand[:SEED]&quot;. The result is more obfuscated. In this mode &quot;xorlen&quot; is not used:</p>

<pre> nbdkit file disk.img --filter=xor xor=rand:1984
</pre>
<p>This filter does not currently support sparse plugins. Trim operations will fill the backing plugin with XORed zeroes (which makes it easy to read out the &quot;key&quot;, another reason why this is not secure).</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>xor=</b>VALUE</dt> 
<dd>The value to be XORed with the underlying data. This is truncated or extended to &quot;xorlen&quot; bytes. Usually you want to specify this in hex using the &quot;0x&quot; prefix. <p>The value is big endian. For example &quot;xor=0x123456 xorlen=3&quot; will XOR bytes as follows:</p>  <pre> data:     A0 A1 A2 A3 A4 A5 A6
 XOR with: 12 34 56 12 34 56 12
           ────────────────────
 result:   B2 95 F4 B1 90 F3 B4
    </pre> </dd> 
<dt><b>xor=rand</b></dt> 
 
<dt><b>xor=rand:</b>SEED</dt> 
<dd>XOR the underlying data with the output of a pseudo-random number generator (PRNG). Optionally a seed for the PRNG may be given (otherwise the seed is 0). <p>The &quot;xor&quot; parameter is required.</p> </dd> 
<dt><b>xorlen=</b>LENBYTES</dt> 
<dd>The length of the XOR value, in bytes. Any length from 1 to 8 is supported. <p>This parameter is required when using &quot;xor=VALUE&quot; and should not be set for &quot;xor=rand&quot;.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-xor-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-xor-filter&quot; first appeared in nbdkit 1.48.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-luks-filter</b>(1), <b>nbdkit-map-filter</b>(1), <b>nbdkit-pattern-plugin</b>(1), <b>nbdkit-random-plugin</b>(1), <b>nbdkit-swab-filter</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit_parse_uint64_t</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
