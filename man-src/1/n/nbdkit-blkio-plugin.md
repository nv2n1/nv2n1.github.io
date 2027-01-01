---
title: "nbdkit-blkio-plugin(1)"
name: "nbdkit-blkio-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-blkio-plugin/"
description: "nbdkit-blkio-plugin – libblkio plugin for NVMe, vhost-user, vDPA, VFIO"
---

<p>nbdkit-blkio-plugin – libblkio plugin for NVMe, vhost-user, vDPA, VFIO</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit blkio [driver=]DRIVER [path=FILENAME] [num-queues=N] ...</code></pre><h2>DESCRIPTION</h2>
<p>nbdkit-blkio-plugin is an <b>nbdkit</b>(1) plugin for using libblkio to access various disk sources used for high performance applications and virtualization. These include: NVMe, vhost-user, vDPA and VFIO.</p>
<p>The first parameter after the plugin name should be the libblkio driver. For example:</p>

<pre> nbdkit blkio virtio-blk-vhost-user path=vhost.sock
          │              │               │
        plugin         driver       other parameters
</pre> <h3>Driver: &quot;nvme-io_uring&quot;</h3>
<pre> nbdkit blkio nvme-io_uring path=/dev/ng0n1
</pre>
<p>Connect to an NVMe device, issuing commands through Linux io_uring (requires Linux ≥ 5.19).</p> <h3>Driver: &quot;virtio-blk-vfio-pci&quot;</h3>
<pre> nbdkit blkio virtio-blk-vfio-pci path=/sys/bus/pci/devices/0000:00:01.0
</pre>
<p>Connect to a PCI device which implements virtio-blk using VFIO. The path is the path to the device's sysfs directory (see <b><a href="/docs/linux/man/8-lspci/">lspci</a></b>(8)).</p> <h3>Driver: &quot;virtio-blk-vhost-user&quot;</h3>
<pre> nbdkit blkio virtio-blk-vhost-user path=vhost.sock
</pre>
<p>Connect to a vhost-user block device, such as one exported by <b><a href="/docs/linux/man/1-qemu-storage-daemon/">qemu-storage-daemon</a></b>(1). The path is the vhost-user Unix domain socket. For example:</p>

<pre> qemu-storage-daemon \
    --blockdev driver=file,node-name=file,filename=disk.qcow2 \
    --blockdev driver=qcow2,node-name=qcow2,file=file \
    --export type=vhost-user-blk,id=export,addr.type=unix,addr.path=vhost.sock,node-name=qcow2,writable=on
</pre> <h3>Driver: &quot;virtio-blk-vhost-vdpa&quot;</h3>
<pre> nbdkit blkio virtio-blk-vhost-vdpa path=chardev
</pre>
<p>Connect to a vDPA device which might be implemented in software (eg. VDUSE) or hardware. The path is the vhost-vdpa character device.</p> <h3>Driver: &quot;io_uring&quot;</h3>
<pre> nbdkit blkio io_uring path=FILENAME
</pre>
<p>You can use this driver to access local files and block devices through the libblkio &quot;io_uring&quot; driver, but it is usually faster and easier to use <b>nbdkit-file-plugin</b>(1).</p> <h2>PARAMETERS</h2>
<dl> 
<dt>[<b>driver=</b>]DRIVER</dt> 
<dd>The name of the libblkio driver to use. <p>This parameter is required.</p> <p>&quot;driver=&quot; prefix may be omitted in most cases. See &quot;Magic parameters&quot; in <b>nbdkit</b>(1).</p> </dd> 
<dt>PROPERTY<b>=</b>VALUE</dt> 
<dd>Properties such as &quot;path&quot;, &quot;num-entries&quot; etc are translated to libblkio properties. Consult the libblkio documentation for a complete list.</dd> 
<dt><b>get=</b>PROPERTY</dt> 
<dd>Get (print) the value of a property after connecting. The property is fetched and printed in nbdkit debug output, so you will need to use the <i>--verbose</i> flag. This is useful for debugging.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-blkio-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-blkio-plugin&quot; first appeared in nbdkit 1.34.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit-file-plugin</b>(1), <b><a href="/docs/linux/man/8-lspci/">lspci</a></b>(8), <b><a href="/docs/linux/man/1-qemu-storage-daemon/">qemu-storage-daemon</a></b>(1), https://libblkio.gitlab.io/libblkio, https://libblkio.gitlab.io/libblkio/blkio.html.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
