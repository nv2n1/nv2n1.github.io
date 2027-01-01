---
title: "nbdkit-sparse-random-plugin(1)"
name: "nbdkit-sparse-random-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-sparse-random-plugin/"
description: "nbdkit-sparse-random-plugin – make sparse random disks"
---

<p>nbdkit-sparse-random-plugin – make sparse random disks</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit sparse-random [size=]SIZE [blocksize=N]
                      [seed=SEED] [percent=N] [runlength=N]
                      [random-content=true]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-sparse-random-plugin&quot; is a plugin for <b>nbdkit</b>(1) which makes disks containing sparse blocks of random data. These disks have a similar shape to virtual machine disks, and this plugin can be used to benchmark disk copying tools like <b>nbdcopy</b>(1). To get a non-sparse random disk, see <b>nbdkit-random-plugin</b>(1). For a plugin containing a predictable test pattern see <b>nbdkit-pattern-plugin</b>(1).</p>
<p>The size of the virtual disk must be specified using the &quot;size&quot; parameter. If you specify the &quot;seed&quot; parameter then you will get the same random data over multiple runs with the same seed.</p>
<p>The &quot;percent&quot; parameter controls the percentage of the disk which contains random data versus sparse empty space.</p>
<p>The plugin does not generate random data spread evenly over the disk. Instead to make it look more like a real virtual machine disk, it tries to create runs of data and runs of empty space. The &quot;runlength&quot; parameter controls the average length of each run of random data.</p>
<p>The data in each block normally consists of the same random non-zero byte repeated over the whole block. If you want fully random content within each block use &quot;random-content=true&quot;. This is not the default because earlier testing of this plugin showed that a great deal of time was spent generating random content. The random content is generated using a method which is <i>not</i> cryptographically secure.</p> <h3>Writes and testing copying</h3>
<p>Writes to the disk verify that the data written is the same as the data read (if not, returning EIO). Thus when testing copies you can use a single instance of this plugin for both read and write:</p>

<pre> nbdkit sparse-random size=1T --run 'nbdcopy &quot;$uri&quot; &quot;$uri&quot;'
</pre>
<p>&quot;qemu-img convert&quot; could be used in place of nbdcopy. See also <b>nbdkit-checkwrite-filter</b>(1).</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>blocksize=</b>N</dt> 
<dd>Set the block size. This is the granularity that this plugin operates at. Sparse extents will be aligned to the block size. <p>It must be a power of 2 and ≥ 1024. The default is 4096.</p> </dd> 
<dt><b>percent=</b>N</dt> 
<dd>Specify the approximate percentage of the disk which contains random data versus sparse empty space. The default is 10 (10%). &quot;percent=0&quot; will create a completely empty disk and &quot;percent=100&quot; will create a completely full disk.</dd> 
<dt><b>random-content=true</b></dt> 
<dd>By default a single random non-zero byte is repeated over the whole block, which is fast to generate and check. If you want blocks where each byte is random, use this setting.</dd> 
<dt><b>runlength=</b>N</dt> 
<dd>Specify the average length of runs of random data. This is expressed in bytes and the usual modifiers can be used. The default is 16M, meaning that (on average) data runs will be 16 megabytes in length.</dd> 
<dt><b>seed=</b>SEED</dt> 
<dd>Specify the random seed to get repeatable data over multiple runs. <p>If not specified then a random seed is chosen.</p> </dd> 
<dt>[<b>size=</b>]SIZE</dt> 
<dd>Specify the virtual size of the disk image. <p>This parameter is required.</p> <p>&quot;size=&quot; prefix may be omitted in most cases. See &quot;Magic parameters&quot; in <b>nbdkit</b>(1).</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-sparse-random-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-sparse-random-plugin&quot; first appeared in nbdkit 1.24.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-data-plugin</b>(1), <b>nbdkit-full-plugin</b>(1), <b>nbdkit-null-plugin</b>(1), <b>nbdkit-ones-plugin</b>(1), <b>nbdkit-pattern-plugin</b>(1), <b>nbdkit-random-plugin</b>(1), <b>nbdkit-zero-plugin</b>(1), <b>nbdcopy</b>(1), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
