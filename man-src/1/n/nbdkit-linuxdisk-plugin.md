---
title: "nbdkit-linuxdisk-plugin(1)"
name: "nbdkit-linuxdisk-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-linuxdisk-plugin/"
description: "nbdkit-linuxdisk-plugin – create virtual Linux disk from directory"
---

<p>nbdkit-linuxdisk-plugin – create virtual Linux disk from directory</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit linuxdisk [dir=]DIRECTORY
                  [label=LABEL] [type=ext2|ext3|ext4]
                  [size=[+]SIZE]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-linuxdisk-plugin&quot; is a plugin for <b>nbdkit</b>(1) which creates an ext2-, ext3- or ext4-formatted disk image from a directory on the fly. The files in the specified directory (and subdirectories) appear in the virtual disk, which is served read-only over the NBD protocol.</p>
<p>The virtual disk is partitioned with a single GPT partition containing the filesystem.</p>
<p>The virtual disk can be used as a Linux root (or other) filesystem. Most features of Linux filesystems are supported, such as hard links, symbolic links, block special devices etc.</p>
<p>To create a FAT-formatted virtual floppy disk, see <b>nbdkit-floppy-plugin</b>(1). To create a CD/ISO, see <b>nbdkit-iso-plugin</b>(1). To create an empty filesystem for each client that connects (like a &quot;remote tmpfs&quot;) use <b>nbdkit-tmpdisk-plugin</b>(1).</p> <h2>EXAMPLES</h2>
<dl> 
<dt>nbdkit linuxdisk /path/to/directory label=ROOTFS</dt> 
<dd>Create a virtual disk, giving it a filesystem label. Note that clients will not be able to modify the filesystem, so it is safe to share it with multiple clients.</dd> 
<dt>nbdkit --filter=cow linuxdisk /path/to/directory</dt> 
<dd>Add a writable overlay (see <b>nbdkit-cow-filter</b>(1), allowing the disk to be written by the client. <b>Multiple clients must not be allowed</b> <b>to connect at the same time</b> (even if they all mount it read-only) as this will cause disk corruption.</dd> 
<dt>nbdkit --filter=cow linuxdisk /path/to/directory size=+1G</dt> 
<dd>The same but specifying that at least 1G of free space should be available in the filesystem (not including the space taken by the initial filesystem).</dd> 
<dt>nbdkit --filter=partition linuxdisk /path/to/directory partition=1</dt> 
<dd>Instead of serving a partitioned disk image, serve just the &quot;naked&quot; filesystem (ie. the first partition, see <b>nbdkit-partition-filter</b>(1)).</dd> 
<dt>nbdkit linuxdisk /path/to/directory --run 'nbdcopy &quot;$uri&quot; ext2fs.img'</dt> 
<dd>This serves nothing. Instead it turns a directory into a disk image, writing it to <i>ext2fs.img</i> (see <b>nbdkit-captive</b>(1)). The resulting image is a partitioned disk.</dd> 
<dt>Create a minimal virtual appliance</dt> 
<dd>This creates and boots a minimal <b><a href="/docs/linux/man/1-busybox/">busybox</a></b>(1)-based virtual appliance. This assumes that your kernel (<i>/boot/vmlinuz</i>) contains the ext2 or ext4 driver compiled in, but most Linux distro kernels have that.  <pre> mkdir -p root/{bin,dev,proc,sbin,sys,usr/bin,usr/sbin}
 sudo mknod root/dev/console c 5 1
 cp /sbin/busybox root/sbin/
 ln root/sbin/busybox root/sbin/init
 ln root/sbin/busybox root/bin/ls
 ln root/sbin/busybox root/bin/sh
 nbdkit linuxdisk root --run '
   qemu-kvm -display none -kernel /boot/vmlinuz -drive file=nbd:unix:$unixsocket,snapshot=on -append &quot;console=ttyS0 root=/dev/sda1 rw&quot; -serial stdio
 '
    </pre> <p>You can drop any extra files you need into the <i>root/</i> directory and they will be copied into the appliance before boot. After booting type these commands to complete the environmental setup:</p>  <pre> /sbin/busybox --install
 mount -t proc proc /proc
 mount -t sysfs sys /sys
    </pre> </dd>
</dl> <h2>PARAMETERS</h2>
<dl> 
<dt>[<b>dir=</b>]DIRECTORY</dt> 
<dd>Specify the directory containing files and subdirectories which will be added to the virtual disk. Files inside this directory will appear in the root directory of the virtual disk. <p>This parameter is required.</p> <p>&quot;dir=&quot; prefix may be omitted in most cases. See &quot;Magic parameters&quot; in <b>nbdkit</b>(1).</p> </dd> 
<dt><b>label=</b>LABEL</dt> 
<dd>The optional label for the filesystem.</dd> 
<dt><b>size=</b>SIZE</dt> 
 
<dt><b>size=+</b>SIZE</dt> 
<dd>The total (virtual) size of the filesystem. <p>If the &quot;size&quot; parameter is omitted the plugin will try to size the filesystem with just enough space to contain the files and directories that are initially loaded, and there will not be much extra space.</p> <p>Using &quot;size=SIZE&quot; specifies the required virtual size of the whole filesystem (including initial files and extra space). If this is set too small for the initial filesystem then the plugin will fail to start.</p> <p>Using &quot;size=+SIZE&quot; specifies the minimum free space required after the initial filesystem has been loaded. (The actual free space might be slightly larger).</p> </dd> 
<dt><b>type=ext2</b></dt> 
 
<dt><b>type=ext3</b></dt> 
 
<dt><b>type=ext4</b></dt> 
<dd>Select the filesystem type. The default is &quot;ext2&quot;.</dd>
</dl> <h2>NOTES</h2> <h3>Users and groups</h3>
<p>The original file UIDs and GIDs are recreated as far as possible. Note that UIDs/GIDs will likely map to different users and groups when read by a virtual machine or other NBD client machine.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;TMPDIR&quot;</dt> 
<dd>The filesystem image is stored in a temporary file located in <i>/var/tmp</i> by default. You can override this location by setting the &quot;TMPDIR&quot; environment variable before starting nbdkit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-linuxdisk-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-linuxdisk-plugin&quot; first appeared in nbdkit 1.12.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-mke2fs/">mke2fs</a></b>(8), <b>nbdkit</b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-captive</b>(1), <b>nbdkit-cow-filter</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-floppy-plugin</b>(1), <b>nbdkit-iso-plugin</b>(1), <b>nbdkit-partition-filter</b>(1), <b>nbdkit-partitioning-plugin</b>(1), <b>nbdkit-tmpdisk-plugin</b>(1),</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
