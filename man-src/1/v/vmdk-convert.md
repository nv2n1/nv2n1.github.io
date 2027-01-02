---
title: "vmdk-convert(1)"
name: "vmdk-convert"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vmdk-convert/"
description: "vmdk-convert – Convert raw disk images or VMFS extents to streamable VMDK images"
---

<p>vmdk-convert – Convert raw disk images or VMFS extents to streamable VMDK images</p>
 <h2>SYNOPSIS</h2>
<pre><code>vmdk-convert [-t tools_version] input_file [output_file]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>vmdk-convert</b> command converts raw disk images or VMFS virtual machine disk extents into streamable VMDK images compatible with VMware products. It can also set the VMware Tools version in the disk metadata.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b> <i>tools_version</i></dt> 
<dd>Set the VMware Tools version installed in the virtual machine disk. The tools version is a number calculated from the version string x.y.z using: 1024*x + 32*y + z. Example: version 12.1.5 → 1024*12 + 32*1 + 5 = 12325. Default: 2147483647 (MAXINT, 2^31-1).   </dd>
</dl> <h2>EXAMPLES</h2> <h3>Convert a new raw disk image to VMDK (as root):</h3>
<pre>$ dd if=/dev/zero of=testvm.img bs=1M count=4096
$ LOOP_DEVICE=$(losetup --show -f testvm.img)</pre>
<p>Format disk to loop device and install OS into image</p>
<pre>$ losetup -d $LOOP_DEVICE
$ vmdk-convert testvm.img testvm.vmdk</pre>
<p>Set the VMware Tools version in an existing VMDK:</p>

<pre>$ vmdk-convert -t 12325 testvm-flat.vmdk disk1.vmdk</pre>

 <h3>Create VMDK disk from an existing vSphere virtual machine:</h3>
<p>Presume the virtual machine's name is testvm, and virtual machine files include:</p>
<p>testvm-312d29db.hlog testvm-flat.vmdk testvm.nvram testvm.vmdk testvm.vmsd testvm.vmx vmware.log</p>

<p>Copy testvm folder to $TESTSVM_PATH Convert vmfs raw data extent file of the VM to OVF streaming format.</p>

<pre>$ cd $TESTSVM_PATH
$ vmdk-convert testvm-flat.vmdk </pre>
<p>After converting, a new vmdk file dst.vmdk will be created under $TESTSVM_PATH folder. Or, you can specify the new vmdk file name by running</p>

<pre>$ vmdk-convert testvm-flat.vmdk disk1.vmdk</pre>
 <h2>SEE ALSO</h2>
<p><b>mkova (1),</b> <b>ova-compose (1),</b> <b>ovfenv (1)</b></p>
 <h2>AUTHOR</h2>
<p>Written by Mégane Vilain &lt;megane.vilain@gmail.com&gt;</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;https://github.com/vmware/open-vmdk/issues&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2025 Mégane Vilain Licensed under the Apache License, Version 2.0.</p>
