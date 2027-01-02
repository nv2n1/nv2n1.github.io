---
title: "rocm-qemu-create(8)"
name: "rocm-qemu-create"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rocm-qemu-create/"
description: "rocm-qemu-create – rocm-qemu-create"
---

<p>rocm-qemu-create – rocm-qemu-create</p> <h2>DESCRIPTION</h2>
<p>Create a QEMU VM for suitable for running ROCm package autopkgtests.</p>
<p>IMAGE, if not specified, defaults to RELEASE.img.</p>
<p>This script will build an EFI-bootable image IMAGE, with packages firmware-amd-graphics and openssh-server preinstalled, and (optionally) other minor customizations.</p>
<p>The image will have a regular (non-system) user 'user', who will be in all the necessary system groups.</p>
<p>You will be able to share a host directory with the guest.</p> <h3>Synopsis:</h3>
<dl> 
 
<dd>bin/rocm-qemu-create <b>-h</b></dd> 
 
<dd>bin/rocm-qemu-create [-a AKFILE] [-m MIRROR] [-r RELEASE] [IMAGE]</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show this help</dd> 
<dt><b>-a</b> AKFILE</dt> 
<dd>File to copy to /root/.ssh/authorized_keys and to /home/rocm/.ssh/authorized_keys in the guest.</dd> 
<dt><b>-m</b> MIRROR</dt> 
<dd>Download packages from here. This will be also used within the image. Ideally, this points to an APT cache on the host machine, such as apt-cacher-ng or approx.</dd> 
<dt><b>-r</b> RELEASE</dt> 
<dd>Release (default: 'unstable') If RELEASE is 'experimental', APT sources for both 'unstable' and 'experimental' will be added to the image. If RELEASE contains a dash, APT sources for the &quot;basename&quot; will be added, e.g.: 'bookworm-backports' will include sources for 'bookworm' and 'bookworm-backports'.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd># Configure the system for GPU pass-through</dd> 
 
<dd>$ rocm-qemu-setup -u &lt;user&gt;</dd> 
 
<dd># Creates unstable.img based on unstable</dd> 
 
<dd>$ sudo bin/rocm-qemu-create</dd> 
 
<dd># Same image as above, but named unstable-autopkgtest-amd64.img</dd> 
 
<dd>$ sudo bin/rocm-qemu-create unstable-autopkgtest-amd64.img</dd> 
 
<dd># Create unstable.img using the mirror at 10.1.2.3:9999, which ideally # is a local APT cache</dd> 
 
<dd>$ sudo bin/rocm-qemu-create -m http://10.1.2.3:9999/debian</dd> 
 
<dd># Creates bookworm.img</dd> 
 
<dd>$ sudo bin/rocm-qemu-create -r bookworm</dd> 
 
<dd># Copies this file to {/root,/home/rocm}/.ssh/authorized_keys</dd> 
 
<dd>$ sudo bin/rocm-qemu-create -a ~/.ssh/id_rsa.pub</dd>
</dl>
