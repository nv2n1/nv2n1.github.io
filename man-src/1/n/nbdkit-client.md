---
title: "nbdkit-client(1)"
name: "nbdkit-client"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-client/"
description: "nbdkit-client – how to mount NBD filesystems on a client machine"
---

<p>nbdkit-client – how to mount NBD filesystems on a client machine</p> <h2>DESCRIPTION</h2>
<p>For NBD exports that contain filesystems there are several approaches to mounting them on a physical machine.</p>
<p>For virtual machines, see the section &quot;ATTACHING NBD DEVICES TO A VIRTUAL MACHINE&quot; at the end.</p> <h3>Easy mounting at boot time</h3>
<p>For simple setups the following method is the easiest way to get an NBD filesystem to mount at boot. Create or edit <i>/etc/rc.local</i> or <i>/etc/rc.d/rc.local</i>:</p>

<pre> #!/bin/sh -
 nm-online
 modprobe nbd
 nbd-client server /dev/nbd0
 mount /dev/nbd0 /mnt
</pre> <h3>Mounting using systemd mount points</h3>
<p>You can use systemd mount points to mount NBD filesystems at boot and/or on demand.</p>
<p>Set up an <b><a href="/docs/linux/man/5-nbdtab/">nbdtab</a></b>(5) mapping. If <i>/etc/nbdtab</i> doesn't exist, then create it first. Add this line:</p>

<pre> nbd0 server / bs=512,persist
</pre>
<p>As a workaround for https://github.com/NetworkBlockDevice/nbd/issues/91 you must currently modify the <i>nbd@.service</i> file:</p>

<pre> # cp /usr/lib/systemd/system/nbd@.service /etc/systemd/system/
 # vi /etc/systemd/system/nbd@.service
</pre>
<p>and edit or create these settings in the &quot;[Service]&quot; section:</p>

<pre> [Service]
 Type=oneshot
 RemainAfterExit=yes
 ExecStart=/usr/sbin/nbd-client %i
 ExecStop=/usr/sbin/nbd-client -d /dev/%i
</pre>
<p>Finally create a systemd mount file called <i>/etc/systemd/system/mnt.mount</i>:</p>

<pre> [Unit]
 Requires=nbd@nbd0.service
 [Mount]
 What=/dev/nbd0
 Where=/mnt
 Type=ext4
</pre>
<p>You can either reboot now or do:</p>

<pre> # systemctl start mnt.mount
</pre>
<p>Other systemd services which need this mount point can depend on this mount unit.</p> <h2>LOADING THE LINUX KERNEL MODULE</h2>
<p>The native Linux NBD client is a kernel module called &quot;nbd.ko&quot;. It is not always loaded on demand. To ensure it is loaded you may need to do:</p>

<pre> # echo nbd &gt; /etc/modules-load.d/nbd.conf
</pre>
<p>This will not take effect until you reboot, so to load it right away do:</p>

<pre> # modprobe nbd
</pre> <h3>RHEL and nbd.ko</h3>
<p>Red Hat Enterprise Linux 8 enabled the &quot;nbd.ko&quot; Linux kernel module but only for Unix domain sockets (ie. local connections). This means you cannot connect to an NBD server over a TCP network. This also affects Linux distributions derived from RHEL like CentOS, Alma and others.</p>
<p>This does not affect use of nbdkit as an NBD server, only the Linux kernel as an NBD client. Userspace Linux clients such as <b>libnbd</b>(3) tools will work.</p> <h2>ATTACHING NBD DEVICES TO A VIRTUAL MACHINE</h2>
<p>Notice in these cases that the virtual machine does not use the NBD protocol directly. Instead, the virtual machine sees a local disk. Thus there is no need to enable an NBD client or kernel module inside the virtual machine. Behind the scenes the hypervisor (eg. Qemu) converts the local disk into an NBD connection.</p> <h3>Using libvirt XML</h3>
<p>Use the <b><a href="/docs/linux/man/1-virsh/">virsh</a></b>(1) &quot;edit&quot; subcommand to modify the libvirt XML of a virtual machine:</p>

<pre> # virsh edit guest-name
</pre>
<p>The &lt;disk&gt; element should be placed in the &lt;devices&gt; section of the XML, after any other &lt;disk&gt; elements. For more information about libvirt XML see https://libvirt.org/formatdomain.html</p>
<p>For NBD devices served over a Unix domain socket (nbdkit <i>-U</i> option) add:</p>

<pre> &lt;disk device=&quot;disk&quot; type=&quot;network&quot;&gt;
   &lt;source protocol=&quot;nbd&quot;&gt;
     &lt;host transport=&quot;unix&quot; socket=&quot;/path/to/unix.sock&quot;/&gt;
   &lt;/source&gt;
   &lt;target dev=&quot;vdb&quot; bus=&quot;virtio&quot;/&gt;
   &lt;driver name=&quot;qemu&quot; type=&quot;raw&quot;/&gt;
 &lt;/disk&gt;
</pre>
<p>If using a TCP socket (nbdkit <i>-p</i> option):</p>

<pre> &lt;disk device=&quot;disk&quot; type=&quot;network&quot;&gt;
   &lt;source protocol=&quot;nbd&quot;&gt;
     &lt;host name=&quot;localhost&quot; port=&quot;10809&quot;/&gt;
   &lt;/source&gt;
   &lt;target dev=&quot;vdb&quot; bus=&quot;virtio&quot;/&gt;
   &lt;driver name=&quot;qemu&quot; type=&quot;raw&quot;/&gt;
 &lt;/disk&gt;
</pre> <h3>Using qemu directly</h3>
<p>Qemu can open NBD URIs. To get nbdkit to show the URI it is serving use the <i>--print-uri</i> option.</p>
<p>For example:</p>

<pre> $ nbdkit -f -U - --print-uri memory 1G
 nbd+unix://?socket=/tmp/nbdkitTV6kS8/socket
 Shell-quoted URI: &quot;nbd+unix://?socket=/tmp/nbdkitTV6kS8/socket&quot;
 Command to query the NBD endpoint:
   nbdinfo &quot;nbd+unix://?socket=/tmp/nbdkitTV6kS8/socket&quot;
 $ qemu-system-x86_64 [...] \
     -drive file=&quot;nbd+unix://?socket=/tmp/nbdkitTV6kS8/socket&quot;,format=raw,if=virtio
</pre> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-loop</b>(1), <b>nbdkit-service</b>(1), <b><a href="/docs/linux/man/8-nbd-client/">nbd-client</a></b>(8), <b><a href="/docs/linux/man/5-nbdtab/">nbdtab</a></b>(5), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/5-systemd-mount/">systemd.mount</a></b>(5), <b><a href="/docs/linux/man/1-virsh/">virsh</a></b>(1), https://libvirt.org/formatdomain.html.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
