---
title: "chcpu(8)"
name: "chcpu"
section: "8"
letter: "c"
url: "/docs/linux/man/8-chcpu/"
description: "chcpu – configure CPUs"
---

<p>chcpu – configure CPUs</p> <h2>SYNOPSIS</h2>
<p>chcpu -c|-d|-e|-g cpu-list</p><p>chcpu -p mode</p><p>chcpu -r|-h|-V</p><h2>DESCRIPTION</h2>
<p><b>chcpu</b> can modify the state of CPUs. It can enable or disable CPUs, scan for new CPUs, change the CPU dispatching <i>mode</i> of the underlying hypervisor, and request CPUs from the hypervisor (configure) or return CPUs to the hypervisor (deconfigure).</p>
<p>Some options have a <i>cpu-list</i> argument. Use this argument to specify a comma-separated list of CPUs. The list can contain individual CPU addresses or ranges of addresses. For example, <b>0,5,7,9-11</b> makes the command applicable to the CPUs with the addresses 0, 5, 7, 9, 10, and 11.</p> <h2>OPTIONS</h2>
<p><b>-c</b>, <b>--configure</b> <i>cpu-list</i></p>
<p>Configure the specified CPUs. Configuring a CPU means that the hypervisor takes a CPU from the CPU pool and assigns it to the virtual hardware on which your kernel runs.</p>
<p><b>-d</b>, <b>--disable</b> <i>cpu-list</i></p>
<p>Disable the specified CPUs. Disabling a CPU means that the kernel sets it offline.</p>
<p><b>-e</b>, <b>--enable</b> <i>cpu-list</i></p>
<p>Enable the specified CPUs. Enabling a CPU means that the kernel sets it online. A CPU must be configured, see <b>-c</b>, before it can be enabled.</p>
<p><b>-g</b>, <b>--deconfigure</b> <i>cpu-list</i></p>
<p>Deconfigure the specified CPUs. Deconfiguring a CPU means that the hypervisor removes the CPU from the virtual hardware on which the Linux instance runs and returns it to the CPU pool. A CPU must be offline, see <b>-d</b>, before it can be deconfigured.</p><p><b>chcpu -g</b> is not supported on IBM z/VM, CPUs are always in a configured state.</p>
<p>if <b>chcpu -g</b> is supported, any <b>disabled</b> CPUs should be <b>deconfigured</b> to inform the hypervisor that these CPUs won’t be used, avoiding potential performance penalties.</p> <p><b>-p</b>, <b>--dispatch</b> <i>mode</i></p>
<p>Set the CPU dispatching <i>mode</i> (polarization). This option has an effect only if your hardware architecture and hypervisor support CPU polarization. Available <i>modes</i> are:</p><p><b>horizontal</b></p>
<p>The workload is spread across all available CPUs.</p>
<p><b>vertical</b></p>
<p>The workload is concentrated on few CPUs.</p> <p><b>-r</b>, <b>--rescan</b></p>
<p>Trigger a rescan of CPUs. After a rescan, the Linux kernel recognizes the new CPUs. Use this option on systems that do not automatically detect newly attached CPUs.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXIT STATUS</h2>
<p><b>chcpu</b> has the following exit status values:</p>
<p><b>0</b></p>
<p>success</p>
<p><b>1</b></p>
<p>failure</p>
<p><b>64</b></p>
<p>partial success</p> <h2>AUTHORS</h2>
<p><i>Heiko Carstens</i> &lt;heiko.carstens@de.ibm.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright IBM Corp. 2011</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lscpu/">lscpu</a></b>(1)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>chcpu</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
