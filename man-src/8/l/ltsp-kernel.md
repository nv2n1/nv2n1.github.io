---
title: "ltsp-kernel(8)"
name: "ltsp-kernel"
section: "8"
letter: "l"
url: "/docs/linux/man/8-ltsp-kernel/"
description: "ltsp kernel – copy the kernel and initrd from an image to TFTP"
---

<p><b>ltsp kernel</b> - copy the kernel and initrd from an image to TFTP</p>
 <h2>SYNOPSIS</h2>
<pre><code>ltsp [ltsp-options] kernel [-k kernel-initrd] [image] ...</code></pre><h2>DESCRIPTION</h2>
<p>Copy vmlinuz and initrd.img from an image or chroot to TFTP. If <i>image</i> is unspecified, process all of them. For simplicity, only chroot directories and raw images are supported, either full filesystems (squashfs, ext4) or full disks (flat VMs). They may be sparse to preserve space. Don't use a separate /boot nor LVM in disk images. The targets will always be named vmlinuz and initrd.img to simplify ltsp.ipxe.</p>
 <h2>OPTIONS</h2>
<p>See the <b>ltsp(8)</b> man page for <i>ltsp-options</i>.</p>
<dl> 
<dt><b>-k</b>, <b>--kernel-initrd</b>=<i>glob-regex</i></dt> 
<dd>Specify a kernel glob and an initrd regex to locate them inside the <i>image</i>; try to autodetect if undefined. See the EXAMPLES section below.  </dd>
</dl> <h2>DIRECT IMAGES</h2>
<p>This section is for advanced LTSP sysadmins. Let's suppose that you want to test if your users would prefer Xubuntu to your existing Ubuntu MATE. First, move and rename your Xubuntu CD to this location, without using symlinks, and then update kernels and ipxe:</p>

<pre>mv xubuntu-18.04-desktop-amd64.iso /srv/ltsp/images/xubuntu-18.04.img
ltsp kernel xubuntu-18.04
ltsp ipxe
</pre>

<p>If you reboot your clients, they'll now have the option to boot with the Xubuntu live CD in LTSP mode! This is like booting with the live CD, except that all the users and their homes are available! So the users can normally login and work for days or weeks in the new environment, before you decide that they like Xubuntu and that you want to move from using the live CD to maintaining a Xubuntu image using a virtual machine.</p>

<p>You can also do this with virtual machine images! For example:</p>

<pre>mv ~/VirtualBox\ VMs/debian/debian-flat.vmdk /srv/ltsp/images/debian-vm.img
ln -rs /srv/ltsp/images/debian-vm.img ~/VirtualBox\ VMs/debian/debian-flat.vmdk
ltsp kernel debian-vm
ltsp ipxe
</pre>

<p>These commands move your &quot;debian&quot; VM to the LTSP images directory, symlink it back to where VirtualBox expects it, and update the kernels and ipxe. After these, you'll be able to boot directly from the &quot;debian-vm&quot; iPXE menu item without having to run <b>ltsp image</b>! It's the fastest way to test image changes without waiting 10 minutes for <b>ltsp image</b> each time.</p>

<p>Some advanced users may think of using the opposite symlink instead:</p>

<pre>ln -rs ~/VirtualBox\ VMs/debian/debian-flat.vmdk /srv/ltsp/images/debian-vm.img
</pre>

<p>Unfortunately NFS doesn't follow symlinks outside of the exported directories, so the clients wouldn't be able to boot in this case. Advanced users may use bind mounts though, e.g.:</p>

<pre>mount --bind ~/VirtualBox\ VMs/debian/debian-flat.vmdk /srv/ltsp/images/debian-vm.img
</pre>
 <h2>EXAMPLES</h2>
<p>Typical use:</p>

<pre>ltsp kernel x86_64
</pre>

<p>Passing a glob to locate the kernel and a regex to locate the initrd in a Debian live CD:</p>

<pre>ltsp kernel --kernel-initrd=&quot;live/vmlinuz-* s|vmlinuz|initrd.img|&quot;
</pre>
 <h2>COPYRIGHT</h2>
<p>Copyright 2019-2022 the LTSP team, see AUTHORS.</p>
 <h2>SEE ALSO</h2>
<p><b>ltsp</b>(8), <b>ltsp.conf</b>(5), <b>ltsp-dnsmasq</b>(8), <b>ltsp-image</b>(8), <b>ltsp-info</b>(8), <b>ltsp-initrd</b>(8), <b>ltsp-ipxe</b>(8), , <b>ltsp-nfs</b>(8), <b>ltsp-remoteapps</b>(8)</p>

<p>Online documentation is available on https://ltsp.org</p>
