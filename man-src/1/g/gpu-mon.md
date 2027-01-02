---
title: "gpu-mon(1)"
name: "gpu-mon"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpu-mon/"
description: "gpu-mon – continuously update a table with the state of all compatible GPUs"
---

<p>gpu-mon – continuously update a table with the state of all compatible GPUs</p>
 <h2>SYNOPSIS</h2>
<pre><code>gpu-mon [--help | --about]
gpu-mon [--gui] [--no_fan] [--plot] [--ltz] [--sleep N] [--debug] [--pdebug] [--verbose"]"</code></pre><h2>DESCRIPTION</h2>
<p><b>gpu-mon</b> displays the current state of all compatible GPUs. The default behavior is to continuously update a text based table in the current window until Ctrl-C is pressed. With the <b>--gui</b> option, a table of relevant parameters will be updated in a Gtk window. You can specify the delay between updates with the <b>--sleep N</b> option where N is an integer &gt; zero that specifies the number of seconds to sleep between updates. The <b>--no_fan</b> option can be used to disable the reading and display of fan information. The <b>--log</b> option is used to write all monitor data to a psv log file. When writing to a log file, the utility will indicate this in red at the top of the window with a message that includes the log file name. The <b>--plot</b> will display a plot of critical GPU parameters which updates at the specified <b>--sleep N</b> interval. If you need both the plot and monitor displays, then using the <b>--plot</b> option is preferred over running both tools as a single read of the GPUs is used to update both displays. The <b>--ltz</b> option results in the use of local time instead of UTC. Finally, the <b>--verbose</b> option will result in informational messages to be displayed.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> --about</b></dt> 
<dd>Will display details about <b>gpu-mon<b>.</b></b></dd> 
<dt><b> --gui</b></dt> 
<dd>The table of relevant parameters will be updated in a Gtk window instead of a text table in the terminal window.</dd> 
<dt><b> --log</b></dt> 
<dd>Write all mon data to a logfile. The real-time display will indicate that logging is enabled and will show the filename used.</dd> 
<dt><b> --ltz</b></dt> 
<dd>Use local time zone instead of UTC for displays and logging.</dd> 
<dt><b> --no_fan</b></dt> 
<dd>Will exclude fan information from the display. Useful with water cooled GPUs.</dd> 
<dt><b> --pdebug</b></dt> 
<dd>Will enable debug output for the <b>gpu-plot</b> plotting utility.</dd> 
<dt><b> --plot</b></dt> 
<dd>Open and write to, <b>gpu-plot</b>, the gpu-util plotting utility.</dd> 
<dt><b> --sleep </b><i>N</i></dt> 
<dd>Specifies N, the number of seconds to sleep between updates.</dd> 
<dt><b> --verbose</b></dt> 
<dd>Display informational messages generated during execution.</dd> 
<dt><b> --debug</b></dt> 
<dd>Will output additional useful debug/troubleshooting details to a log file.</dd> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>Display help text and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre><b>gpu-mon --sleep 5 --log</b>
</pre>
<p>Will display a continuously updating table of GPU operating parameters updating with an interval of 5 sec. All parameters will be written to a logfile which will be indicated in the table. The displayed parameters include GPU model, GPU and memory load percentage, power, power cap, energy consumption, temperature, voltage (not available for NV), fan speed, Sclk frequency/p-state, Mclk frequency/pstate, and performance mode. Updating of the table will continue until ctrl-c is pressed.</p>
<p><b>gpu-mon --gui</b></p>
<p> <br/> Will open a new Gtk window and display basic parameters updated with the default interval.</p>
<p><b>gpu-mon --plot</b></p>
<p> <br/> Will open 2 new Gtk windows. One will display the basic parameters and the second will display a continuously updating plot of these parameters. It is suggested that this method be used if both displays are desired, instead of executing both <b>gpu-mon</b> and <b>gpu-plot</b> as the later will result in twice the reads of GPU data.</p> <h2>CONFIGURATION</h2>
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
<p>Known to not work well with Fiji ProDuo cards and will issue warning messages for Fiji Nano cards. Please report any additional bugs/issues at https://github.com/Ricks-Lab/gpu-utils</p>
 <h2>SEE ALSO</h2>
<p><b>gpu-plot</b>(1), <b><a href="/docs/linux/man/4-amdgpu/">amdgpu</a></b>(4), <b><a href="/docs/linux/man/1-nvidia-smi/">nvidia-smi</a></b>(1), <b><a href="/docs/linux/man/8-update-grub/">update-grub</a></b>(8), <b><a href="/docs/linux/man/8-update-pciids/">update-pciids</a></b>(8), <b><a href="/docs/linux/man/8-lspci/">lspci</a></b>(8)</p>
 <h2>AVAILABILITY</h2>
<p>The gpu-mon command is part of the rickslab-gpu-utils package and is available from https://github.com/Ricks-Lab/gpu-utils</p>
