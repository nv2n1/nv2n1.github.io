---
title: "nbdkit-fua-filter(1)"
name: "nbdkit-fua-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-fua-filter/"
description: "nbdkit-fua-filter – modify nbdkit flush and Forced Unit Access (FUA)"
---

<p>nbdkit-fua-filter – modify nbdkit flush and Forced Unit Access (FUA)</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=fua plugin [fua-mode=MODE] [flush-on-close=true]
                            [plugin-args...]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-fua-filter&quot; is a filter that intentionally modifies handling of the “Forced Unit Access” (FUA) flag across the NBD protocol.</p>
<p>This filter can be used to disable FUA and flush requests for speed (although this is unsafe). Also it can be used to test client or server fallbacks, and for evaluating timing differences between proper use of FUA compared to a full flush. Also it can be used to force a flush when the client closes the connection.</p>
<p>Note that by default, the NBD protocol does not guarantee that the use of FUA from one connection will be visible from another connection unless the server advertised NBD_FLAG_MULTI_CONN. You may wish to combine this filter with <b>nbdkit-multi-conn-filter</b>(1) if you plan on making multiple connections to the plugin.</p> <h2>PARAMETERS</h2>
<p>The &quot;fua-mode&quot; parameter is optional and controls which mode the filter will use.</p>
<dl> 
<dt><b>fua-mode=discard</b></dt> 
 
<dt><b>fuamode=discard</b></dt> 
<dd>(nbdkit ≥ 1.22) <p>The filter will discard FUA and flush requests.</p> <p><b>This mode is unsafe</b>: If the NBD disk contains a filesystem then you will likely lose data in the event of a crash. It should only be used for ephemeral data which you can easily recreate, such as caches, builds, test data, etc.</p> </dd> 
<dt><b>fua-mode=pass</b></dt> 
 
<dt><b>fuamode=pass</b></dt> 
<dd>(nbdkit ≥ 1.22) <p>Pass through FUA and flush requests unchanged. Turns the filter into a no-op.</p> </dd> 
<dt><b>fua-mode=none</b></dt> 
 
<dt><b>fuamode=none</b></dt> 
<dd>FUA support is not advertised to the client. Clients will not be able to issue FUA write requests, but can send flush commands if the plugin supports it. <p>This is the default if the &quot;fua-mode&quot; parameter is not specified.</p> </dd> 
<dt><b>fua-mode=emulate</b></dt> 
 
<dt><b>fuamode=emulate</b></dt> 
<dd>The filter will emulate FUA support using the plugin’s &quot;.flush&quot; callback, regardless of whether the plugin itself supports more efficient FUA. It refuses to load if the plugin does not support flush.</dd> 
<dt><b>fua-mode=native</b></dt> 
 
<dt><b>fuamode=native</b></dt> 
<dd>The filter will advertise native FUA support to the client and earlier filters in the chain. This is useful for comparing optimizations of FUA handling when splitting large requests into sub-requests. It refuses to load if the plugin’s &quot;.can_fua&quot; callback returns &quot;NBDKIT_FUA_NONE&quot;.</dd> 
<dt><b>fua-mode=force</b></dt> 
 
<dt><b>fuamode=force</b></dt> 
<dd>The filter will request FUA on all write transactions, even when the client did not request it (“write-through” mode). In turn client flush requests become no-ops. It refuses to load if the plugin’s &quot;.can_fua&quot; callback returns &quot;NBDKIT_FUA_NONE&quot;.</dd> 
<dt><b>flush-on-close=true</b></dt> 
<dd>(nbdkit ≥ 1.44) <p>If set, call &quot;.flush&quot; on the underlying plugin when the client closes any NBD connection. This can be used for misbehaving clients that do not properly issue flush commands. If the plugin does not support flush then the filter will refuse to start.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<ul> <li>Serve the file <i>disk.img</i> discarding all FUA and flush requests. This can greatly improve performance, but you will likely lose data if there is a crash, so it is not safe.  <pre> nbdkit --filter=fua file disk.img fua-mode=discard
    </pre> </li> <li>Serve the file <i>disk.img</i>, but force the client to submit explicit flush requests instead of using &quot;NBD_CMD_FLAG_FUA&quot;:  <pre> nbdkit --filter=fua file disk.img
    </pre> </li> <li>Serve a file, flushing data to disk when the NBD client closes the connection. Note use of &quot;fua-mode=pass&quot; to stop the filter from changing the behaviour of normal FUA requests:  <pre> nbdkit --filter=fua file disk.img fua-mode=pass flush-on-close=true
    </pre> </li> <li>Observe that the blocksize filter optimizes its handling of the FUA flag based on whether it knows nbdkit will be emulating FUA with a flush, by comparing the log filter output on top of different fua filter modes:  <pre> nbdkit --filter=blocksize --filter=log --filter=fua file disk.img \
   maxlen=4k logfile=fua_emulated fua-mode=emulate
 nbdkit --filter=blocksize --filter=log --filter=fua file disk.img \
   maxlen=4k logfile=fua_native fua-mode=native
    </pre> </li> <li>Serve the file <i>disk.img</i> in write-through mode, where all writes from the client are immediately flushed to disk as if the client had always requested FUA:  <pre> nbdkit --filter=fua file disk.img fua-mode=force
    </pre> </li>
</ul> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-fua-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-fua-filter&quot; first appeared in nbdkit 1.4.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-blocksize-filter</b>(1), <b>nbdkit-log-filter</b>(1), <b>nbdkit-multi-conn-filter</b>(1), <b>nbdkit-nocache-filter</b>(1), <b>nbdkit-noextents-filter</b>(1), <b>nbdkit-noparallel-filter</b>(1), <b>nbdkit-nozero-filter</b>(1).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
