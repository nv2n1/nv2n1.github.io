---
title: "virt-p2v-make-kiwi(1)"
name: "virt-p2v-make-kiwi"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-p2v-make-kiwi/"
description: "virt-p2v-make-kiwi – Build the virt-p2v kiwi configuration"
---

<p>virt-p2v-make-kiwi – Build the virt-p2v kiwi configuration</p> <h2>SYNOPSIS</h2>
<pre><code> virt-p2v-make-kiwi [--inject-ssh-identity path] [-o kiwi-folder]</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-virt-p2v/">virt-p2v</a></b>(1) converts a physical machine to run virtualized on KVM, managed by libvirt, OpenStack, oVirt, Red Hat Enterprise Virtualisation (RHEV), or one of the other targets supported by <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</p>
<p>Kiwi is a tool used mainly by SUSE Linux Enterprise and openSUSE to build live CDs, make appliances and so on. It is driven by a few files including an xml description of the machine.</p>
<p>virt-p2v-make-kiwi builds a folder containing all the pieces needed for kiwi to build a bootable P2V live CD ISO, USB key, or PXE image. This tool only builds the kiwi configuration, but this manual page describes some of the ways you can use the kiwi configuration.</p>
<p>The root user on the disk image uses &quot;p2v&quot; as its initial password.</p> <h2>BUILDING THE KIWI CONFIGURATION</h2>
<p>Using virt-p2v-make-kiwi is very simple:</p>

<pre> virt-p2v-make-kiwi
</pre>
<p>will build a kiwi configuration based on the current machine’s distribution.</p>
<p>To control the name of the output folder, use the <i>-o</i> parameter.</p> <h2>BUILDING A LIVE CD / ISO</h2>
<p>Once you have the kiwi configuration folder, you can use <b>kiwi</b>(1) to make a live CD:</p>

<pre> sudo kiwi --build p2v.kiwi -d build --type iso
</pre>
<p>Before running this, you may have to tweak the &quot;config.xml&quot; file to change the locale and keyboard mapping to the one you need.</p>
<p>If running on a SUSE Linux Entreprise Server, add the path to your packages repositories using the &quot;--ignore-repos&quot; and &quot;--add-repo&quot; kiwi parameters.</p>
<p>The generated ISO image will be placed in the &quot;build&quot; folder.</p> <h2>BUILDING A BOOTABLE USB KEY</h2>
<p>Use the <b><a href="/docs/linux/man/1-dd/">dd</a></b>(1) program to write the ISO created above to a USB key:</p>

<pre> sudo dd if=path/to/p2v.iso of=/dev/sdX
</pre> <h2>BUILDING A PXE BOOT IMAGE</h2>
<p>To create a PXE boot image, run kiwi in such a way:</p>

<pre> sudo kiwi --build $PWD/p2v.kiwi -d build --add-profile netboot --type pxe
</pre>
<p>For more details on how to use the generated image, report to the kiwi documentation on PXE images: https://doc.opensuse.org/projects/kiwi/doc/#chap.pxe</p> <h2>ADDING AN SSH IDENTITY</h2>
<p>You can inject an SSH identity (private key) file to the kiwi config and hence into the ISO using the <i>--inject-ssh-identity</i> option. Note that you <i>cannot</i> inject a key once the ISO has been built.</p>
<p>First create a key pair. It must have an empty passphrase:</p>

<pre> ssh-keygen -t rsa -N '' -f id_rsa
</pre>
<p>This creates a private key (&quot;id_rsa&quot;) and a public key (&quot;id_rsa.pub&quot;) pair. The public key should be appended to the &quot;authorized_keys&quot; file on the virt-v2v conversion server (usually to &quot;/root/.ssh/authorized_keys&quot;).</p>
<p>The private key should be added to the kiwi config and then discarded:</p>

<pre> virt-p2v-make-kiwi [...] --inject-ssh-identity id_rsa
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
<dt><b>-o</b> OUTPUT</dt> 
 
<dt><b>--output</b> OUTPUT</dt> 
<dd>Write kiwi configuration to the &quot;OUTPUT&quot; folder. If not specified, the default is <i>p2v.kiwi</i> in the current directory.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display version number and exit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$libdir</i><i>/virt-p2v/virt-p2v.xz</i></dt> 
<dd>The <b><a href="/docs/linux/man/1-virt-p2v/">virt-p2v</a></b>(1) binary which is copied into the kiwi configuration. <p>The location of the binary can be changed by setting the &quot;VIRT_P2V_DATA_DIR&quot; environment variable.</p> </dd> 
<dt><i>$datadir</i><i>/virt-p2v/issue</i></dt> 
 
<dt><i>$datadir</i><i>/virt-p2v/launch-virt-p2v.in</i></dt> 
 
<dt><i>$datadir</i><i>/virt-p2v/kiwi</i></dt> 
 
<dt><i>$datadir</i><i>/virt-p2v/p2v.service</i></dt> 
<dd>Various data files that are used to make the kiwi appliance. <p>The location of these files can be changed by setting the &quot;VIRT_P2V_DATA_DIR&quot; environment variable.</p> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;VIRT_P2V_DATA_DIR&quot;</dt> 
<dd>The directory where virt-p2v-make-kiwi looks for data files and the virt-p2v binary (see &quot;FILES&quot; above). If not set, a compiled-in location is used.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-virt-p2v/">virt-p2v</a></b>(1), <b><a href="/docs/linux/man/1-virt-p2v-make-disk/">virt-p2v-make-disk</a></b>(1), <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1), <b>kiwi</b>(1), http://libguestfs.org/.</p> <h2>AUTHORS</h2>
<p>Cédric Bosdonnat</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016 SUSE Ltd.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs (which include virt-p2v), use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of virt-p2v.</li> <li>Where you got virt-p2v (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li>
</ul>
