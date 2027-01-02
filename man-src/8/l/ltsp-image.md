---
title: "ltsp-image(8)"
name: "ltsp-image"
section: "8"
letter: "l"
url: "/docs/linux/man/8-ltsp-image/"
description: "ltsp image – generate a squashfs image from an image source"
---

<p><b>ltsp image</b> - generate a squashfs image from an image source</p>
 <h2>SYNOPSIS</h2>
<pre><code>ltsp [ltsp-options] image [-b backup] [-c cleanup] [-i ionice] [-k kernel-initrd] [-m mksquashfs-params] [-r revert] [image] ...</code></pre><h2>DESCRIPTION</h2>
<p>Compress a virtual machine image or chroot directory into a squashfs image, to be used as the network root filesystem of LTSP clients. It's used in similar fashion to live CDs, i.e. all clients will boot from this single read only image and then use SSHFS or NFS to mount /home/username from the server.</p>
 <h2>OPTIONS</h2>
<p>See the <b>ltsp(8)</b> man page for <i>ltsp-options</i>.</p>
<dl> 
<dt><b>-b</b>, <b>--backup</b>=<i>0|1</i></dt> 
<dd>Backup /srv/ltsp/images/<i>image</i>.img to <i>image</i>.img.old. Defaults to 1.  </dd> 
<dt><b>-c</b>, <b>--cleanup</b>=<i>0|1</i></dt> 
<dd>Create a writeable overlay on top of the image source and temporarily remove user accounts and sensitive data before calling mksquashfs. Defaults to 1.  </dd> 
<dt><b>-i</b>, <b>--ionice</b>=<i>cmdline</i></dt> 
<dd>Set a prefix command to run mksquashfs with a lower priority, or specify &quot;&quot; to disable it completely. Defaults to <b>nice ionice -c3</b>.  </dd> 
<dt><b>-k</b>, <b>--kernel-initrd</b>=<i>glob-regex</i></dt> 
<dd>Pass this parameter to the <b>ltsp kernel</b> call after the squashfs creation. See ltsp-kernel(8) for more information.  </dd> 
<dt><b>-m</b>, <b>--mksquashfs-params</b>=<i>&quot;params&quot;</i></dt> 
<dd>Pass <i>$params</i> to the mksquashfs call unquoted; so <i>params</i> shouldn't contain spaces. See <a href="/docs/linux/man/1-mksquashfs/">mksquashfs</a>(1) for more information.  </dd> 
<dt><b>-r</b>, <b>--revert</b>[=<i>0|1</i>]</dt> 
<dd>Move /srv/ltsp/images/<i>image</i>.img.old to <i>image</i>.img and call <b>ltsp kernel image</b>. Useful when the clients won't boot with the new image.  </dd>
</dl> <h2>IMAGE TYPES</h2>
<p>There are three &quot;image&quot; types in LTSP, in the following locations. The /srv/ltsp path can be configured using <b>ltsp --base-dir=</b>:</p>
<dl> 
<dt><b>/srv/ltsp/</b><i>img_name</i><b>.img</b><i></i></dt> 
<dd>Source images are placed directly under /srv/ltsp and usually are symlinks to virtual machine raw disk files. They're only used by <b>ltsp image</b>.  </dd> 
<dt><b>/srv/ltsp/</b><i>img_name</i><b></b><i></i></dt> 
<dd>Chroot directories can be used both as sources for <b>ltsp image</b> and as NFS root exports for the clients.  </dd> 
<dt><b>/srv/ltsp/images/</b><i>img_name</i><b>.img</b><i></i></dt> 
<dd>Exported images (usually squashfs) are placed under the images directory and the clients can netboot from them.  </dd>
</dl>
<p>Images can be specified as simple names like <b>ltsp image img_name</b>, in which case the aforementioned locations are searched, or as or full paths like <b>ltsp image ~/VMs/vm.img</b>.</p>

<p>The supported image types result in the following three methods to use LTSP. You may use either one of the methods or even all of them at the same time.</p>
 <h2>CHROOTLESS</h2>
<p>Chrootless LTSP, previously called &quot;ltsp-pnp&quot;, is the recommended way to maintain LTSP <b>if</b> its restrictions are acceptable. In this mode, the server operating system itself is exported into a squashfs file and used for netbooting all the clients. You, the sysadmin, would use the typical GUI tools to manage the server, like software centers or update managers. Then whenever necessary, you'd run:</p>

<pre>ltsp image /
</pre>

<p>This creates or updates /srv/ltsp/images/x86_64.img (the arch name comes from <b>uname -m</b>). Then, all the clients should be able to boot from x86_64.img and have a desktop environment identical to the server.</p>

<p>The big advantage of the chrootless mode is simplicity: there are no virtual machines or chroots involved. You'd maintain the server like any &quot;home desktop PC&quot;, and have all clients be exact replicas, which is as simple as it gets.</p>

<p>The disadvantages are that the clients need to have the same architecture as the server (e.g. all x86_64), and that the server can't be a &quot;full blown server&quot; with LDAP and Apache and a lot of other services, without taking care to disable those services on the clients with the MASK_SYSTEM_SERVICES parameter of ltsp.conf. Note that MASK_SYSTEM_SERVICES already includes Apache and MySQL and a few other popular services that we don't want in LTSP clients, so it's not a problem if you install Apache on the LTSP server.</p>

<p>If for some reason you prefer a different name to <b>uname -m</b>, you may create a symlink:</p>

<pre>ln -s / ~/amd64
</pre>

<p>...and run <b>ltsp image ~/amd64</b> instead.</p>
 <h2>VM IMAGES</h2>
<p>If the chrootless case doesn't fit you, you may use VirtualBox, virt-manager, KVM, VMWare and similar tools to maintain one or more template images for the clients. As an example, let's suppose you create a VM in VirtualBox and call it &quot;debian&quot;. At the disk creation dialog, select &quot;VMDK&quot; type and &quot;Fixed size&quot;, not &quot;Dynamically allocated&quot;. Proceed with installing Debian on it. In the partitioning step, make sure that the whole operating system goes in the first partition, without extra partitions for /boot etc. BIOS/MBR is easier, while if you have to use GPT/UEFI, put the EFI partition second. When you're done, close VirtualBox and symlink the VM disk so that LTSP finds it more easily:</p>

<pre>ln -rs ~/VirtualBox\ VMs/debian/debian-flat.vmdk /srv/ltsp/debian.img
</pre>

<p>To export this image to the clients, after the initial creation or after updates etc, you'd run:</p>

<pre>ltsp image debian
</pre>

<p>It's also possible to omit the symlink by running:</p>

<pre>ltsp image ~/VirtualBox\ VMs/debian/debian-flat.vmdk
</pre>

<p>...but then the image name shown in the iPXE boot menu would be &quot;debian-flat&quot;, which isn't pretty.</p>

<p>In summary, you may symlink raw VM disks in /srv/ltsp/img_name.img, and <b>ltsp image img_name</b> will allow LTSP clients to netboot from them. Please also see the DIRECT IMAGES section of ltsp-kernel(8) for an advanced method of allowing clients to netboot directly from a VM or .iso image without even running <b>ltsp image</b>, and the ADVANCED IMAGE SOURCES section of ltsp-ipxe(8) for extreme cases like telling the LTSP clients to boot from an .iso image inside a local disk partition!</p>
 <h2>CHROOTS</h2>
<p>Chroot directories in /srv/ltsp/img_name are properly supported as image sources by LTSP, but their creation and maintenance are left to external tools like debootstrap, lxc etc. The <b>ltsp-build-client</b> LTSPv5 tool no longer exists. LTSP users are invited to create appropriate documentation in the community wiki ⟨https://github.com/ltsp/ltsp/wiki/chroots⟩. As a small example, you can use kvm to netboot a chroot and maintain it if you NFS-export /srv/ltsp/img_name in rw mode for your server IP, and then run</p>

<pre>kvm -m 512 -kernel img_name/vmlinuz -initrd img_name/initrd.img \
    -append &quot;rw root=/dev/nfs nfsroot=192.168.67.1:/srv/ltsp/img_name&quot;
</pre>
 <h2>EXAMPLES</h2>
<p>Use the server installation as a template to generate a client image (chrootless, previously called ltsp-pnp):</p>

<pre>ltsp image /
</pre>

<p>Inform <b>ltsp image</b> that a chrootless installation uses separate /boot and /opt partitions:</p>

<pre>ltsp image /,,/boot,subdir=boot,,/opt,subdir=opt
</pre>

<p>Compress the /srv/ltsp/x86_64 chroot or the /srv/ltsp/x86_64.img virtual machine image, whichever exists of those two, into /srv/ltsp/images/x86_64.img, while disabling ionice:</p>

<pre>ltsp image --ionice=&quot;&quot; x86_64
</pre>

<p>Specify an absolute path to a virtual machine image:</p>

<pre>ltsp image /home/user/VirtualBox\ VMs/x86_32/x86_32-flat.vmdk
</pre>

<p>Revert to the the previous version of the &quot;chrootless&quot; image:</p>

<pre>ltsp image -r /
</pre>
 <h2>COPYRIGHT</h2>
<p>Copyright 2019-2022 the LTSP team, see AUTHORS.</p>
 <h2>SEE ALSO</h2>
<p><b>ltsp</b>(8), <b>ltsp.conf</b>(5), <b>ltsp-dnsmasq</b>(8), , <b>ltsp-info</b>(8), <b>ltsp-initrd</b>(8), <b>ltsp-ipxe</b>(8), <b>ltsp-kernel</b>(8), <b>ltsp-nfs</b>(8), <b>ltsp-remoteapps</b>(8)</p>

<p>Online documentation is available on https://ltsp.org</p>
