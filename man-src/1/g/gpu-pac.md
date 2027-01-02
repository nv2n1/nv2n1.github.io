---
title: "gpu-pac(1)"
name: "gpu-pac"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpu-pac/"
description: "gpu-pac – program and control compatible GPUs"
---

<p>gpu-pac – program and control compatible GPUs</p>
 <h2>SYNOPSIS</h2>
<pre><code>gpu-pac [--help | --about]
gpu-pac [--execute_pac] [--no_fan] [--force_write] [--debug] [--verbose]</code></pre><h2>DESCRIPTION</h2>
<p><b>gpu-pac</b> provides capability for Program and Control compatible GPUs with this utility. By default, the commands to be written to a GPU are written to a bash file for the user to inspect and run. If you have confidence, the <b>--execute_pac</b> option can be used to execute and then delete the saved bash file. Since the GPU device files are writable only by root, sudo is used to execute commands in the bash file, as a result, you will be prompted for credentials in the terminal where you executed <b>gpu-pac</b>. The <b>--no_fan</b> option can be used to eliminate fan details from the utility. The <b>--force_write</b> option can be used to force all configuration parameters to be written to the GPU. The default behavior is to only write changes. Finally, the <b>--verbose</b> option will result in informational messages to be displayed.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> --about</b></dt> 
<dd>Will display details about <b>gpu-pac<b>.</b></b></dd> 
<dt><b> --execute_pac</b></dt> 
<dd>Will execute a bash file created with commands written to the driver files to modify the operating conditions of the selected GPU/GPUs. The default behavior is to only create the bash files for the user to execute.</dd> 
<dt><b> --no_fan</b></dt> 
<dd>Will exclude fan information from the display and will not include fans in writing or resetting GPU operating conditions.</dd> 
<dt><b> --force_write</b></dt> 
<dd>Will result in all parameters being writen to the selected GPU/GPUs instead of the default behavior of only writing changes.</dd> 
<dt><b> --verbose</b></dt> 
<dd>Display informational messages generated during execution.</dd> 
<dt><b> --debug</b></dt> 
<dd>Will output additional useful debug/troubleshooting details to a log file.</dd> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>Display help text and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre><b>gpu-pac</b>
</pre>
<p>Will open a Gtk based user interface which will display current or default values for modifiable GPU operating parameters. The interface supports entry of new values for all compatible GPUs. The user can select to save or reset values for individual or all GPUs. It is suggested that <b>gpu-mon</b> be used to make sure the changes are made as expected.</p>
<p><b>gpu-pac --execute_pac</b></p>
<p> <br/> To simplify this process, the <b>--execute_pac</b> option can be specified to automate execution of the bash files. A message in the user interface will indicate if credentials are required in the original terminal window.</p>
<p><b>gpu-pac --force_write</b></p>
<p> <br/> With this option, all parameters will be written to the bash file, even if they are unchanged. This is useful in creating bash files used to put GPU's into a known state which is convenient for use in start up routines.</p> <h2>CONFIGURATION</h2>
<p>In order to get maximum capability of these utilities, you should be running with a kernel that provides support of the GPUs you have installed. If using AMD GPUs, installing the latest amdgpu driver package or the latest ROCm release, may provide additional capabilities. If you have Nvidia GPUs installed, nvidia-smi must also be installed in order for the utility reading of the cards to be possible. Writing to GPUs is currently only possible for AMD GPUs, and only with compatible cards and with the AMD ppfeaturemask set to 0xfffd7fff. This can be accomplished by adding amdgpu.ppfeaturemask=0xfffd7fff to the GRUB_CMDLINE_LINUX_DEFAULT value in /etc/default/grub and executing sudo update-grub.</p>
 <h2>FILES</h2>
<dl> 
<dt><b>/usr/share/misc/pci.ids</b></dt> 
<dd>The system list of all known PCI ID's (vendors, devices, classes and subclasses). It can be updated with the <b>update-pciids</b> command.</dd> 
<dt><b>/sys/class/drm/card*/device/pp_od_clk_voltage</b></dt> 
<dd>Special driver file for each AMD GPU required by some <b>rickslab-gpu-utils</b>.</dd> 
<dt><b>/etc/default/grub</b></dt> 
<dd>The grub defaults file where amdgpu.ppfeaturemask needs to be set.  </dd>
</dl> <h2>BUGS</h2>
<p>Known to not work well with Fiji ProDuo cards and will issue warning messages for Fiji Nano cards. The display of P-state masks is always the defaults, not the actual values. Please report any additional bugs/issues at https://github.com/Ricks-Lab/gpu-utils</p>
 <h2>SEE ALSO</h2>
<p><b>gpu-mon</b>(1), <b><a href="/docs/linux/man/4-amdgpu/">amdgpu</a></b>(4), <b><a href="/docs/linux/man/8-update-grub/">update-grub</a></b>(8), <b><a href="/docs/linux/man/8-update-pciids/">update-pciids</a></b>(8), <b><a href="/docs/linux/man/8-lspci/">lspci</a></b>(8)</p>
 <h2>AVAILABILITY</h2>
<p>The gpu-pac command is part of the rickslab-gpu-utils package and is available from https://github.com/Ricks-Lab/gpu-utils</p>
