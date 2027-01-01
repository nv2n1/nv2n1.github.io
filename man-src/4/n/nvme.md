---
title: "nvme(4)"
name: "nvme"
section: "4"
letter: "n"
url: "/docs/linux/man/4-nvme/"
description: "nvme – NVM Express core driver"
---

<p><code>nvme</code> – NVM Express core driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into your kernel, place the following line in your kernel configuration file:</p><p>device nvme</p><p>Or, to load the driver as a module at boot, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>nvme_load="YES"</code></pre><p>Most users will also want to enable nvd(4) or nda(4) to expose NVM Express namespaces as disk devices which can be partitioned. Note that in NVM Express terms, a namespace is roughly equivalent to a SCSI LUN.</p><h2>DESCRIPTION</h2>
<p>The <code>nvme</code> driver provides support for NVM Express (NVMe) controllers, such as:</p>
<ul> <li>Hardware initialization</li> <li>Per-CPU IO queue pairs</li> <li>API for registering NVMe namespace consumers such as nvd(4) or nda(4)</li> <li>API for submitting NVM commands to namespaces</li> <li>Ioctls for controller and namespace configuration and management</li>
</ul>
<p>The <code>nvme</code> driver creates controller device nodes in the format /dev/nvmeX and namespace device nodes in the format /dev/nvmeXnsY. Note that the NVM Express specification starts numbering namespaces at 1, not 0, and this driver follows that convention.</p> <h2>CONFIGURATION</h2>
<p>By default, <code>nvme</code> will create an I/O queue pair for each CPU, provided enough MSI-X vectors and NVMe queue pairs can be allocated. If not enough vectors or queue pairs are available, nvme(4) will use a smaller number of queue pairs and assign multiple CPUs per queue pair.</p>
<p>To force a single I/O queue pair shared by all CPUs, set the following tunable value in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p> <pre>hw.nvme.per_cpu_io_queues=0</pre> <p>To assign more than one CPU per I/O queue pair, thereby reducing the number of MSI-X vectors consumed by the device, set the following tunable value in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p> <pre>hw.nvme.min_cpus_per_ioq=X</pre> <p>To force legacy interrupts for all <code>nvme</code> driver instances, set the following tunable value in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p> <pre>hw.nvme.force_intx=1</pre> <p>Note that use of INTx implies disabling of per-CPU I/O queue pairs.</p>
<p>To control maximum amount of system RAM in bytes to use as Host Memory Buffer for capable devices, set the following tunable:</p> <pre>hw.nvme.hmb_max</pre> <p>The default value is 5% of physical memory size per device.</p>
<p>The nvd(4) driver is used to provide a disk driver to the system by default. The nda(4) driver can also be used instead. The nvd(4) driver performs better with smaller transactions and few TRIM commands. It sends all commands directly to the drive immediately. The nda(4) driver performs better with larger transactions and also collapses TRIM commands giving better performance. It can queue commands to the drive; combine <code>BIO_DELETE</code> commands into a single trip; and use the CAM I/O scheduler to bias one type of operation over another. To select the nda(4) driver, set the following tunable value in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p> <pre>hw.nvme.verbose_cmd_dump=1</pre> <h2>SYSCTL VARIABLES</h2>
<p>The following controller-level sysctls are currently implemented:</p>
<dl> 
<dt><var>dev.nvme.0.num_cpus_per_ioq</var></dt> 
<dd>(R) Number of CPUs associated with each I/O queue pair.</dd> 
<dt><var>dev.nvme.0.int_coal_time</var></dt> 
<dd>(R/W) Interrupt coalescing timer period in microseconds. Set to 0 to disable.</dd> 
<dt><var>dev.nvme.0.int_coal_threshold</var></dt> 
<dd>(R/W) Interrupt coalescing threshold in number of command completions. Set to 0 to disable.</dd>
</dl>
<p>The following queue pair-level sysctls are currently implemented. Admin queue sysctls take the format of dev.nvme.0.adminq and I/O queue sysctls take the format of dev.nvme.0.ioq0.</p>
<dl> 
<dt><var>dev.nvme.0.ioq0.num_entries</var></dt> 
<dd>(R) Number of entries in this queue pair's command and completion queue.</dd> 
<dt><var>dev.nvme.0.ioq0.num_tr</var></dt> 
<dd>(R) Number of nvme_tracker structures currently allocated for this queue pair.</dd> 
<dt><var>dev.nvme.0.ioq0.num_prp_list</var></dt> 
<dd>(R) Number of nvme_prp_list structures currently allocated for this queue pair.</dd> 
<dt><var>dev.nvme.0.ioq0.sq_head</var></dt> 
<dd>(R) Current location of the submission queue head pointer as observed by the driver. The head pointer is incremented by the controller as it takes commands off of the submission queue.</dd> 
<dt><var>dev.nvme.0.ioq0.sq_tail</var></dt> 
<dd>(R) Current location of the submission queue tail pointer as observed by the driver. The driver increments the tail pointer after writing a command into the submission queue to signal that a new command is ready to be processed.</dd> 
<dt><var>dev.nvme.0.ioq0.cq_head</var></dt> 
<dd>(R) Current location of the completion queue head pointer as observed by the driver. The driver increments the head pointer after finishing with a completion entry that was posted by the controller.</dd> 
<dt><var>dev.nvme.0.ioq0.num_cmds</var></dt> 
<dd>(R) Number of commands that have been submitted on this queue pair.</dd> 
<dt><var>dev.nvme.0.ioq0.dump_debug</var></dt> 
<dd>(W) Writing 1 to this sysctl will dump the full contents of the submission and completion queues to the console.</dd>
</dl>
<p>In addition to the typical pci attachment, the <code>nvme</code> driver supports attaching to a ahci(4) device. Intel's Rapid Storage Technology (RST) hides the nvme device behind the AHCI device due to limitations in Windows. However, this effectively hides it from the FreeBSD kernel. To work around this limitation, FreeBSD detects that the AHCI device supports RST and when it is enabled. See ahci(4) for more details.</p> <h2>SEE ALSO</h2>
<p>nda(4), nvd(4), pci(4), nvmecontrol(8), disk(9)</p> <h2>HISTORY</h2>
<p>The <code>nvme</code> driver first appeared in FreeBSD 9.2.</p> <h2>AUTHORS</h2>
<p>The <code>nvme</code> driver was developed by Intel and originally written by Jim Harris &lt;<a href="mailto:jimharris@FreeBSD.org">jimharris@FreeBSD.org</a>&gt;, with contributions from Joe Golio at EMC.</p>
<p>This man page was written by Jim Harris &lt;<a href="mailto:jimharris@FreeBSD.org">jimharris@FreeBSD.org</a>&gt;.</p>
