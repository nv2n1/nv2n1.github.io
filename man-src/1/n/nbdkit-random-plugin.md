---
title: "nbdkit-random-plugin(1)"
name: "nbdkit-random-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-random-plugin/"
description: "nbdkit-random-plugin – plugin to serve random data"
---

<p>nbdkit-random-plugin – plugin to serve random data</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit random [size=]SIZE [seed=SEED] [fast=true]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-random-plugin&quot; is a plugin for <b>nbdkit</b>(1) which serves random data. This plugin is mainly good for testing NBD clients. This plugin creates a non-sparse random disk, for a sparse random disk see <b>nbdkit-sparse-random-plugin</b>(1). For a plugin containing a predictable test pattern see <b>nbdkit-pattern-plugin</b>(1).</p>
<p>The size of the virtual disk must be specified using the &quot;size&quot; parameter. If you specify the &quot;seed&quot; parameter then you will get the same random data over multiple runs with the same seed.</p>
<p>In &quot;fast=true&quot; mode, the same sector of random data is repeated across the disk with small variations. As the name suggests, this is much faster, and is usually sufficient for testing.</p>
<p>The random data is generated using an <i>insecure</i> method.</p> <h3>Writes and testing copying</h3>
<p>Writing to the disk is possible. If you do this the plugin will check that what you are writing exactly matches what would be read at the same offset (if not, it returns EIO error). You can use this to test copying programs by making the source and destination NBD URIs be the same:</p>

<pre> nbdkit random size=100M --run 'nbdcopy &quot;$uri&quot; &quot;$uri&quot;'
</pre>
<p>&quot;qemu-img convert&quot; could be used in place of nbdcopy. See also <b>nbdkit-checkwrite-filter</b>(1).</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>fast=true</b></dt> 
<dd>Instead of generating completely random data, a single sector of random data is generated when the plugin starts up, which is duplicated across the disk with variations.</dd> 
<dt>[<b>size=</b>]SIZE</dt> 
<dd>Specify the virtual size of the disk image. <p>This parameter is required.</p> <p>&quot;size=&quot; prefix may be omitted in most cases. See &quot;Magic parameters&quot; in <b>nbdkit</b>(1).</p> </dd> 
<dt><b>seed=</b>SEED</dt> 
<dd>Specify the random seed to get repeatable data over multiple runs. <p>If not specified then a random seed is chosen.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-random-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-random-plugin&quot; first appeared in nbdkit 1.4.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-data-plugin</b>(1), <b>nbdkit-full-plugin</b>(1), <b>nbdkit-null-plugin</b>(1), <b>nbdkit-ones-plugin</b>(1), <b>nbdkit-pattern-plugin</b>(1), <b>nbdkit-sparse-random-plugin</b>(1), <b>nbdkit-zero-plugin</b>(1), <b>nbdcopy</b>(1), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
