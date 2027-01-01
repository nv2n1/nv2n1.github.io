---
title: "nbdkit-ones-plugin(1)"
name: "nbdkit-ones-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-ones-plugin/"
description: "nbdkit-ones-plugin – nbdkit plugin filled with repeated 0xff or other bytes"
---

<p>nbdkit-ones-plugin – nbdkit plugin filled with repeated 0xff or other bytes</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit ones [[size=]SIZE] [byte=N]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-ones-plugin&quot; is a plugin for <b>nbdkit</b>(1). Any read returns a repeating pattern of 0xff (all ones) bytes, or another repeating byte if you use the &quot;byte&quot; parameter. Everything written to the virtual device is discarded.</p>
<p>Most NBD consumers will be very confused by this device. It is mainly useful for testing. <b>nbdkit-data-plugin</b>(1) can be used to create a modifiable RAM disk initialized with fixed data.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>byte=</b>N</dt> 
<dd>Set the repeating byte to &quot;N&quot;. The default is 0xff (all ones). <p>Instead of &quot;byte=0&quot; it is more efficient to use <b>nbdkit-null-plugin</b>(1).</p> </dd> 
<dt>[<b>size=</b>]SIZE</dt> 
<dd>Specify the virtual size of the disk image. <p>This parameter is optional. If omitted then a zero-sized device is created.</p> <p>&quot;size=&quot; prefix may be omitted in most cases. See &quot;Magic parameters&quot; in <b>nbdkit</b>(1).</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-ones-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-ones-plugin&quot; first appeared in nbdkit 1.36.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-data-plugin</b>(1), <b>nbdkit-full-plugin</b>(1), <b>nbdkit-null-plugin</b>(1), <b>nbdkit-pattern-plugin</b>(1), <b>nbdkit-random-plugin</b>(1). <b>nbdkit-sparse-random-plugin</b>(1), <b>nbdkit-zero-plugin</b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
