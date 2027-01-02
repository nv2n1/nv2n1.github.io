---
title: "cgroup.conf(5)"
name: "cgroup-conf"
section: "5"
letter: "c"
url: "/docs/linux/man/5-cgroup-conf/"
description: "cgroup.conf – Slurm configuration file for the cgroup support"
---

<p>cgroup.conf – Slurm configuration file for the cgroup support</p>
 <h2>DESCRIPTION</h2>
<p><b>cgroup.conf</b> is an ASCII file which defines parameters used by Slurm's Linux cgroup related plugins. The file will always be located in the same directory as the <b>slurm.conf</b>.</p>
<p>Parameter names are case insensitive. Any text following a &quot;#&quot; in the configuration file is treated as a comment through the end of that line. Changes to the configuration file take effect upon restart of Slurm daemons, daemon receipt of the SIGHUP signal, or execution of the command &quot;scontrol reconfigure&quot; unless otherwise noted.</p>

<p>For general Slurm cgroups information, see the Cgroups Guide at &lt;https://slurm.schedmd.com/cgroups.html&gt;.</p>

<p>The following cgroup.conf parameters are defined to control the general behavior of Slurm cgroup plugins.</p>

<dl> 
<dt><b>CgroupMountpoint</b>=<i>PATH</i></dt> 
<dd>Only intended for development and testing. Specifies the <i>PATH</i> under which cgroup controllers should be mounted. The default <i>PATH</i> is /sys/fs/cgroup.</dd>
</dl>
<dl> 
<dt><b>CgroupPlugin</b>=<i>&lt;cgroup/v1|cgroup/v2|autodetect|disabled&gt;</i></dt> 
<dd>Specify the plugin to be used when interacting with the cgroup subsystem. Supported values are &quot;disabled&quot;, to completely disable any interaction with the cgroups, &quot;cgroup/v1&quot; which supports the legacy interface of cgroup v1, &quot;cgroup/v2&quot; for the unified cgroup2 architecture, and &quot;autodetect&quot; which tries to determine which cgroup version does your system provide. &quot;autodetect&quot; is useful to have a single configuration in clusters where nodes can have different cgroup versions. The default value is &quot;autodetect&quot; on linux, otherwise the default is &quot;disabled&quot;. <p>NOTE: cgroup/v1 plugin is deprecated and no new features will be added to it. It is recommended that you switch to cgroup/v2 at your earliest convenience.</p> </dd>
</dl>
<dl> 
<dt><b>CgroupSlice</b>=<i>SLICE_NAME</i></dt> 
<dd>Start slurmd and the slurmstepd scope in the specified slice. If starting slurmd with systemd, you should also add the Slice= property under the [Service] section of slurmd.service file. Changing this parameter requires to stop all the slurmstepd scopes in the node and restart slurmd. Applies only to cgroup v2. The default is system.slice.</dd>
</dl>
<dl> 
<dt><b>CgroupJobIdPaths</b>=<i>&lt;yes|no&gt;</i></dt> 
<dd>If configured to &quot;yes&quot; then job-level cgroup directories are named with the numeric job ID instead of with the SLUID (e.g. &quot;<i>/sys/fs/cgroup/system.slice/slurmstepd.scope/job_123/</i>&quot; instead of &quot;<i>/sys/fs/cgroup/system.slice/slurmstepd.scope/sEKNKTV3WPV500/</i>&quot;). This restores the pre-26.05 cgroup/v2 path layout and may be useful for sites with external tooling keyed on job IDs. Only applies to cgroup/v2. The default value is no.   </dd> 
<dt><b>SystemdTimeout</b>=<i>&lt;number&gt;</i></dt> 
<dd>On slow systems like virtual machines or when systemd is busy, it can take a lot of time to initialize and prepare the scope for slurmd during startup. Slurm will wait a maximum of this amount of time (in milliseconds) for the scope to be ready before failing. Only applies to cgroup/v2. The default is 1000 ms.</dd>
</dl>
<dl> 
<dt><b>IgnoreSystemd</b>=<i>&lt;yes|no&gt;</i></dt> 
<dd>Only for cgroup/v2 and for development and testing. It will avoid any call to dbus and contact with systemd, and instead will prepare all the cgroup hierarchy manually. This option is dangerous in systems with systemd since the cgroup can be modified by systemd and cause issues to jobs.</dd>
</dl>
<dl> 
<dt><b>IgnoreSystemdOnFailure</b>=<i>&lt;yes|no&gt;</i></dt> 
<dd>Only for cgroup/v2 and for development and testing. It has similar functionality to <b>IgnoreSystemd</b> but only in the case that a dbus call does not succeed.</dd>
</dl>
<dl> 
<dt><b>EnableControllers</b>=<i>&lt;yes|no&gt;</i></dt> 
<dd>Only for cgroup/v2 and generally for development, testing, when running on old kernels and/or old systemd versions (e.g. RHEL8, systemd &lt; 244) where not all the controllers are enabled in the cgroup tree. With this parameter, slurmd gets the available controllers from root's cgroup.controllers file (<b>CgroupMountPoint</b>, by default /sys/fs/cgroup/cgroup.controllers) and makes them available in all levels of the cgroup tree until it reaches Slurm's cgroup leaf.</dd>
</dl>
<dl> 
<dt><b>EnableExtraControllers</b>=<i>&lt;all|controller1[,controller2,...]&gt;</i></dt> 
<dd>This will enable extra controllers not natively used by Slurm in the job cgroup subtree. If combined with EnableControllers it will enable them in all the levels of the cgroup tree from the OS root cgroup. The controllers that can be enabled are io, pids, rdma, hugetlb and misc or all. If they do not exist in the system an error is logged. Only for cgroup/v2.</dd>
</dl> <h2>TASK/CGROUP PLUGIN</h2>
<p>The following cgroup.conf parameters are defined to control the behavior of this particular plugin:</p>

<dl> 
<dt><b>AllowedRAMSpace</b>=&lt;number&gt;</dt> 
<dd>Constrain the job/step cgroup RAM to this percentage of the allocated memory. The percentage supplied may be expressed as floating point number, e.g. 101.5. Sets the cgroup soft memory limit at the allocated memory size and then sets the job/step hard memory limit at the (AllowedRAMSpace/100) * allocated memory. If the job/step exceeds the hard limit, then it might trigger Out Of Memory (OOM) events (including oom-kill) which will be logged to kernel log ring buffer (dmesg in Linux). Setting AllowedRAMSpace above 100 may cause system Out of Memory (OOM) events as it allows job/step to allocate more memory than configured to the nodes. Reducing configured node available memory to avoid system OOM events is suggested. Setting AllowedRAMSpace below 100 will result in jobs receiving less memory than allocated and soft memory limit will set to the same value as the hard limit. Also see <b>ConstrainRAMSpace</b>. The default value is 100.</dd>
</dl>
<dl> 
<dt><b>AllowedSwapSpace</b>=&lt;number&gt;</dt> 
<dd>Constrain the job cgroup swap space to this percentage of the allocated memory. The default value is 0, which means that RAM+Swap will be limited to <b>AllowedRAMSpace</b>. The supplied percentage may be expressed as a floating point number, e.g. 50.5. If the limit is exceeded, the job steps will be killed and a warning message will be written to standard error. Also see <b>ConstrainSwapSpace</b>. <b>NOTE</b>: Setting AllowedSwapSpace to 0 does not restrict the Linux kernel from using swap space. To control how the kernel uses swap space, see <b>MemorySwappiness</b>.</dd>
</dl>
<dl> 
<dt><b>ConstrainCores</b>=&lt;yes|no&gt;</dt> 
<dd>If configured to &quot;yes&quot; then constrain allowed cores to the subset of allocated resources. This functionality makes use of the cpuset subsystem. Due to a bug fixed in version 1.11.5 of HWLOC, the task/affinity plugin may be required in addition to task/cgroup for this to function properly. The default value is &quot;no&quot;.</dd>
</dl>
<dl> 
<dt><b>ConstrainDevices</b>=&lt;yes|no&gt;</dt> 
<dd>If configured to &quot;yes&quot; then constrain the job's allowed devices based on GRES allocated resources. It uses the devices subsystem for that. The default value is &quot;no&quot;.</dd>
</dl>
<dl> 
<dt><b>ConstrainRAMSpace</b>=&lt;yes|no&gt;</dt> 
<dd>If configured to &quot;yes&quot; then constrain the job's RAM usage by setting the memory soft limit to the allocated memory and the hard limit to the allocated memory * <b>AllowedRAMSpace</b>. The default value is &quot;no&quot;, in which case the job's RAM limit will be set to its swap space limit if <b>ConstrainSwapSpace</b> is set to &quot;yes&quot;. CR_*_Memory must be set in slurm.conf for this parameter to take any effect. Also see <b>AllowedSwapSpace</b>, <b>AllowedRAMSpace</b> and <b>ConstrainSwapSpace</b>. <p><b>NOTE</b>: When using <b>ConstrainRAMSpace</b>, if the combined memory used by all processes in a step is greater than the limit, then the kernel will trigger an OOM event, killing one or more of the processes in the step. The step state will be marked as OOM, but the step itself will keep running and other processes in the step may continue to run as well. This differs from the behavior of <b>OverMemoryKill</b>, where the whole step will be killed/cancelled.</p> <p><b>NOTE</b>: When enabled, ConstrainRAMSpace can lead to a noticeable decline in per-node job throughout. Sites with high-throughput requirements should carefully weigh the tradeoff between per-node throughput, versus potential problems that can arise from unconstrained memory usage on the node. See &lt;https://slurm.schedmd.com/high_throughput.html&gt; for further discussion.</p> </dd>
</dl>
<dl> 
<dt><b>ConstrainSwapSpace</b>=&lt;yes|no&gt;</dt> 
<dd>If configured to &quot;yes&quot; then constrain the job's swap space usage. The default value is &quot;no&quot;. Note that when set to &quot;yes&quot; and ConstrainRAMSpace is set to &quot;no&quot;, <b>AllowedRAMSpace</b> is automatically set to 100% in order to limit the RAM+Swap amount to 100% of job's requirement plus the percent of allowed swap space. This amount is thus set to both RAM and RAM+Swap limits. This means that in that particular case, ConstrainRAMSpace is automatically enabled with the same limit as the one used to constrain swap space. CR_*_Memory must be set in slurm.conf for this parameter to take any effect. Also see <b>AllowedSwapSpace</b>.</dd>
</dl>
<dl> 
<dt><b>MaxRAMPercent</b>=<i>PERCENT</i></dt> 
<dd>Set an upper bound in percent of total RAM (configured RealMemory of the node) on the RAM constraint for a job. This will be the memory constraint applied to jobs that are not explicitly allocated memory by Slurm (i.e. Slurm's select plugin is not configured to manage memory allocations). The <i>PERCENT</i> may be an arbitrary floating point number. The default value is 100.</dd>
</dl>
<dl> 
<dt><b>MaxSwapPercent</b>=<i>PERCENT</i></dt> 
<dd>Set an upper bound (in percent of total RAM, configured RealMemory of the node) on the amount of RAM+Swap that may be used for a job. This will be the swap limit applied to jobs on systems where memory is not being explicitly allocated to job. The <i>PERCENT</i> may be an arbitrary floating point number between 0 and 100. The default value is 100.</dd>
</dl>
<dl> 
<dt><b>MemorySwappiness</b>=&lt;number&gt;</dt> 
<dd>Only for cgroup/v1. Configure the kernel's priority for swapping out anonymous pages (such as program data) verses file cache pages for the job cgroup. Valid values are between 0 and 100, inclusive. A value of 0 prevents the kernel from swapping out program data. A value of 100 gives equal priority to swapping out file cache or anonymous pages. If not set, then the kernel's default swappiness value will be used. <b>ConstrainSwapSpace</b> must be set to <b>yes</b> in order for this parameter to be applied.</dd>
</dl>
<dl> 
<dt><b>MinRAMSpace</b>=&lt;number&gt;</dt> 
<dd>Set a lower bound (in MiB) on the memory limits defined by <b>AllowedRAMSpace</b> and <b>AllowedSwapSpace</b>. This prevents accidentally creating a memory cgroup with such a low limit that slurmstepd is immediately killed due to lack of RAM. If this happens, cleanup will not be performed and temporary files, sockets and directories can remain in the node. The default limit is 30M.</dd>
</dl> <h2>PROCTRACK/CGROUP PLUGIN</h2>
<p>The following cgroup.conf parameters are defined to control the behavior of this particular plugin:</p>

<dl> 
<dt><b>SignalChildrenProcesses</b>=&lt;yes|no&gt;</dt> 
<dd>If configured to &quot;yes&quot;, then send signals (for cancelling, suspending, resuming, etc.) to all children processes in a job/step. Otherwise, only send signals to the parent process of a job/step. The default setting is &quot;no&quot;.</dd>
</dl> <h2>DISTRIBUTION-SPECIFIC NOTES</h2>
<p>Debian and derivatives (e.g. Ubuntu) usually exclude the memory and memsw (swap) cgroups by default. To include them, add the following parameters to the kernel command line: <b>cgroup_enable=memory swapaccount=1</b></p>
<p>This can usually be placed in /etc/default/grub inside the <b>GRUB_CMDLINE_LINUX</b> variable. A command such as update-grub must be run after updating the file.</p>
 <h2>EXAMPLE</h2>
<dl> 
<dt><b>/etc/slurm/cgroup.conf</b>:</dt> 
<dd>This example cgroup.conf file shows a configuration that enables the more commonly used cgroup enforcement mechanisms.</dd>
<dd> <pre>###
# Slurm cgroup support configuration file.
###
ConstrainCores=yes
ConstrainDevices=yes
ConstrainRAMSpace=yes
ConstrainSwapSpace=yes</pre>  </dd></dl>
<dl> 
<dt><b>/etc/slurm/slurm.conf</b>:</dt> 
<dd>These are the entries required in <b>slurm.conf</b> to activate the cgroup enforcement mechanisms. Make sure that the node definitions in your <b>slurm.conf</b> closely match the configuration as shown by &quot;<b>slurmd -C</b>&quot;. Either MemSpecLimit should be set or RealMemory should be defined with less than the actual amount of memory for a node to ensure that all system/non-job processes will have sufficient memory at all times. Sites should also configure <b>pam_slurm_adopt</b> to ensure users can not escape the cgroups via <b>ssh</b>.</dd>
<dd> <pre>###
# Slurm configuration entries for cgroups
###
ProctrackType=proctrack/cgroup
TaskPlugin=task/cgroup,task/affinity
JobAcctGatherType=jobacct_gather/cgroup #optional for gathering metrics
PrologFlags=Contain                     #X11 flag is also suggested</pre>  </dd></dl> <h2>COPYING</h2>
<p>Copyright (C) 2010-2012 Lawrence Livermore National Security. Produced at Lawrence Livermore National Laboratory (cf, DISCLAIMER). <br/> Copyright (C) 2010-2022 SchedMD LLC.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>slurm.conf</b>(5)</p>
