---
title: "nbdkit-loop(1)"
name: "nbdkit-loop"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-loop/"
description: "nbdkit-loop – use nbdkit with the Linux kernel client to create loop devices and loop mounts"
---

<p>nbdkit-loop – use nbdkit with the Linux kernel client to create loop devices and loop mounts</p> <h2>DESCRIPTION</h2>
<p>nbdkit (server) can be used with the Linux kernel nbd (client) in a loop mode allowing any of the plugins supported by nbdkit to be turned into Linux block devices.</p>
<p>In addition to <b>nbdkit</b>(1) itself, the main commands you will use are:</p>
<dl> 
<dt>nbd-client localhost /dev/nbd0</dt> 
<dd>Attaches a locally running nbdkit instance to the kernel device <i>/dev/nbd0</i>.</dd> 
<dt>nbd-client -unix /tmp/socket /dev/nbd0</dt> 
<dd>Alternative method using a Unix domain socket instead of a public TCP/IP socket. Use &quot;nbdkit -U /tmp/socket&quot; to serve.</dd> 
<dt>nbd-client -d /dev/nbd0</dt> 
<dd>Detaches <i>/dev/nbd0</i>.</dd> 
<dt>nbd-client -c /dev/nbd0</dt> 
<dd>Queries whether <i>/dev/nbd0</i> is attached or not.</dd> 
<dt>modprobe nbd</dt> 
<dd>You may be need to run this command once to load the nbd client kernel module.</dd>
</dl>
<p>The <b><a href="/docs/linux/man/8-nbd-client/">nbd-client</a></b>(8) and <b><a href="/docs/linux/man/8-modprobe/">modprobe</a></b>(8) commands must be run as root.</p> <h3>Warning: Do not loop mount untrusted filesystems</h3>
<p>Untrusted filesystems and untrusted disk images should not be loop mounted because they could contain exploits that attack your host kernel. Use the tools from <b>libguestfs</b>(3) instead since it safely isolates untrusted filesystems from the host.</p> <h3>Loop mount a filesystem from a compressed file</h3>
<p>If you have a filesystem or disk image in xz-compressed format then you can use <b>nbdkit-xz-filter</b>(1) and <b>nbdkit-file-plugin</b>(1) to loop mount it as follows:</p>

<pre> nbdkit --filter=xz file disk.xz
 nbd-client localhost /dev/nbd0
 mount /dev/nbd0p1 /mnt
</pre> <h3>Loop mount a filesystem from a web server</h3>
<p>You can use <b>nbdkit-curl-plugin</b>(1) to loop mount a filesystem from a disk image on a web server:</p>

<pre> nbdkit [--filter=xz] curl https://example.com/disk.img
 nbd-client localhost /dev/nbd0
 mount /dev/nbd0p1 /mnt
</pre>
<p>Use <i>--filter=xz</i> if the remote image is XZ-compressed.</p> <h3>Create a giant btrfs filesystem</h3>
<p>nbdkit is useful for testing the limits of Linux filesystems. Using <b>nbdkit-memory-plugin</b>(1) you can create virtual disks stored in RAM with a virtual size up to 2⁶³-1 bytes, and then create filesystems on these:</p>

<pre> nbdkit memory $(( 2**63 - 1 ))
 nbd-client localhost /dev/nbd0
</pre>
<p>Partition the device using GPT, creating a single partition with all default settings:</p>

<pre> gdisk /dev/nbd0
</pre>
<p>Make a btrfs filesystem on the disk and mount it:</p>

<pre> mkfs.btrfs -K /dev/nbd0p1
 mount /dev/nbd0p1 /mnt
</pre> <h3>Inject errors into Linux devices</h3>
<p>Using <b>nbdkit-error-filter</b>(1) you can see how Linux devices react to errors:</p>

<pre> nbdkit --filter=error \
        memory 64M \
        error-rate=100% error-file=/tmp/inject
 nbd-client localhost /dev/nbd0
 mkfs -t ext4 /dev/nbd0
 mount /dev/nbd0 /mnt
</pre>
<p>Inject errors by touching <i>/tmp/inject</i>, and stop injecting errors by removing this file.</p> <h3>Write Linux block devices in shell script</h3>
<p>Using <b>nbdkit-sh-plugin</b>(3) you can write custom Linux block devices in shell script for testing. For example the following shell script creates a disk which contains a bad sector:</p>

<pre> #!/bin/bash -
 case &quot;$1&quot; in
     thread_model) echo parallel ;;
     get_size) echo 64M ;;
     pread)
         if [ $4 -le 100000 ] &amp;&amp; [ $(( $4+$3 )) -gt 100000 ]; then
             echo EIO Bad block &gt;&amp;2
             exit 1
         else
             dd if=/dev/zero count=$3 iflag=count_bytes
         fi ;;
     *) exit 2 ;;
 esac
</pre>
<p>Create a loop from this shell script using:</p>

<pre> nbdkit sh ./bad-sector.sh
 nbd-client localhost /dev/nbd0
</pre>
<p>You can then try running tests such as:</p>

<pre> badblocks /dev/nbd0
</pre> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-client</b>(1), <b>nbdkit-plugin</b>(3), <b><a href="/docs/linux/man/4-loop/">loop</a></b>(4), <b><a href="/docs/linux/man/8-losetup/">losetup</a></b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), <b>nbdfuse</b>(1), <b><a href="/docs/linux/man/8-nbd-client/">nbd-client</a></b>(8), <b><a href="/docs/linux/man/8-modprobe/">modprobe</a></b>(8), <b>libguestfs</b>(3), http://libguestfs.org.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
