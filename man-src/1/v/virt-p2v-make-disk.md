---

title: "virt-p2v-make-disk(1)"
name: "virt-p2v-make-disk"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-p2v-make-disk/"
description: "virt-p2v-make-disk – Build the virt-p2v disk using virt-builder"
---

<p>virt-p2v-make-disk – Build the virt-p2v disk using virt-builder</p> <h2>SYNOPSIS</h2>
<pre><code> virt-p2v-make-disk -o /dev/sdX [os-version]</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-virt-p2v/">virt-p2v</a></b>(1) converts a physical machine to run virtualized on KVM, managed by libvirt, OpenStack, oVirt, Red Hat Enterprise Virtualisation (RHEV), or one of the other targets supported by <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</p>
<p>virt-p2v-make-disk is a script which creates a bootable disk image or USB key containing virt-p2v. It uses <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1) to do this, and is just a small shell script around virt-builder.</p>
<p>The required <i>-o</i> parameter specifies where the output should go, for example to a USB key (eg. &quot;-o /dev/sdX&quot;) or to a file. If you pass a device name, then <b>the existing contents of the device will be erased</b>.</p>
<p>The root user on the disk image uses &quot;p2v&quot; as its initial password.</p> <h3>&quot;os-version&quot; parameter</h3>
<p>The optional &quot;os-version&quot; parameter is the base Linux distro to use for the operating system on the ISO. If you don't set this parameter, the script tries to choose a suitable default for you. Most users should <i>not</i> use the &quot;os-version&quot; parameter.</p>
<p>The base OS selected for virt-p2v is not related in any way to the OS of the physical machine that you are trying to convert.</p>
<p>To list possible &quot;os-version&quot; combinations, do:</p>

<pre> virt-builder -l
</pre> <h2>EXAMPLES</h2>
<p>Write a virt-p2v bootable USB key on <i>/dev/sdX</i> (any existing content on <i>/dev/sdX</i> is erased):</p>

<pre> virt-p2v-make-disk -o /dev/sdX
</pre>
<p>Write a virt-p2v bootable virtual disk image, and boot it under qemu:</p>

<pre> virt-p2v-make-disk -o /var/tmp/p2v.img
 qemu-kvm -m 1024 -boot c \
   -drive file=/var/tmp/p2v.img,if=virtio,index=0 \
   -drive file=/var/tmp/guest.img,if=virtio,index=1
</pre>
<p>where <i>/var/tmp/guest.img</i> would be the disk image of some guest that you want to convert (for testing only).</p> <h2>ADDING EXTRA PACKAGES</h2>
<p>You can install extra packages using the <i>--install</i> option. This can be useful for making a more fully-featured virt-p2v disk with extra tools for debugging and troubleshooting. Give a list of packages, separated by commas. For example:</p>

<pre> virt-p2v-make-disk -o /var/tmp/p2v.img --install tcpdump,traceroute
</pre> <h2>ADDING AN SSH IDENTITY</h2>
<p>You can inject an SSH identity (private key) file to the image using the <i>--inject-ssh-identity</i> option.</p>
<p>First create a key pair. It must have an empty passphrase:</p>

<pre> ssh-keygen -t rsa -N '' -f id_rsa
</pre>
<p>This creates a private key (&quot;id_rsa&quot;) and a public key (&quot;id_rsa.pub&quot;) pair. The public key should be appended to the &quot;authorized_keys&quot; file on the virt-v2v conversion server (usually to &quot;/root/.ssh/authorized_keys&quot;).</p>
<p>The private key should be injected into the disk image and then discarded:</p>

<pre> virt-p2v-make-disk [...] --inject-ssh-identity id_rsa
 rm id_rsa
</pre>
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
<p>For more information, see &quot;SSH IDENTITIES&quot; in <b><a href="/docs/linux/man/1-virt-p2v/">virt-p2v</a></b>(1).</p> <h2>32 BIT VIRT-P2V</h2>
<p>For improved compatibility with older hardware, virt-p2v-make-disk has an <i>--arch</i> option. The most useful setting (on x86-64 hosts) is <i>--arch i686</i>, which builds a 32 bit virt-p2v environment that will work on older hardware. 32 bit virt-p2v can convert 64 bit physical machines and can interoperate with 64 bit virt-v2v and 64 bit hypervisors.</p>
<p>This option requires that you have built <i>virt-p2v.$arch</i> (ie. usually <i>virt-p2v.i686</i>) by some means, and that you install it next to the ordinary <i>virt-p2v</i> binary (eg. in <i>$libdir</i><i>/virt-p2v/</i> or $VIRT_V2V_DATA_DIR). This is outside the scope of this manual page, but you can find some tips in &quot;BUILDING i686 32 BIT VIRT-P2V&quot; in <b>p2v-building</b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display help.</dd> 
<dt><b>--arch</b> ARCH</dt> 
<dd>Set the architecture of the virt-p2v ISO. See &quot;32 BIT VIRT-P2V&quot; above. <p>If this option is not supplied, then the default is to use the same architecture as the host that is running virt-p2v-make-disk.</p> </dd> 
<dt><b>--inject-ssh-identity</b> id_rsa</dt> 
<dd>Add an SSH identity (private key) file into the image. See &quot;ADDING AN SSH IDENTITY&quot; above.</dd> 
<dt><b>--install</b> pkg,pkg,...</dt> 
<dd>Add extra packages to the image. See &quot;ADDING EXTRA PACKAGES&quot; above.</dd> 
<dt><b>--no-warn-if-partition</b></dt> 
<dd>Normally you should not write to a partition on a USB drive (ie. don’t use &quot;-o /dev/sdX1&quot;, use &quot;-o /dev/sdX&quot; to make a bootable USB drive). If you do this, virt-builder prints a warning. This option suppresses that warning.</dd> 
<dt><b>-o</b> OUTPUT</dt> 
 
<dt><b>--output</b> OUTPUT</dt> 
<dd>Write output to &quot;OUTPUT&quot;, which can be a local file or block device. <b>The existing contents of the device will be erased</b>.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose output. Use this if you need to debug problems with the script or if you are filing a bug.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display version number and exit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$libdir</i><i>/virt-p2v/virt-p2v.xz</i></dt> 
<dd>The <b><a href="/docs/linux/man/1-virt-p2v/">virt-p2v</a></b>(1) binary which is copied into the bootable disk image. <p>The location of the binary can be changed by setting the &quot;VIRT_P2V_DATA_DIR&quot; environment variable.</p> </dd> 
<dt><i>$datadir</i><i>/virt-p2v/issue</i></dt> 
 
<dt><i>$datadir</i><i>/virt-p2v/launch-virt-p2v.in</i></dt> 
 
<dt><i>$datadir</i><i>/virt-p2v/p2v.service</i></dt> 
<dd>Various data files that are copied into the bootable disk image. <p>The location of these files can be changed by setting the &quot;VIRT_P2V_DATA_DIR&quot; environment variable.</p> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;VIRT_P2V_DATA_DIR&quot;</dt> 
<dd>The directory where virt-p2v-make-disk looks for data files (see &quot;FILES&quot; above). If not set, a compiled-in location is used.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-virt-p2v/">virt-p2v</a></b>(1), <b><a href="/docs/linux/man/1-virt-p2v-make-kickstart/">virt-p2v-make-kickstart</a></b>(1), <b>virt-p2v-make-kiwi</b>(1), <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1), http://libguestfs.org/.</p> <h2>AUTHORS</h2>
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
