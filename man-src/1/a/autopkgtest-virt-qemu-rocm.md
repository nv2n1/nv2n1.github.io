---
title: "autopkgtest-virt-qemu+rocm(1)"
name: "autopkgtest-virt-qemu-rocm"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autopkgtest-virt-qemu-rocm/"
description: "autopkgtest-virt-qemu+rocm – autopkgtest-virt-qemu+rocm"
---

<p>autopkgtest-virt-qemu+rocm – autopkgtest-virt-qemu+rocm</p> <h2>DESCRIPTION</h2>
<p>autopkgtest QEMU backend with support for AMD GPU pass-through</p>
<p>This is a thin wrapper around autopkgtest-virt-qemu(1).</p>
<p>By default, all AMD GPUs assigned to vfio-pci are passed through. This can be overridden with <b>--gpu</b>, which can be specified multiple times [NOTE: multi-GPU is untested as of yet]. By default, the VM will be allocated 75% of the host's cores, and 75% of the host's memory.</p>
<p>All other options on the command line are passed on directly to autopkgtest-virt-qemu, so the reader is referred to its man page. For example, use <b>--ram-size</b> or <b>--cpus</b> to deviate from the 75% default mentioned above.</p>
<p>This will always boot an image in EFI mode. It will also always request a clean poweroff after a test (<b>--timeout-poweroff</b>), rather than the default of sending SIGTERM.</p>
<p>This utility assumes that the invoking user has all the necessary permissions required in order to effectively and efficiently operate the VM, most notably that the user has access to <i>/dev/kvm</i>. When in doubt, try running the script as root.</p> <h3>Synopsis:</h3>
<dl> 
 
<dd>virt/autopkgtest-virt-qemu+rocm <b>-h</b></dd> 
 
<dd>virt/autopkgtest-virt-qemu+rocm autopkgtest [...] <b>--</b> qemu+rocm [--gpu GPU] [options] image [ro-image ...]</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--gpu</b> GPU</dt> 
<dd>PCI slot ID of the GPU to pass through (eg: 09:00.0). Can used multiple times.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd># Create an image first</dd> 
 
<dd>$ sudo rocm-qemu-create unstable.img <br/> $ sudo chown $USER: unstable.img</dd> 
 
<dd># Run autopkgtests for src:rocrand, using packages from the Archive</dd> 
 
<dd>$ autopkgtest -B rocrand -- qemu+rocm unstable.img</dd> 
 
<dd># Like above, but limit to the GPU in slot 09:00.0</dd> 
 
<dd>$ autopkgtest -B rocrand -- qemu+rocm --gpu 09:00.0 unstable.img</dd>
</dl>
