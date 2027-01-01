---
title: "nbdkit-memory-plugin(1)"
name: "nbdkit-memory-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-memory-plugin/"
description: "nbdkit-memory-plugin – nbdkit virtual memory (RAM disk) plugin"
---

<p>nbdkit-memory-plugin – nbdkit virtual memory (RAM disk) plugin</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit memory [size=]SIZE [allocator=sparse|malloc|zstd]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-memory-plugin&quot; is a plugin for <b>nbdkit</b>(1) which stores a single disk image in virtual memory, and discards it when nbdkit exits. This plugin can be used for testing or where you don't care about the final content of the disk image.</p>
<p>All nbdkit clients will see the same disk content, initially all zeroes.</p>
<p>By default the disk image is stored in memory using a sparse array. The allocated parts of the disk image cannot be larger than physical RAM plus swap, less whatever is being used by the rest of the system. Other allocators are available, see &quot;ALLOCATORS&quot; below. All allocators store the image in memory. If you want to allocate more space than this use <b>nbdkit-file-plugin</b>(1) backed by a temporary file instead.</p>
<p>Using the sparse allocator the virtual size can be as large as you like, up to the maximum supported by nbdkit (2⁶³-1 bytes). This limit is tested when nbdkit is compiled, and it should work on all platforms and architectures supported by nbdkit.</p> <h2>EXAMPLES</h2>
<p>Create a one gigabyte sparse RAM disk:</p>

<pre> nbdkit memory 1G
</pre>
<p>If you want to loop mount the above disk, see <b>nbdkit-loop</b>(1).</p>
<p>Create the largest possible RAM disk:</p>

<pre> nbdkit memory $(( 2**63 - 1 ))
</pre> <h2>PARAMETERS</h2>
<dl> 
<dt>[<b>size=</b>]SIZE</dt> 
<dd>Specify the virtual size of the disk image. <p>This parameter is required.</p> <p>&quot;size=&quot; prefix may be omitted in most cases. See &quot;Magic parameters&quot; in <b>nbdkit</b>(1).</p> </dd> 
<dt><b>allocator=sparse</b></dt> 
 
<dt><b>allocator=malloc</b>[,<b>mlock=true</b>]</dt> 
 
<dt><b>allocator=zstd</b></dt> 
<dd>(nbdkit ≥ 1.22) <p>Select the backend allocation strategy. See &quot;ALLOCATORS&quot; below. The default is sparse.</p> </dd>
</dl> <h2>NOTES</h2> <h3>Preloading small amounts of data</h3>
<p>If you want an in-memory disk image preinitialized with a small amount of data specified on the command line, look at <b>nbdkit-data-plugin</b>(1) instead. Note by &quot;small&quot; this does not mean that the virtual disk image must be small, but that the amount of data initially stored sparsely is small enough to specify on the command line.</p> <h3>Preloading large amounts of data</h3>
<p>If you want to preload a large amount of data (eg. a disk image) into the memory plugin, use <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1) or <b>nbdcopy</b>(1):</p>

<pre> $ rm -f pid
 $ nbdkit -P pid memory 10G
</pre>
<p>Wait for nbdkit to become ready to accept connections:</p>

<pre> $ while [ ! -f pid ]; do sleep 1; done
</pre>
<p>Preload Fedora disk image using qemu-img:</p>

<pre> $ virt-builder fedora-28 --size=10G
 $ qemu-img convert -p -n fedora-28.img nbd:localhost:10809
</pre>
<p>If you have libnbd ≥ 1.4, you can use <b>nbdcopy</b>(1) as an alternative:</p>

<pre> $ nbdcopy -p fedora-28.img nbd://localhost
</pre> <h2>ALLOCATORS</h2>
<p>Since nbdkit ≥ 1.22 several allocation strategies are available using the &quot;allocator&quot; parameter.</p>
<dl> 
<dt><b>allocator=sparse</b></dt> 
<dd>The disk image is stored in memory using a sparse array. The sparse array uses a simple two level page table with a fixed page size. The allocated parts of the disk image cannot be larger than physical RAM plus swap, less whatever is being used by the rest of the system. The aim of the sparse array implementation is to support extremely large images for testing, although it won't necessarily be efficient for that use case. However it should also be reasonably efficient for normal disk sizes. <p>The virtual size of the disk can be as large as you like, up to the maximum supported by nbdkit (2⁶³-1 bytes).</p> <p>This is the default, and was the only allocator available before nbdkit 1.22.</p> </dd> 
<dt><b>allocator=malloc</b></dt> 
 
<dt><b>allocator=malloc,mlock=true</b></dt> 
<dd>The disk image is stored directly in memory allocated using <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) on the heap. No sparseness is possible: you must have enough memory for the whole disk. Very large virtual sizes will usually fail. However this can be faster because the implementation is simpler and the locking strategy allows more concurrency. <p>If &quot;mlock=true&quot; is added then additionally the array is locked into RAM using <b><a href="/docs/linux/man/2-mlock/">mlock</a></b>(2) (so it should never be swapped out). This usually requires you to adjust the <b><a href="/docs/linux/man/1-ulimit/">ulimit</a></b>(1) associated with the process and on some operating systems may require you to run nbdkit as root. (See also the <b>nbdkit</b>(1) <i>--swap</i> option).</p> <p>The &quot;mlock=true&quot; feature is only supported on some platforms. Use &quot;nbdkit memory --dump-plugin&quot; and check that the output contains &quot;mlock=yes&quot;.</p> </dd> 
<dt><b>allocator=zstd</b></dt> 
<dd>The disk image is stored in a sparse array where each page is compressed using zstd compression. Assuming a typical 2:1 compression ratio, this allows you to store twice as much real data as &quot;allocator=sparse&quot;, with the trade-off that the plugin is slightly slower because it has to compress and decompress each page. Aside from compression, the implementation of this allocator is similar to &quot;allocator=sparse&quot;, so in other respects (such as supporting huge virtual disk sizes) it is the same. <p>This allocator is only supported if nbdkit was compiled with zstd support. Use &quot;nbdkit memory --dump-plugin&quot; and check that the output contains &quot;zstd=yes&quot;.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-memory-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-memory-plugin&quot; first appeared in nbdkit 1.2.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-loop</b>(1), <b>nbdkit-data-plugin</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-info-plugin</b>(1), <b>nbdkit-tmpdisk-plugin</b>(1), <b><a href="/docs/linux/man/2-mlock/">mlock</a></b>(2), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1), <b>nbdcopy</b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
