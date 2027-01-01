---
title: "nbdkit-cow-filter(1)"
name: "nbdkit-cow-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-cow-filter/"
description: "nbdkit-cow-filter – nbdkit copy-on-write (COW) filter"
---

<p>nbdkit-cow-filter – nbdkit copy-on-write (COW) filter</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=cow plugin [plugin-args...]
                            [cow-block-size=N]
                            [cow-on-cache=false|true]
                            [cow-on-read=false|true|/PATH]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-cow-filter&quot; is a filter that makes a temporary writable copy on top of a plugin. It can also be used to enable writes for plugins which are read-only.</p>
<p>The underlying plugin is opened read-only. This filter does not pass any writes or write-like operations (like trim and zero) through to the underlying plugin.</p>
<p><b>Note that anything written is thrown away as soon as nbdkit exits.</b> If you want to save changes, either copy out the whole disk using a tool like <b>nbdcopy</b>(1), or use the method described in &quot;NOTES&quot; below to create a diff.</p>
<p>Since nbdkit 1.44, this filter is safe to use with plugins that serve multiple exports (such as <b>nbdkit-file-plugin</b>(1) with the &quot;dir&quot; parameter). A separate copy-on-write overlay is created for each export. For earlier versions this did not work correctly.</p>
<p>Limitations of the filter include:</p>
<ul> <li>The underlying file/device must not be resized.</li> <li>The underlying plugin must behave “normally”, meaning that it must serve the same data to each client, for each export.</li>
</ul> <h2>PARAMETERS</h2>
<dl> 
<dt><b>cow-block-size=</b>N</dt> 
<dd>Set the block size used by the filter. This has to be a power of two and the minimum block size is 4K. The maximum block size depends on the plugin, but a block size larger than a few megabytes is not usually a good idea. <p>The default is 64K.</p> </dd> 
<dt><b>cow-on-cache=false</b></dt> 
<dd>Do not save data from cache (prefetch) requests in the overlay. This leaves the overlay as small as possible. This is the default.</dd> 
<dt><b>cow-on-cache=true</b></dt> 
<dd>When the client issues a cache (prefetch) request, preemptively save the data from the plugin into the overlay.</dd> 
<dt><b>cow-on-read=false</b></dt> 
<dd>Do not save data from read requests in the overlay. This leaves the overlay as small as possible. This is the default.</dd> 
<dt><b>cow-on-read=true</b></dt> 
<dd>When the client issues a read request, copy the data into the overlay so that the same data can be served more quickly later.</dd> 
<dt><b>cow-on-read=/PATH</b></dt> 
<dd>When <i>/PATH</i> (which must be an absolute path) exists, this behaves like &quot;cow-on-read=true&quot;, and when it does not exist like &quot;cow-on-read=false&quot;. This allows you to control the &quot;cow-on-read&quot; behaviour while nbdkit is running.</dd>
</dl> <h2>EXAMPLES</h2> <h3>nbdkit --filter=cow file disk.img</h3>
<p>Serve the file <i>disk.img</i>, allowing writes, but do not save any changes into the file.</p> <h3>nbdkit --filter=cow --filter=xz file disk.xz cow-on-read=true</h3>
<p><b>nbdkit-xz-filter</b>(1) only supports read access, but you can provide temporary write access by using the command above. Because xz decompression is slow, using &quot;cow-on-read=true&quot; causes reads to be cached as well as writes, improving performance at the expense of using more temporary space. Note that writes are thrown away when nbdkit exits and do not get saved into the file.</p> <h2>NOTES</h2> <h3>Creating a diff with qemu-img</h3>
<p>Although nbdkit-cow-filter itself cannot save the differences, it is possible to do this using an obscure feature of <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1). <b>nbdkit must remain continuously running during the whole operation,</b> <b>otherwise all changes will be lost</b>.</p>
<p>Run nbdkit:</p>

<pre> nbdkit --filter=cow file disk.img
</pre>
<p>and then connect with a client and make whatever changes you need. At the end, disconnect the client.</p>
<p>Run these &quot;qemu-img&quot; commands to construct a qcow2 file containing the differences:</p>

<pre> qemu-img create -F raw -b nbd:localhost -f qcow2 diff.qcow2
 qemu-img rebase -F raw -b disk.img -f qcow2 diff.qcow2
</pre>
<p><i>diff.qcow2</i> now contains the differences between the base (<i>disk.img</i>) and the changes stored in nbdkit-cow-filter. &quot;nbdkit&quot; can now be killed.</p> <h3>Compared to nbd-server -c option</h3>
<p>All connections to the nbdkit instance see the same view of the disk. This is different from <b><a href="/docs/linux/man/1-nbd-server/">nbd-server</a></b>(1) <i>-c</i> option where each connection sees its own copy-on-write overlay and simply disconnecting the client throws that away. It also allows us to create diffs as above.</p> <h3>Client authentication is advisable</h3>
<p>When using this filter it is advisable to authenticate, filter, or use socket permissions, so only trusted clients can connect (see <b>nbdkit-tls</b>(1), <b>nbdkit-ip-filter</b>(1)). Clients could abuse this filter to allocate fairly arbitrary amounts of storage and RAM.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;TMPDIR&quot;</dt> 
<dd>The copy-on-write changes are stored in a temporary file located in <i>/var/tmp</i> by default. You can override this location by setting the &quot;TMPDIR&quot; environment variable before starting nbdkit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-cow-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-cow-filter&quot; first appeared in nbdkit 1.2.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-cache-filter</b>(1), <b>nbdkit-xz-filter</b>(1), <b>nbdkit-filter</b>(3), <b>nbdcopy</b>(1), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
