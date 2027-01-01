---
title: "nbdkit-evil-filter(1)"
name: "nbdkit-evil-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-evil-filter/"
description: "nbdkit-evil-filter – add random data corruption to reads"
---

<p>nbdkit-evil-filter – add random data corruption to reads</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=evil PLUGIN [PLUGIN-ARGS...]
        evil=[cosmic-rays|stuck-bits|stuck-wires]
        [evil-probability=PROB] [evil-stuck-probability=PROB]
        [evil-seed=SEED]</code></pre><h2>DESCRIPTION</h2>
<p>nbdkit-evil-filter is a Byzantine filter for <b>nbdkit</b>(1) that randomly corrupts data when reading from the underlying plugin. This can be used for testing filesystem checksums. Note that it does not change write operations, so the underlying plugin contains the correct data.</p>
<p><b>nbdkit-error-filter</b>(1) is a related filter that injects hard errors into the NBD protocol.</p>
<p>This filter has several modes, controlled using the &quot;evil=...&quot; parameter. These are:</p>
<dl> 
<dt>&quot;evil=cosmic-rays&quot;</dt> 
<dd>Bits are flipped at random when reading data. The probability that a bit is flipped is controlled using the &quot;evil-probability&quot; parameter, defaulting to 1e-8 (on average 1 in every 100 million bits read is flipped).</dd> 
<dt>&quot;evil=stuck-bits&quot;</dt> 
<dd>This is the default mode. <p>Fixed bits in the backing file are stuck randomly high or low. The &quot;evil-probability&quot; parameter controls the expected probability that a particular bit is stuck, defaulting in this mode to 1e-8 (1 in 100 million). &quot;evil-stuck-probability&quot; controls the probability that a stuck bit is read as its stuck value or its correct value, defaulting to 100% (always read as a stuck bit).</p> </dd> 
<dt>&quot;evil=stuck-wires&quot;</dt> 
<dd>This is similar to &quot;stuck-bits&quot; but instead of simulating bad backing data, it simulates stuck wires along the data path (eg. in a register). The difference is that when reading, the stuck bit always happens at the same position in the packet of data being read, regardless of where on the underlying disk it is being read from. &quot;evil-probability&quot; controls the probability of a stuck wire, defaulting in this mode to 1e-6 (1 in 1 million). &quot;evil-stuck-probability&quot; controls the probability that a stuck bit is read as its stuck value or its correct value, defaulting to 100% (always read as a stuck bit).</dd>
</dl> <h2>EXAMPLES</h2>
<p>Add some stuck bits to the backing file at random:</p>

<pre> nbdkit --filter=evil file disk.img
</pre>
<p>Cosmic rays will flip (on average) one in every 100 million bits copied from the backing file over NBD:</p>

<pre> nbdkit --filter=evil file disk.img evil=cosmic-rays \
        --run 'nbdcopy $uri output.img'
</pre> <h2>NOTES</h2> <h3>Extents</h3>
<p>Plugins can be sparse. This filter only corrupts bits in non-sparse parts of the backing disk and it leaves sparse regions unchanged (which is realistic behaviour). If you wish to use this filter to corrupt sparse regions, then combine this filter with <b>nbdkit-noextents-filter</b>(1). For example:</p>

<pre> nbdkit --filter=evil --filter=noextents memory 1G
</pre> <h3>Probability limited to [ 1e-12 .. 1/8 ]</h3>
<p>The current implementation limits probabilities to the range [ 1e-12 .. 1/8 ]. Values below this range are treated the same as 0%. Values above this range are treated the same as 100%.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>evil=cosmic-rays</b></dt> 
 
<dt><b>evil=stuck-bits</b></dt> 
 
<dt><b>evil=stuck-wires</b></dt> 
<dd>Select the mode of evil. See the &quot;DESCRIPTION&quot; above. The default is &quot;stuck-bits&quot;.</dd> 
<dt><b>evil-probability=</b>N</dt> 
 
<dt><b>evil-probability=</b>N<b>:</b>M</dt> 
 
<dt><b>evil-probability=</b>N<b>%</b></dt> 
<dd>Set the probability for the mode. You can either use a floating point number between 0 and 1, eg. &quot;evil-probability=0.001&quot; or &quot;evil-probability=1e-6&quot;. Or you can write it as N in M, eg. &quot;evil-probability=1:1000000&quot; or &quot;evil-probability=3.33:100000&quot;. Or you can write this as a percentage, eg. &quot;evil-probability=1%&quot;. <p>The default probability depends on the mode.</p> </dd> 
<dt><b>evil-seed=</b>SEED</dt> 
<dd>To make runs repeatable, use this to set a seed for the random number generator. Note that runs are repeatable only if you use the same version of nbdkit, since in future we may change the algorithm. <p>The default is to choose a seed at random.</p> </dd> 
<dt><b>evil-stuck-probability=</b>N</dt> 
 
<dt><b>evil-stuck-probability=</b>N<b>:</b>M</dt> 
 
<dt><b>evil-stuck-probability=</b>N<b>%</b></dt> 
<dd>For the &quot;stuck-*&quot; modes, the probability that when reading a stuck bit you will read the stuck bit or the correct value. This defaults to 1 (ie. 100%) which means the bit is always stuck. Setting it to 0.5 for example will mean that half the time the bit appears stuck and half the time you see the correct value.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-evil-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-evil-filter&quot; first appeared in nbdkit 1.36.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-delay-filter</b>(1), <b>nbdkit-noextents-filter</b>(1), <b>nbdkit-error-filter</b>(1), <b>nbdkit_parse_probability</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
