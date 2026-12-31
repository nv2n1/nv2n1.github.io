---

title: "virt-p2v-make-kickstart(1)"
name: "virt-p2v-make-kickstart"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-p2v-make-kickstart/"
description: "virt-p2v-make-kickstart – Build the virt-p2v kickstart"
---

<p>virt-p2v-make-kickstart – Build the virt-p2v kickstart</p> <h2>SYNOPSIS</h2>
<pre><code> virt-p2v-make-kickstart [-o p2v.ks] [--proxy=http://...] repo [repo...]</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-virt-p2v/">virt-p2v</a></b>(1) converts a physical machine to run virtualized on KVM, managed by libvirt, OpenStack, oVirt, Red Hat Enterprise Virtualisation (RHEV), or one of the other targets supported by <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</p>
<p>Kickstart is a format used by Red Hat-derived distributions (such as Fedora, Red Hat Enterprise Linux, CentOS, Scientific Linux, and others) to describe how to make live CDs, install the distro, make &quot;Spins&quot; and so on. It is driven by a kickstart file.</p>
<p>virt-p2v-make-kickstart builds a kickstart file which can be used to build a bootable P2V ISO, live CD, USB key, or PXE image. This tool only builds the kickstart file, but this manual page describes some of the ways you can use the kickstart file.</p>
<p>The root user on the disk image uses &quot;p2v&quot; as its initial password.</p> <h2>BUILDING THE KICKSTART FILE</h2>
<p>Using virt-p2v-make-kickstart is very simple:</p>

<pre> virt-p2v-make-kickstart fedora
</pre>
<p>will build a kickstart file for Fedora. The kickstart file will be called <i>p2v.ks</i> and located in the current directory.</p>
<p>The parameters are a list of one or more repositories. Some built-in repositories are available: &quot;fedora&quot;, &quot;rawhide&quot;, &quot;koji&quot; or &quot;rhel-VERSION&quot; (eg. &quot;rhel-7.1&quot;). You can also use a URL as a parameter to point to a repository, for example:</p>

<pre> virt-p2v-make-kickstart https://dl.fedoraproject.org/pub/fedora/linux/releases/21/Everything/x86_64/os/
</pre>
<p>To control the name of the output file, use the <i>-o</i> parameter. To tell kickstart to use a proxy server or web cache to download files, use the <i>--proxy</i> parameter.</p> <h2>BUILDING A LIVE CD / ISO</h2>
<p>Once you have the kickstart file, you can use <b><a href="/docs/linux/man/8-livecd-creator/">livecd-creator</a></b>(8) to make a live CD:</p>

<pre> sudo livecd-creator p2v.ks
</pre>
<p>Before running this note that you should probably run &quot;livecd-creator&quot; in a disposable virtual machine for these reasons:</p>
<ul> <li>You have to disable SELinux when running the tool.</li> <li>This tool has to be run as root, and has some nasty failure modes.</li> <li>You can only create the exact same Live CD distro as the host distro. Cross-builds will fail in strange ways (eg. RHBZ#1092327).</li>
</ul> <h2>BUILDING A FEDORA SPIN USING KOJI</h2>
<p>This requires &quot;spin-livecd&quot; permissions on Koji, which are not given out usually, even to Fedora packagers. However assuming you have been given these permissions (or have your own Koji instance, I guess), then you can do:</p>

<pre> koji spin-livecd [--scratch] virt-p2v 1.XX.YY rawhide x86_64 p2v.ks
</pre>
<ul> <li>Add the &quot;--scratch&quot; option to do a scratch build (recommended for testing).</li> <li>&quot;1.XX.YY&quot; should match the libguestfs version</li> <li>Instead of &quot;rawhide&quot; you can use any Koji target.</li>
</ul> <h2>BUILDING A BOOTABLE USB KEY</h2>
<p>Use the <b><a href="/docs/linux/man/8-livecd-iso-to-disk/">livecd-iso-to-disk</a></b>(8) program to convert the ISO created above to a USB key:</p>

<pre> sudo livecd-iso-to-disk livecd-p2v.iso /dev/sdX
</pre> <h2>BUILDING A PXE BOOT IMAGE</h2>
<p>Use the &quot;livecd-iso-to-pxeboot&quot; program to convert the ISO created above to a PXE boot image.</p>

<pre> sudo livecd-iso-to-pxeboot livecd-p2v.iso
</pre>
<p>This creates a &quot;tftpboot&quot; subdirectory under the current directory containing the files required to PXE boot virt-p2v:</p>

<pre> $ ls -1R tftpboot/
 tftpboot/:
 initrd0.img
 pxelinux.0
 pxelinux.cfg/
 vmlinuz0
 
 tftpboot/pxelinux.cfg:
 default
</pre> <h2>32 OR 64 BIT VIRT-P2V?</h2>
<p>Virt-p2v can convert any 32 or 64 bit guest, regardless of whether virt-p2v itself is built as a 32 or 64 bit binary. The only restriction is that 64 bit virt-p2v cannot run on 32 bit hardware.</p>
<p>Old virt-p2v 0.9 was always built as a 32 bit (i686) ISO. This meant that the CD could be booted on any 32- or 64-bit i686 or x86-64 hardware, and could convert any guest. The old virt-p2v ISO shipped by Red Hat was based on Red Hat Enterprise Linux (RHEL) 6.</p>
<p>Since RHEL 7 dropped support for 32 bit machines, current virt-p2v on RHEL can only be built for 64 bit. It cannot run on old 32 bit only hardware.</p>
<p>Fedora virt-p2v ISOs are generally built for 32 bit, so like the old RHEL 6-based virt-p2v 0.9 they can boot on any hardware.</p> <h2>TESTING VIRT-P2V USING QEMU</h2> <h3>TESTING THE P2V ISO USING QEMU</h3>
<p>You can use qemu to test-boot the P2V ISO (BIOS mode):</p>

<pre> qemu-kvm -m 1024 -hda /tmp/guest.img -cdrom /tmp/livecd-p2v.iso -boot d
</pre>
<p>Note that &quot;-hda&quot; is the (virtual) system that you want to convert (for test purposes). It could be any guest type supported by <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1), including Windows or Red Hat Enterprise Linux.</p>
<p>For UEFI:</p>

<pre> qemu-kvm -m 1024 -M q35 \
     -drive if=pflash,format=raw,file=/usr/share/OVMF/OVMF_CODE.fd,readonly=on \
     -drive if=pflash,format=raw,file=/usr/share/OVMF/OVMF_VARS.fd,snapshot=on \
     \
     -drive if=none,format=raw,file=/tmp/guest.img,media=disk,id=guest-disk \
     -device ide-hd,drive=guest-disk,bus=ide.0 \
     \
     -drive if=none,format=raw,file=/tmp/livecd-p2v.iso,media=cdrom,id=p2v-cdrom \
     -device ide-cd,drive=p2v-cdrom,bus=ide.1,bootindex=1
</pre> <h3>TESTING PXE SUPPORT USING QEMU</h3>
<ul> <li>Unpack the tftpboot directory into <i>/tmp</i> (so it appears as <i>/tmp/tftpboot</i>).</li> <li>Copy <i>pxelinux.0</i> and <i>ldlinux.c32</i> from syslinux (usually from <i>/usr/share/syslinux</i>) into <i>/tmp/tftpboot</i>.</li> <li>Adjust the &quot;APPEND&quot; line in <i>/tmp/tftpboot/pxelinux.cfg/default</i> if required. See &quot;KERNEL COMMAND LINE CONFIGURATION&quot; in <b><a href="/docs/linux/man/1-virt-p2v/">virt-p2v</a></b>(1).</li> <li>Run qemu like this so that it acts as a TFTP and BOOTP server, emulating a netboot:  <pre> qemu-kvm \
     -m 4096 -hda /tmp/guest.img \
     -boot n \
     -netdev user,id=unet,tftp=/tmp/tftpboot,bootfile=/pxelinux.0 \
     -device virtio-net-pci,netdev=unet \
     -serial stdio
    </pre> <p>Note that this requires considerably more memory because the PXE image is loaded into memory. Also that qemu’s TFTP server is very slow and the virt-p2v PXE image is very large, so it can appear to &quot;hang&quot; after pxelinux starts up.</p> </li>
</ul> <h2>ADDING EXTRA PACKAGES</h2>
<p>You can install extra packages using the <i>--install</i> option. This can be useful for making a more fully-featured virt-p2v disk with extra tools for debugging and troubleshooting. Give a list of packages, separated by commas. For example:</p>

<pre> virt-p2v-make-kickstart [...] --install tcpdump,traceroute
</pre> <h2>ADDING AN SSH IDENTITY</h2>
<p>You can inject an SSH identity (private key) file to the kickstart and hence into the ISO using the <i>--inject-ssh-identity</i> option. Note that you <i>cannot</i> inject a key once the ISO has been built.</p>
<p>First create a key pair. It must have an empty passphrase:</p>

<pre> ssh-keygen -t rsa -N '' -f id_rsa
</pre>
<p>This creates a private key (&quot;id_rsa&quot;) and a public key (&quot;id_rsa.pub&quot;) pair. The public key should be appended to the &quot;authorized_keys&quot; file on the virt-v2v conversion server (usually to &quot;/root/.ssh/authorized_keys&quot;).</p>
<p>The private key should be added to the kickstart file and then discarded:</p>

<pre> virt-p2v-make-kickstart [...] --inject-ssh-identity id_rsa
 rm id_rsa
</pre>
<p>The ISO can then be built from the kickstart in the usual way (see above), and it will contain the embedded SSH identity (<i>/var/tmp/id_rsa</i>).</p>
<p>When booting virt-p2v, specify the URL of the injected file like this:</p>

<pre> │         User name: [root_____________________________] │
 │                                                        │
 │          Password: [    &lt;leave this field blank&gt;     ] │
 │                                                        │
 │  SSH Identity URL: [file:///var/tmp/id_rsa___________] │
</pre>
<p>or if using the kernel command line, add:</p>

<pre> p2v.identity=file:///var/tmp/id_rsa
</pre>
<p>For more information, see &quot;SSH IDENTITIES&quot; in <b><a href="/docs/linux/man/1-virt-p2v/">virt-p2v</a></b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display help.</dd> 
<dt><b>--inject-ssh-identity</b> id_rsa</dt> 
<dd>Add an SSH identity (private key) file into the kickstart. See &quot;ADDING AN SSH IDENTITY&quot; above.</dd> 
<dt><b>--install</b> pkg,pkg,...</dt> 
<dd>Add extra packages to the kickstart %packages section. See &quot;ADDING EXTRA PACKAGES&quot; above.</dd> 
<dt><b>-o</b> OUTPUT</dt> 
 
<dt><b>--output</b> OUTPUT</dt> 
<dd>Write kickstart to &quot;OUTPUT&quot;. If not specified, the default is <i>p2v.ks</i> in the current directory.</dd> 
<dt><b>--proxy</b> URL</dt> 
<dd>Tell the kickstart to use a proxy server or web cache for downloads.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose output. Use this if you need to debug problems with the script or if you are filing a bug.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display version number and exit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$libdir</i><i>/virt-p2v/virt-p2v.xz</i></dt> 
<dd>The <b><a href="/docs/linux/man/1-virt-p2v/">virt-p2v</a></b>(1) binary which is copied into the kickstart file. <p>The location of the binary can be changed by setting the &quot;VIRT_P2V_DATA_DIR&quot; environment variable.</p> </dd> 
<dt><i>$datadir</i><i>/virt-p2v/issue</i></dt> 
 
<dt><i>$datadir</i><i>/virt-p2v/launch-virt-p2v.in</i></dt> 
 
<dt><i>$datadir</i><i>/virt-p2v/p2v.ks.in</i></dt> 
 
<dt><i>$datadir</i><i>/virt-p2v/p2v.service</i></dt> 
<dd>Various data files that are used to make the kickstart. <p>The location of these files can be changed by setting the &quot;VIRT_P2V_DATA_DIR&quot; environment variable.</p> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;VIRT_P2V_DATA_DIR&quot;</dt> 
<dd>The directory where virt-p2v-make-kickstart looks for data files and the virt-p2v binary (see &quot;FILES&quot; above). If not set, a compiled-in location is used.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-virt-p2v/">virt-p2v</a></b>(1), <b><a href="/docs/linux/man/1-virt-p2v-make-disk/">virt-p2v-make-disk</a></b>(1), <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1), <b><a href="/docs/linux/man/8-livecd-creator/">livecd-creator</a></b>(8), <b><a href="/docs/linux/man/8-livecd-iso-to-disk/">livecd-iso-to-disk</a></b>(8), http://libguestfs.org/.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones http://people.redhat.com/~rjones/</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2019 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs (which include virt-p2v), use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of virt-p2v.</li> <li>Where you got virt-p2v (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li>
</ul>
