---
title: "nbdkit-nozero-filter(1)"
name: "nbdkit-nozero-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-nozero-filter/"
description: "nbdkit-nozero-filter – nbdkit nozero filter"
---

<p>nbdkit-nozero-filter – nbdkit nozero filter</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=nozero plugin [plugin-args...] \
   [zero-mode=MODE] [fast-zero-mode=MODE]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-nozero-filter&quot; is a filter that intentionally disables efficient handling of sparse file holes (ranges of all-zero bytes) across the NBD protocol. It is mainly useful for evaluating timing differences between naive vs. sparse-aware connections, and for testing client or server fallbacks.</p> <h2>PARAMETERS</h2>
<p>The parameters &quot;zero-mode&quot; and &quot;fast-zero-mode&quot; are optional and control which mode the filter will use.</p>
<dl> 
<dt><b>zero-mode=none</b></dt> 
 
<dt><b>zeromode=none</b></dt> 
<dd>Zero support is not advertised to the client; clients must explicitly write any regions of zero like any other normal write. <p>This is the default if the &quot;zeromode&quot; parameter is not specified.</p> </dd> 
<dt><b>zero-mode=emulate</b></dt> 
 
<dt><b>zeromode=emulate</b></dt> 
<dd>Zero support is advertised, but emulated by the filter by using the plugin's &quot;pwrite&quot; callback, regardless of whether the plugin itself has a more efficient &quot;zero&quot; callback.</dd> 
<dt><b>zero-mode=notrim</b></dt> 
 
<dt><b>zeromode=notrim</b></dt> 
<dd>(nbdkit ≥ 1.14) <p>Zero requests are forwarded on to the plugin, except that the plugin will never see the &quot;NBDKIT_MAY_TRIM&quot; flag. This can help determine if the client permitting trimming during zero operations makes a difference. It is an error to request this mode if the plugin lacks the &quot;zero&quot; callback.</p> </dd> 
<dt><b>zero-mode=plugin</b></dt> 
 
<dt><b>zeromode=plugin</b></dt> 
<dd>(nbdkit ≥ 1.16) <p>Zero requests are forwarded on to the plugin, unchanged by the filter; this mode is helpful when experimenting with the &quot;fastzeromode&quot; parameter. It is an error to request this mode if the plugin lacks the &quot;zero&quot; callback.</p> </dd> 
<dt><b>fast-zero-mode=none</b></dt> 
 
<dt><b>fastzeromode=none</b></dt> 
<dd>(nbdkit ≥ 1.16) <p>Support for fast zeroing is not advertised to the client.</p> </dd> 
<dt><b>fast-zero-mode=slow</b></dt> 
 
<dt><b>fastzeromode=slow</b></dt> 
<dd>(nbdkit ≥ 1.16) <p>Fast zero support is advertised to the client, but all fast zero requests result in an immediate &quot;ENOTSUP&quot; failure rather than performing any fallback attempts.</p> </dd> 
<dt><b>fast-zero-mode=ignore</b></dt> 
 
<dt><b>fastzeromode=ignore</b></dt> 
<dd>(nbdkit ≥ 1.16) <p><b>This mode is unsafe</b>: Fast zero support is advertised to the client, but all fast zero requests behave as if the fast zero flag had not been included. This behavior is typically contrary to the NBD specification, but can be useful for comparison against the actual fast zero implementation to see if fast zeroes make a difference.</p> </dd> 
<dt><b>fast-zero-mode=default</b></dt> 
 
<dt><b>fastzeromode=default</b></dt> 
<dd>(nbdkit ≥ 1.16) <p>This mode is the default. When paired with &quot;zero-mode=emulate&quot;, fast zeroes are advertised but fast zero requests always fail (similar to &quot;slow&quot;); when paired with &quot;zero-mode=notrim&quot; or &quot;zero-mode=plugin&quot;, fast zero support is left to the plugin (although in the latter case, the nozero filter could be omitted for the same behavior).</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Serve the file <i>disk.img</i>, but force the client to write zeroes explicitly rather than with &quot;NBD_CMD_WRITE_ZEROES&quot;:</p>

<pre> nbdkit --filter=nozero file disk.img
</pre>
<p>Serve the file <i>disk.img</i>, allowing the client to take advantage of less network traffic via &quot;NBD_CMD_WRITE_ZEROES&quot;, but fail any fast zero requests up front and force all other zero requests to write data explicitly rather than punching any holes:</p>

<pre> nbdkit --filter=nozero file zero-mode=emulate disk.img
</pre>
<p>Serve the file <i>disk.img</i>, but do not advertise fast zero support to the client even if the plugin supports it:</p>

<pre> nbdkit --filter=nozero file zero-mode=plugin fast-zero-mode=none disk.img
</pre> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-nozero-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-nozero-filter&quot; first appeared in nbdkit 1.4.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-fua-filter</b>(1), <b>nbdkit-multi-conn-filter</b>(1), <b>nbdkit-nocache-filter</b>(1), <b>nbdkit-noparallel-filter</b>(1), <b>nbdkit-noextents-filter</b>(1).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
