---
title: "rocm-qemu-run(1)"
name: "rocm-qemu-run"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rocm-qemu-run/"
description: "rocm-qemu-run – rocm-qemu-run"
---

<p>rocm-qemu-run – rocm-qemu-run</p> <h2>DESCRIPTION</h2>
<p>Boot an amd64 QEMU VM to a console, passing through GPUs.</p>
<p>By default, all GPUs assigned to vfio-pci are passed through. This can be overridden with <b>-g</b>, which can be specified multiple times. [NOTE: multi-GPU is untested, and therefore disabled for now.]</p>
<p>The VM will boot an amd64 image in EFI mode. The EFIVARS file will be a clean copy at every boot. The image will be writeable, so use <a href="/docs/linux/man/1-qemu-img/">qemu-img</a>(1) to create a snapshot first if you'd like to be able to revert your changes.</p>
<p>All [qemu options] are passed on to the QEMU command line, in case you want to add more configuration to the VM.</p>
<p>This utility assumes that the invoking user has all the necessary permissions required in order to effectively and efficiently operate the VM, most notably that the user has access to <i>/dev/kvm</i>. When in doubt, try running the script as root.</p> <h3>Synopsis:</h3>
<dl> 
 
<dd>bin/rocm-qemu-run <b>-h</b></dd> 
 
<dd>bin/rocm-qemu-run [-c CPUs] [-d DIR ] [-g GPU] [-m MEM] [-p SSHPORT] image [qemu options]</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show this help</dd> 
<dt><b>-c</b> CPUS</dt> 
<dd>Number of guest CPUs (default: 75% of CPU cores)</dd> 
<dt><b>-d</b> DIR</dt> 
<dd>Mount host dir DIR as <i>/shared</i> in the guest</dd> 
<dt><b>-g</b> GPU</dt> 
<dd>PCI slot ID of GPU to pass through (eg: 09:00.0)</dd> 
<dt><b>-m</b> MEM</dt> 
<dd>Guest RAM (default: 75% of memory)</dd>
</dl>
<p><b>-p</b> SSHPORT Forward host port PORT to guest port 22</p>
<dl> 
<dt><b>-s</b></dt> 
<dd>Boot the VM in snapshot mode (changes are discarded)</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd># Configure the system for GPU pass-through</dd> 
 
<dd>$ rocm-qemu-setup -u &lt;user&gt;</dd> 
 
<dd># Create an image</dd> 
 
<dd>$ sudo rocm-qemu-create unstable.img <br/> $ sudo chown $USER: unstable.img</dd> 
 
<dd># Boot the image above to a console # This will pass through all GPUs assigned to vfio-pci</dd> 
 
<dd>$ bin/rocm-qemu-run unstable.img</dd> 
 
<dd># Like above, but use 4 CPUs and 8GB of RAM</dd> 
 
<dd>$ bin/rocm-qemu-run -c 4 -m 8192 unstable.img</dd> 
 
<dd># Like above, but only pass through GPU 09:00.0</dd> 
 
<dd>$ bin/rocm-qemu-run unstable.img -g 09:00.0</dd> 
 
<dd># Forward host port 10022 to guest port 22. Connect with: # ssh -p 10022 -o CheckHostIP=no -o StrictHostKeyChecking=no root@localhost</dd> 
 
<dd>$ bin/rocm-qemu-run -p 10022 -d /some/host/dir unstable-amd64.img</dd> 
 
<dd># Snapshot mode (no changes to the image will be saved)</dd> 
 
<dd>$ bin/rocm-qemu-run -s unstable.img</dd> 
 
<dd># Share host directory /tmp/foo # The directory will be mounted at /shared within the guest</dd> 
 
<dd>$ bin/rocm-qemu-run -d /tmp/foo unstable.img</dd>
</dl>
