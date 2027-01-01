---
title: "nbdkit-noparallel-filter(1)"
name: "nbdkit-noparallel-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-noparallel-filter/"
description: "nbdkit-noparallel-filter – nbdkit noparallel filter"
---

<p>nbdkit-noparallel-filter – nbdkit noparallel filter</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=noparallel plugin [serialize=MODE] [plugin-args...]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-noparallel-filter&quot; is a filter that intentionally disables parallelism in handling requests from clients. It is mainly useful for evaluating timing differences between various levels of parallelism. It can also be used as a way to work around any bugs in a plugin's claimed level of parallel support, without recompiling the plugin, or to ease efforts when connecting with a client that can batch up several requests but is not prepared to handle out-of-order replies.</p>
<p>To limit the number of concurrent clients it's usually better to use <b>nbdkit-limit-filter</b>(1).</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>serialize=requests</b></dt> 
 
<dt><b>serialize=all-requests</b></dt> 
 
<dt><b>serialize=connections</b></dt> 
<dd>Optional, controls how much serialization the filter will enforce. Mode <b>requests</b> (default) prevents a single client from having more than one in-flight request, but does not prevent parallel requests from a second connection (if the plugin supports that). Mode <b>all-requests</b> is stricter, enforcing that at most one request (regardless of connection) will be active, but does not prevent parallel connections (if the plugin supports that). Mode <b>connections</b> is strictest, where there can be at most one client at a time, and where the server will no longer advertise &quot;NBD_FLAG_MULTI_CONN&quot; to clients.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Serve the file <i>disk.img</i>, but disallow out-of-order transaction completion to a given client:</p>

<pre> nbdkit --filter=noparallel file disk.img
</pre>
<p>Serve the file <i>disk.img</i>, but allowing only one client at a time:</p>

<pre> nbdkit --filter=noparallel file serialize=connections disk.img
</pre> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-noparallel-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-noparallel-filter&quot; first appeared in nbdkit 1.14.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-fua-filter</b>(1), <b>nbdkit-limit-filter</b>(1), <b>nbdkit-multi-conn-filter</b>(1), <b>nbdkit-nocache-filter</b>(1), <b>nbdkit-noextents-filter</b>(1), <b>nbdkit-nozero-filter</b>(1).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
