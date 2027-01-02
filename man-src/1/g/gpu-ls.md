---
title: "gpu-ls(1)"
name: "gpu-ls"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpu-ls/"
description: "gpu-ls – display details about compatible GPU cards"
---

<p>gpu-ls – display details about compatible GPU cards</p>
 <h2>SYNOPSIS</h2>
<pre><code>gpu-ls [--short | --long | --raw | --table]
gpu-ls [--pstates | --ppm | --features | --clinfo]
gpu-ls [--no_markup] [--force_all] [--verbose] [--no_fan] [--debug]
gpu-ls [--help | --about]</code></pre><h2>DESCRIPTION</h2>
<p><b>gpu-ls</b> displays most relevant parameters for installed and compatible GPUs. The default behavior is to list relevant parameters by GPU. OpenCL platform information is added when the <b>--clinfo</b> option is used. A brief listing of key parameters is available with the <b>--short</b> command line option. A simplified table of current GPU state is displayed with the <b>--table</b> option. The <b>--no_fan</b> can be used to ignore fan settings. The <b>--pstate</b> option can be used to output the p-state table for each GPU instead of the list of basic parameters. The <b>--ppm</b> option is used to output the table of available power/performance modes instead of basic parameters. The <b>--features</b> option is used to output the table of amdgpu pp features and their status instead of basic parameters. The <b>--force_all</b> option will result in the attempt read of all of the sensors defined in <b>rickslab-gpu-utils</b>. The <b>--raw</b> option will attempt to read all possible driver files and display a lightly formatted version of the results. Finally, the <b>--verbose</b> option will result in informational messages to be displayed. By default, output data is formatted and color coded, so the <b>--no_markup</b> option can be specified to get plain text.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b> --about</b></dt> 
<dd>Will display details about <b>gpu-ls<b>.</b></b></dd> 
<dt><b> --short</b></dt> 
<dd>Will display short list of key descriptive parameters for each installed GPU.</dd> 
<dt><b> --long</b></dt> 
<dd>Will display long list of descriptive parameters and all of output for <b>ppm</b>, <b>pstate</b>, <b>features</b>, and <b>clinfo</b> reports for each installed GPU.</dd> 
<dt><b> --table</b></dt> 
<dd>Will display table of basic GPU parameters.</dd> 
<dt><b> --raw</b></dt> 
<dd>Will display a summary from the reading of all driver files, evening those not used by <b>rickslab-gpu-utils</b>. The output will indicate which sensors are used and the contents of all driver files that are readable.</dd> 
<dt><b> --ppm</b></dt> 
<dd>Will display descriptions of available power performance modes.</dd> 
<dt><b> --pstates</b></dt> 
<dd>Will display P-state table for system and memory clocks.</dd> 
<dt><b> --features</b></dt> 
<dd>Will display PP Features table that gives details of driver feature status.</dd> 
<dt><b> --clinfo</b></dt> 
<dd>If the clinfo package is installed, openCL details will be included in the output for each compatible GPU.</dd> 
<dt><b> --no_fan</b></dt> 
<dd>Will exclude fan information from the display. Useful with water cooled GPUs.</dd> 
<dt><b> --no_markup</b></dt> 
<dd>Outputs plain text instead of color formatted text.</dd> 
<dt><b> --force_all</b></dt> 
<dd>Forces the read of all configured sensors and includes a summary of sensors that could not be read.</dd> 
<dt><b> --verbose</b></dt> 
<dd>Display informational messages generated during execution.</dd> 
<dt><b> --debug</b></dt> 
<dd>Will output additional useful debug/troubleshooting details to a log file.</dd> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>Display help text and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre><b>gpu-ls</b>
</pre>
<p>This will display the basic parameters for all compatible GPUs. These include device ID, GPU frequency/voltage control type, decoded device ID, card model, short card model, display card model, card number, card path, PCIe ID, driver, vBIOS version, HWmon path, current power, power cap, power cap range, fan enable, fan PWM mode, current fan PWM, current fan speed, fan target speed, fan speed range, fan PWM range, current temp, critical temp, current VddGF, Vddc range, current GPU loading, memory details, link speed, link width, current Sclk p-state, current Sclk frequency, Sclk range, current Mclk p-state, current Mclk frequency, Mclk range, power performance mode, and power force performance level.</p>
<p><b>gpu-ls --short --verbose</b></p>
<p> <br/> This will produce a short list of key descriptive parameters for each installed GPU. Informational messages on utility execution will be displayed before the GPU summary output.</p>
<p><b>gpu-ls --clinfo</b></p>
<p> <br/> In addition to the basic parameters, openCL parameters are also displayed for each compatible GPU. This option is dependent on the installation of <b>clinfo</b>.</p>
<p><b>gpu-ls --ppm</b></p>
<p> <br/> Instead of the basic parameters, a table of power/performance modes is displayed.</p>
<p><b>gpu-ls --pstates</b></p>
<p> <br/> Instead of the basic parameters, a table of power states or curve points is displayed.</p>
<p><b>gpu-ls --raw</b></p>
<p> <br/> This option will probe all possible driver files and display a summary that shows the results of reading the files. If the driver file used by the utility, then the utility keyword and description will be included in the output colored green. Details read from each file are displayed in cyan.</p> <h2>CONFIGURATION</h2>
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
<p><b>clinfo</b>(1), <b><a href="/docs/linux/man/4-amdgpu/">amdgpu</a></b>(4), <b><a href="/docs/linux/man/1-nvidia-smi/">nvidia-smi</a></b>(1), <b><a href="/docs/linux/man/8-update-grub/">update-grub</a></b>(8), <b><a href="/docs/linux/man/8-update-pciids/">update-pciids</a></b>(8), <b><a href="/docs/linux/man/8-lspci/">lspci</a></b>(8)</p>
 <h2>AVAILABILITY</h2>
<p>The gpu-ls command is part of the rickslab-gpu-utils package and is available from https://github.com/Ricks-Lab/gpu-utils</p>
