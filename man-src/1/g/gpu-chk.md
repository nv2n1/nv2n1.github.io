---
title: "gpu-chk(1)"
name: "gpu-chk"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpu-chk/"
description: "gpu-chk – verifies if the user's environment is compatible with rickslab-gpu-utils"
---

<p>gpu-chk – verifies if the user's environment is compatible with rickslab-gpu-utils</p>
 <h2>SYNOPSIS</h2>
<pre><code>gpu-chk [--debug]
gpu-chk [--help | --about]</code></pre><h2>CONFIGURATION</h2>
<p>In order to get maximum capability of these utilities, you should be running with a kernel that provides support of the GPUs you have installed. If using AMD GPUs, installing the latest amdgpu driver package or the latest ROCm release, may provide additional capabilities. If you have Nvidia GPUs installed, nvidia-smi must also be installed in order for the utility reading of the cards to be possible. Writing to GPUs is currently only possible for AMD GPUs, and only with compatible cards and with the the AMD ppfeaturemask set to 0xfffd7fff. This can be accomplished by adding amdgpu.ppfeaturemask=0xfffd7fff to the GRUB_CMDLINE_LINUX_DEFAULT value in /etc/default/grub and executing sudo update-grub.</p>
 <h2>DESCRIPTION</h2>
<p><b>gpu-chk</b> will check the user environment for compatibility with rickslab-gpu-utils.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> --about</b></dt> 
<dd>Will display details about <b>gpu-chk.</b></dd> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>Display help text and exit.  </dd>
</dl> <h2>BUGS</h2>
<p>No known bugs. Please report any bugs/issues at https://github.com/Ricks-Lab/gpu-utils</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/4-amdgpu/">amdgpu</a></b>(4), <b><a href="/docs/linux/man/8-update-grub/">update-grub</a></b>(8), <b>gpu.ls</b>(1), <b>gpu.mon</b>(1), <b>gpu.plot</b>(1), <b>gpu.pac</b>(1)</p>
 <h2>AVAILABILITY</h2>
<p>The gpu-chk command is part of the rickslab-gpu-utils package and is available from https://github.com/Ricks-Lab/gpu-utils</p>
