---
title: "virt-v2v-output-local(1)"
name: "virt-v2v-output-local"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-v2v-output-local/"
description: "virt-v2v-output-local – Using virt-v2v to convert guests to local files or libvirt"
---

<p>virt-v2v-output-local – Using virt-v2v to convert guests to local files or libvirt</p> <h2>SYNOPSIS</h2>
<pre><code> virt-v2v [-i* options] [-o libvirt] -os POOL
 virt-v2v [-i* options] -o local -os DIRECTORY
 virt-v2v [-i* options] -o qemu -os DIRECTORY [-oo qemu-boot]
 virt-v2v [-i* options] -o null</code></pre><h2>DESCRIPTION</h2>
<p>This page documents how to use <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) to convert guests to local files or to a locally running libvirt instance. There are four output modes you can select on the virt-v2v command line:</p>
<dl> 
<dt><b>-o libvirt -os</b> &quot;POOL&quot;</dt> 
 
<dt><b>-os</b> &quot;POOL&quot;</dt> 
<dd>This converts the guest to a libvirt directory pool call &quot;POOL&quot;, and instantiates the guest in libvirt (but does not start it running). See &quot;OUTPUT TO LIBVIRT&quot; below. <p><i>-o libvirt</i> is the default if no <i>-o</i> option is given, so you can omit it.</p> </dd> 
<dt><b>-o local -os</b> &quot;DIRECTORY&quot;</dt> 
<dd>This converts the guest to files in &quot;DIRECTORY&quot;. A libvirt XML file is also created, but unlike <i>-o libvirt</i> the guest is not instantiated in libvirt, only files are created. <p>The files will be called:</p>  <pre> NAME-sda, NAME-sdb, etc.      Guest disk(s).
 NAME.xml                      Libvirt XML.
    </pre> <p>where &quot;NAME&quot; is the guest name.</p> </dd> 
<dt><b>-o qemu -os</b> &quot;DIRECTORY&quot;</dt> 
 
<dt><b>-o qemu -os</b> &quot;DIRECTORY&quot; <b>-oo qemu-boot</b></dt> 
<dd>This converts the guest to files in &quot;DIRECTORY&quot;. Unlike <i>-o local</i> above, a shell script is created which contains the raw qemu command you would need to boot the guest. However the shell script is not run, <i>unless</i> you also add the <i>-oo qemu-boot</i> option.</dd> 
<dt><b>-o null</b></dt> 
<dd>The guest is converted, but the final result is thrown away and no metadata is created. This is mainly useful for testing.</dd>
</dl> <h2>OUTPUT TO LIBVIRT</h2>
<p>The <i>-o libvirt</i> option lets you upload the converted guest to a libvirt-managed host. There are several limitations:</p>
<ul> <li>You can only use a local libvirt connection [see below for how to workaround this].</li> <li>The <i>-os pool</i> option must specify a directory pool, not anything more exotic such as iSCSI [but see below].</li> <li>You can only upload to a KVM hypervisor.</li>
</ul> <h3>Workaround for output to a remote libvirt instance and/or a non-directory storage pool</h3>
<dl> 
<dt>1.</dt> 
<dd>Use virt-v2v in <i>-o local</i> mode to convert the guest disks and metadata into a local temporary directory:  <pre> virt-v2v [...] -o local -os /var/tmp
    </pre> <p>This creates two (or more) files in <i>/var/tmp</i> called:</p>  <pre> /var/tmp/NAME.xml     # the libvirt XML (metadata)
 /var/tmp/NAME-sda     # the guest’s first disk
    </pre> <p>(for &quot;NAME&quot; substitute the guest’s name).</p> </dd> 
<dt>2.</dt> 
<dd>Upload the converted disk(s) into the storage pool called &quot;POOL&quot;:  <pre> size=$(stat -c%s /var/tmp/NAME-sda)
 virsh vol-create-as POOL NAME-sda $size --format raw
 virsh vol-upload --pool POOL NAME-sda /var/tmp/NAME-sda
    </pre> </dd> 
<dt>3.</dt> 
<dd>Edit <i>/var/tmp/NAME.xml</i> to change <i>/var/tmp/NAME-sda</i> to the pool name. In other words, locate the following bit of XML:  <pre> &lt;disk type='file' device='disk'&gt;
   &lt;driver name='qemu' type='raw' /&gt;
   &lt;source file='/var/tmp/NAME-sda' /&gt;
   &lt;target dev='hda' bus='ide' /&gt;
 &lt;/disk&gt;
    </pre> <p>and change two things: The &quot;type='file'&quot; attribute must be changed to &quot;type='volume'&quot;, and the &quot;&lt;source&gt;&quot; element must be changed to include &quot;pool&quot; and &quot;volume&quot; attributes:</p>  <pre> &lt;disk type='volume' device='disk'&gt;
   ...
   &lt;source pool='POOL' volume='NAME-sda' /&gt;
   ...
 &lt;/disk&gt;
    </pre> </dd> 
<dt>4.</dt> 
<dd>Define the final guest in libvirt:  <pre> virsh define /var/tmp/NAME.xml
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</p> <h2>AUTHOR</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
