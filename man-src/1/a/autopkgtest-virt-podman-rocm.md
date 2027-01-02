---
title: "autopkgtest-virt-podman+rocm(1)"
name: "autopkgtest-virt-podman-rocm"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autopkgtest-virt-podman-rocm/"
description: "autopkgtest-virt-podman+rocm – autopkgtest-virt-podman+rocm"
---

<p>autopkgtest-virt-podman+rocm – autopkgtest-virt-podman+rocm</p> <h2>DESCRIPTION</h2>
<p>autopkgtest podman backend with support for AMD GPUs</p>
<p>This is a simple wrapper around autopkgtest-virt-podman that sets up the correct options to pass in devices and map necessary GIDs. All options on the command line are passed on directly to autopkgtest-virt-podman, so the reader is referred to its man page autopkgtest-virt-podman(1).</p> <h3>Synopsis:</h3>
<dl> 
 
<dd>virt/autopkgtest-virt-podman+rocm <b>-h</b></dd> 
 
<dd>virt/autopkgtest-virt-podman+rocm autopkgtest [...] <b>--</b> podman+rocm [options] image [-- extra podman-run args...]</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd># Create an image first, if needed</dd> 
 
<dd>$ rocm-podman-create -m http://10.1.2.3:9999/debian rocm/debian:unstable</dd> 
 
<dd># Run autopkgtests for src:rocrand, using packages from the Archive</dd> 
 
<dd>$ autopkgtest -B rocrand -- podman+rocm rocm/debian:unstable</dd>
</dl>
