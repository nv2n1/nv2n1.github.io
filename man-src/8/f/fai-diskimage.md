---
title: "fai-diskimage(8)"
name: "fai-diskimage"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fai-diskimage/"
description: "fai-diskimage – create a disk image for booting a VM"
---

<p>fai-diskimage – create a disk image for booting a VM</p> <h2>SYNOPSIS</h2>
<pre><code>fai-diskimage imagename</code></pre><h2>DESCRIPTION</h2>
<p><b>fai-diskimage</b> creates a disk image that can be used with Qemu/KVM, VirtualBox, VMware, Xen, Android device or by your cloud infrastructure. It runs the Fully Automatic Installation using a list of FAI classes. In the end you have a bootable disk image. Following formats are supported: .raw, .raw.xz, .raw.zst, .qcow2, .qcow2.zst, .vdi, .vhdx, .vmdk, .simg.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c, --class <i>CLASS</i>[,<i>CLASS</i>]</b></dt> 
<dd>Define list of FAI classes</dd> 
<dt><b>-C CFDIR</b></dt> 
<dd>Use CFDIR as the configuration directory. Default is /etc/fai.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print help</dd> 
<dt><b>-N, --new</b></dt> 
<dd>This option will be passed to the fai call. It then executes the scripts in class/[0-9]* for defining classes.</dd> 
<dt><b>-S, --size <i>SIZE</i></b></dt> 
<dd>Set size of raw image (suffixes k M G T are supported)</dd> 
<dt><b>-s, --cspace <i>URI</i></b></dt> 
<dd>Location of the config space. If location starts with /, the prefix file:// will be added. See fai.conf(5) for all supported protocols. Default is /srv/fai/config.</dd> 
<dt><b>-u, --hostname <i>name</i></b></dt> 
<dd>Set hostname to name</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Be verbose  </dd>
</dl> <h2>EXAMPLES</h2>
<p>First, setup the configuration space. You will get an initial configuration including several examples.</p>
<p> <br/> # fai-mk-configspace</p>
<p>You can now build your fist disk image.</p>
<p> <br/> # export FAI_BASEFILEURL=https://fai-project.org/download/basefiles/ <br/> # cl=&quot;DEBIAN,BOOKWORM64,AMD64,FAIBASE,GRUB_PC,DHCPC,DEMO,CLOUD,LAST&quot; <br/> # fai-diskimage -vu cloud3 -S2G -c$cl cloud.raw</p>
<p>Creates a Debian system with a small set of software packages without a graphical desktop. The disk image cloud.raw will be of size 2 GB and the host is called cloud3.</p>

<p> <br/> # export FAI_BASEFILEURL=https://fai-project.org/download/basefiles/ <br/> # export NIC1=ens3 <br/> # cl=DEBIAN,FAIBASE,UBUNTU,JAMMY64,AMD64,GRUB_PC,DHCPC,XORG,DEMO,LAST <br/> # fai-diskimage -vNu ubuntu -S15G -c$cl ubuntu.qcow2</p>
<p>Creates a disk image of size 15GB called ubuntu.qcow2 for a Ubuntu 22.04 desktop. You have to set the variable NIC1 to the name of the network interface inside the environment you will run this disk image. Here, ens3 is the network name inside a KVM/QEMU virtual machine.</p>
 <h2>NOTES</h2>
<p>fai-diskimage will use zerofree if it's available on the host for getting better compression of the raw images.</p>
<p>fai-diskimage is not limited to creating images for virtual machines. The raw images can also be copied (via dd) onto a real disk for booting bare metal hosts.</p>
<p>You can start fai-diskimage in a clean shell environment by calling:</p>
<p> <br/> # env -i /usr/sbin/fai-diskimage -vNu cloudhost -S5G -cBOOKWORM64,CLOUD disk.raw</p>

<p>You can also build cross-architecture disk images using fai-disimage. See the chapter &quot;Building cross-architecture disk images&quot; in the FAI guide for details.</p>
 <h2>SEE ALSO</h2>
<p>This program is part of FAI (Fully Automatic Installation). See the FAI manual for more information on how to use fai-monitor. The FAI homepage is https://fai-project.org.</p> <h2>AUTHOR</h2>
<p>Thomas Lange &lt;lange@cs.uni-koeln.de&gt;</p>
