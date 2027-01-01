---
title: "nbdkit-checkwrite-filter(1)"
name: "nbdkit-checkwrite-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-checkwrite-filter/"
description: "nbdkit-checkwrite-filter – check writes match contents of plugin"
---

<p>nbdkit-checkwrite-filter – check writes match contents of plugin</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=checkwrite PLUGIN [-D checkwrite.showdiffs=1]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-checkwrite-filter&quot; is an nbdkit filter that turns write operations into checks that what is written matches the existing content of the plugin. If the content matches then the write operation succeeds (doing nothing). If not then the write operation fails returning EIO Input/output error.</p>
<p>The purpose of this filter is to test copying tools as described below.</p>
<p>The underlying plugin is opened read-only and is never written to. All write-like operations are covered by this filter, such as trimming and zeroing. This filter tests the logical equivalence of the writes, ignoring differences in sparseness.</p> <h3>Using this filter to test copying tools</h3>
<p>You can check that a copying tool is copying data correctly by creating an nbdkit instance containing some test data, overlaying this filter, and copying from and to nbdkit at the same time:</p>

<pre> nbdkit --filter=checkwrite data &quot;@32768 1&quot; \
        --run 'nbdcopy &quot;$uri&quot; &quot;$uri&quot;'
</pre>

<pre> nbdkit --filter=checkwrite file disk.img \
        --run 'nbdcopy &quot;$uri&quot; &quot;$uri&quot;'
</pre>

<pre> nbdkit --filter=checkwrite linuxdisk testdir/ \
        --run 'qemu-img convert -n &quot;$uri&quot; &quot;$uri&quot;'
</pre>
<p>If the copying program is buggy then you will see EIO errors and (if the copying program also handles errors correctly) it should exit with an error.</p> <h3>Other plugins for testing NBD tools</h3>
<p>If you are doing this kind of testing you will also want to look at <b>nbdkit-random-plugin</b>(1) and <b>nbdkit-sparse-random-plugin</b>(1). These plugins already have this behaviour built in to them (because it is more efficient to build it into the plugin) — you do <b>not</b> need to use this filter with those plugins. This filter is useful for testing with arbitrary plugins.</p> <h2>PARAMETERS</h2>
<p>There are no parameters specific to this filter. Parameters are passed through to the underlying plugin.</p> <h2>DEBUG FLAG</h2>
<p>When both foreground mode and debugging are enabled (<i>-fv</i>) you can get checkwrite to show the differences between what was written and what should have been written by adding:</p>

<pre> nbdkit -fv --filter=checkwrite -D checkwrite.showdiffs=1 [...]
</pre>
<p>For further information on the format used see <b>nbdkit_debug_hexdiff</b>(3).</p> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-checkwrite-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-checkwrite-filter&quot; first appeared in nbdkit 1.24.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-random-plugin</b>(1), <b>nbdkit-sparse-random-plugin</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-plugin</b>(3), <b>nbdkit_debug_hexdiff</b>(3), <b>nbdcopy</b>(1), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
