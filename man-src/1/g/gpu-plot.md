---
title: "gpu-plot(1)"
name: "gpu-plot"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpu-plot/"
description: "gpu-plot – continuously update and plot critical GPU parameters as a function of time"
---

<p>gpu-plot – continuously update and plot critical GPU parameters as a function of time</p>
 <h2>SYNOPSIS</h2>
<pre><code>gpu-plot [--help | --about]
gpu-plot [--no_fan] [--stdin] [--simlog] [--ltz] [--sleep N] [--debug] [--verbose]</code></pre><h2>DESCRIPTION</h2>
<p><b>gpu-plot</b> is a utility to continuously plot the trend of critical GPU parameters for all compatible GPUs. The <b>--sleep N</b> can be used to specify the update interval. The <b>gpu-plot</b> utility has 2 modes of operation. The default mode is to read the GPU driver details directly, which is useful as a standalone utility. The <b>--stdin</b> option causes <b>gpu-plot</b> to read GPU data from stdin. This is how <b>gpu-mon</b> produces the plot and can also be used to pipe your own data into the process. The <b>--simlog</b> option can be used with the <b>--stdin</b> when a monitor log file is piped as stdin. This is useful for troubleshooting and can be used to display saved log results. The <b>--ltz</b> option results in the use of local time instead of UTC. If you plan to run both <b>gpu-plot</b> and <b>gpu-mon</b>, then the <b>--plot</b> option of the <b>gpu-mon</b> utility should be used instead of both utilities in order reduce data reads by a factor of 2. Finally, the <b>--verbose</b> option will result in informational messages to be displayed.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> --about</b></dt> 
<dd>Will display details about <b>gpu-plot<b>.</b></b></dd> 
<dt><b> --ltz</b></dt> 
<dd>Use local time zone instead of UTC for displays and logging.</dd> 
<dt><b> --no_fan</b></dt> 
<dd>Will exclude fan information from the display. Useful with watercooled GPUs.</dd> 
<dt><b> --stdin</b></dt> 
<dd>Will read data from stdin. This is useful to display plots of a logfile save with <b>gpu-mon</b>.</dd> 
<dt><b> --simlog</b></dt> 
<dd>When used with the --stdin option, it will simulate the reading of data from the logfile at a rate define by <b>--sleep</b>.</dd> 
<dt><b> --sleep </b><i>N</i></dt> 
<dd>Specifies N, the number of seconds to sleep between updates.</dd> 
<dt><b> --verbose</b></dt> 
<dd>Display informational messages generated during execution.</dd> 
<dt><b> --debug</b></dt> 
<dd>Will output additional useful debug/troubleshooting details to a log file.</dd> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>Display help text and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre><b>gpu-plot --sleep 5 --ltz</b>
</pre>
<p>Will open a Gtk window that will display plots of operation parameters for all compatible GPU's that updates every 5s. Time stamps displayed will use local time zone.</p>
<p><b>cat <i>logfile</i> | <b>gpu-plot --stdin --simlog --sleep 1</b></b></p>
<p> <br/> Will open a Gtk window that will display plots of the GPU operation data in the specified <i>logfile</i> to simulate streamed data with a 1 sec interval.</p> <h2>CONFIGURATION</h2>
<p>In order to get maximum capability of these utilities, you should be running with a kernel that provides support of the GPUs you have installed. If using AMD GPUs, installing the latest amdgpu driver package or the latest ROCm release, may provide additional capabilities. If you have Nvidia GPUs installed, nvidia-smi must also be installed in order for the utility reading of the cards to be possible. Writing to GPUs is currently only possible for AMD GPUs, and only with compatible cards and with the AMD ppfeaturemask set to 0xfffd7fff. This can be accomplished by adding amdgpu.ppfeaturemask=0xfffd7fff to the GRUB_CMDLINE_LINUX_DEFAULT value in /etc/default/grub and executing sudo update-grub.</p>
 <h2>FILES</h2>
<dl> 
<dt><b>/usr/share/misc/pci.ids</b></dt> 
<dd>The system list of all known AMD PCI ID's (vendors, devices, classes and subclasses). It can be updated with the <b>update-pciids</b> command.</dd> 
<dt><b>/sys/class/drm/card*/device/pp_od_clk_voltage</b></dt> 
<dd>Special driver file for each AMD GPU required for some <b>rickslab-gpu-utils</b>.</dd> 
<dt><b>/etc/default/grub</b></dt> 
<dd>The grub defaults file where amdgpu.ppfeaturemask needs to be set.  </dd>
</dl> <h2>BUGS</h2>
<p>Known to not work well with Fiji ProDuo cards and will issue warning messages for Fiji Nano cards. Please report any additional bugs/issues at https://github.com/Ricks-Lab/gpu-utils</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cat/">cat</a></b>(1), <b>gpu-mon</b>(1) <b><a href="/docs/linux/man/4-amdgpu/">amdgpu</a></b>(4), <b><a href="/docs/linux/man/1-nvidia-smi/">nvidia-smi</a></b>(1), <b><a href="/docs/linux/man/8-update-grub/">update-grub</a></b>(8), <b><a href="/docs/linux/man/8-update-pciids/">update-pciids</a></b>(8), <b><a href="/docs/linux/man/8-lspci/">lspci</a></b>(8)</p>
 <h2>AVAILABILITY</h2>
<p>The gpu-plot command is part of the rickslab-gpu-utils package and is available from https://github.com/Ricks-Lab/gpu-utils</p>
