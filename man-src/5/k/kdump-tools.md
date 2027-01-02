---
title: "kdump-tools(5)"
name: "kdump-tools"
section: "5"
letter: "k"
url: "/docs/linux/man/5-kdump-tools/"
description: "kdump-tools.conf – configuration file for the kdump-tools init script"
---

<p>kdump-tools.conf – configuration file for the kdump-tools init script</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>/etc/default/kdump-tools</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>kdump-tools</b> manages the kdump feature of the Linux kernel. The <i>/etc/default/kdump-tools</i> file contains local configuration settings of kdump.</p>
<p>This file is sourced into a shell script, so it's format should be consistent with shell scripting.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>USE_KDUMP</b></dt> 
<dd>Controls whether or not <b>kdump-tools</b> will take any action. If not set or 0, the <b>kdump-tools</b> init script will not run.</dd> 
<dt><b>KDUMP_KERNEL</b></dt> 
<dd>A full pathname to a kdump kernel (the kernel that is kexec'd at crash time in a reserved memory area, exposing the old kernel's memory for dumping). If not set, <b>kdump-config</b> will use the boot kernel as the kdump kernel if it is relocatable; otherwise you must set <b>KDUMP_KERNEL</b> in order for <b>kdump-tools</b> to work.</dd> 
<dt><b>KDUMP_INITRD</b></dt> 
<dd>A full pathname to the kdump initrd (if used). If <i>KDUMP_KERNEL</i> is set and <i>KDUMP_INITRD</i> is not set, a warning message will be printed, and an initrd will not be used.</dd> 
<dt><b>KDUMP_INITRD_GENERATOR</b></dt> 
<dd>Selects the tool used to build the kdump capture initrd. If unset or set to <i>auto</i>, the capture initrd is built with <b>dracut</b> when it is installed, and with <b>mkinitramfs</b> from initramfs-tools otherwise. Set it to <i>dracut</i> or <i>initramfs-tools</i> to force a specific generator regardless of what is installed.</dd> 
<dt><b>KDUMP_COREDIR</b></dt> 
<dd>Full path to a directory where the vmcore will be saved. Date stamped subdirectories are created each time a vmcore file is processed. If not set, <i>/var/crash</i> will be used.</dd> 
<dt><b>KDUMP_FAIL_CMD</b></dt> 
<dd>This variable specifies a command to run if the vmcore save fails. If not set, no special action is taken.</dd> 
<dt><b>KDUMP_DUMP_DMESG</b></dt> 
<dd>This variable controls if the dmesg buffer is dumped. If not set or set to 1, the dmesg buffer is dumped. If set to 0, the dmesg buffer is not dumped.</dd> 
<dt><b>KDUMP_NUM_DUMPS</b></dt> 
<dd>This variable specifies how many dump files should be kept on the local machine. If not set or set to 0, no special action is taken. If set to &gt;1 and there are too many dump files on the machine, older dumps are removed. The cleanup action is only taken after a successful dump. This variable is ignored if remote dumping is enabled.</dd> 
<dt><b>MAKEDUMP_ARGS</b></dt> 
<dd>Extra arguments passed to <b><a href="/docs/linux/man/8-makedumpfile/">makedumpfile</a></b>(8). If not set, “<i>-c -d 31</i>” will be used. This tells makedumpfile to use compression, and reduce the corefile to in-use kernel pages only. See <b><a href="/docs/linux/man/8-makedumpfile/">makedumpfile</a></b>(8) for details.</dd> 
<dt><b>KDUMP_KEXEC_ARGS</b></dt> 
<dd>Additional arguments to the kexec command used to load the kdump kernel.</dd> 
<dt><b>KDUMP_CMDLINE</b></dt> 
<dd>Normally, the current kernel commandline is obtained from <i>/proc/cmdline</i>. Set this variable to override <i>/proc/cmdline</i>.</dd> 
<dt><b>KDUMP_CMDLINE_APPEND</b></dt> 
<dd>Additional arguments to append to the command line for the kdump kernel. If not set, “<i>reset_devices systemd.unit=kdump-tools-dump.service nr_cpus=1</i>” will be used.</dd> 
<dt><b>SSH</b></dt> 
<dd>username and hostname of the remote server that will receive the dump and dmesg files. <i>username@hostname</i> format must be used.</dd> 
<dt><b>SSH_KEY</b></dt> 
<dd>Full path of the ssh private key to be used to login to the remote server. Use “<i>kdump-config propagate</i>” to send the public key to the remote server. If not set, the default <i>/root/.ssh/kdump_id_rsa</i> will be used</dd> 
<dt><b>HOSTTAG</b></dt> 
<dd>Select if hostname of IP address will be used as a prefix to the timestamped directory when sending files to the remote server. If not set, “<i>ip</i>” will be used.</dd> 
<dt><b>NFS</b></dt> 
<dd>Hostname and mount point of the NFS server configured to receive the crash dump. The syntax must be HOSTNAME:MOUNTPOINT (e.g. <i>remote:/var/crash</i> )</dd>
</dl> <h2>USAGE</h2>
<p><b>kdump-tools</b> is as automated as can be at this point but there are some prerequisites to using it. Additionally, some manual configuration is still required.</p>
<p>By default, kernel dumps are stored locally on the system. <b>kdump-tools</b> can be configured to store the kernel dumps on a remote server accessible through the network.</p> <h3>Manual Configuration</h3>
<dl> 
<dt>1.</dt> 
<dd><b>USE_KDUMP</b> is set to 0 by default. To enable <b>kdump-tools</b>, edit the <i>/etc/default/kdump-tools</i> configuration file and set <b>USE_KDUMP=1</b>.</dd> 
<dt>2.</dt> 
<dd><b>Kernel Command line parameters</b> - the kernel must be booted with a <i>crashkernel</i>= command line parameter. Some example crashkernel parameters: <pre>    ia64:       <i>crashkernel=384M</i>
    x86:        <i>crashkernel=128M</i>
    x86_64:     <i>crashkernel=256M</i></pre> <p>Some users may also want to add <i>nmi_watchdog=1</i> on certain systems. The nmi watchdog will cause the kernel to panic (and kdump) if a system hang is detected.</p> <p>The kernel command line parameter is generally set in one of these files: <i>/etc/default/grub</i>, <i>/boot/grub/menu.lst</i>, <i>/etc/elilo.conf</i>, or <i>/etc/lilo.conf</i>. If the command line parameter is changed, a reboot is required in order for it to take effect.</p> </dd> 
<dt>3.</dt> 
<dd><b>Architectural considerations</b></dd>
</dl> <dl> 
<dt>A)</dt> 
<dd><b>x86 &amp;&amp; PAE &amp;&amp; memory &gt; 4 Gigabytes</b> - use <i>KDUMP_KEXEC_ARGS=&quot;--elf64-core-headers&quot;</i></dd> 
<dt>B)</dt> 
<dd><b>x86 and x86_64</b> - Some systems can take advantage of the nmi watchdog. Add <i>nmi_watchdog=1</i> to the boot commandline to turn on the watchdog. The nmi interrupt will call panic if activated.</dd> 
<dt>C)</dt> 
<dd><b>ia64</b> - Some systems may need <i>KDUMP_KEXEC_ARGS=&quot;--noio&quot;</i>. Use this if the system hangs after a panic, but before the kdump kernel begins to boot.</dd>
</dl> <h3>Networked kernel dump Configuration</h3>
<dl> 
<dt>1.</dt> 
<dd>Either use <b>SSH</b> or <b>NFS</b> to choose which protocol to use to remotely access the target server.</dd> 
<dt>2</dt> 
<dd>For <b>SSH</b> <i>username@hostname</i> needs to be provided along with an appropriate <b>SSH_KEY</b> definition or use “<i>kdump-config propagate</i>” to propagate a new default ssh key.</dd> 
<dt>3</dt> 
<dd>For <b>NFS</b> the remote server name must be provided along with the directory where files are to be copied.</dd>
</dl> <h3>Prerequisites</h3>
<dl> 
<dt>1.</dt> 
<dd><b>Boot Kernel Configuration</b> - The boot kernel must be configured with <i>CONFIG_KEXEC=y</i> and, if it is also to be used as the kdump kernel, <i>CONFIG_CRASHDUMP=y</i>. <p>For ia64, only makedumpfile level 1 will work if the memory model selected is <i>CONFIG_DISCONTIG</i>. <i>CONFIG_SPARSEMEM</i> is recommended instead.</p> </dd> 
<dt>2.</dt> 
<dd><b>Kdump Kernel Configuration</b> - The kdump kernel must be relocated or relocatable. ia64 is relocatable by default, but x86, x86_64, and powerpc must be built with <i>CONFIG_RELOCATABLE=y</i>. Other architectures may require a predermined start location via <i>CONFIG_PHYSICAL_START</i>. If the boot kernel is relocatable, <b>kdump-tools</b> will automatically use that kernel. Otherwise, a relocatable or relocated kernel will need to be provided. The kdump kernel can be specified in the <i>/etc/default/kdump-tools</i> file. Set the <b>KDUMP_KERNEL</b> variable and if necessary the <b>KDUMP_INITRD</b> variable to point to the provided kernel and its initrd. <p>The kdump kernel must be configured with: <b>CONFIG_CRASH_DUMP=y</b></p> </dd>
</dl> <h2>SYSCTLS</h2>
<p>Currently kdump-tools automatically sets the kernel sysctl for panic on oops, in order to collect a dump in this case. If the users want more panic triggers, like panic on OOM, or when a NMI is detected, it's recommended that they edit the sysctl configuration files (/etc/sysctl.conf or files on /etc/sysctl.d) in order to do so, and/or apply the sysctl settings with sysctl tool.</p> <h3>Sysctl handling *during a kdump*</h3>
<p>kdump-tools allows users to configure sysctls overrides on kdump environment; this is specially useful to prevent sysctls from the regular boot to mess with the resource-impaired kdump environment.</p>
<p>The mechanism is restricted to kdump boot and will not affect regular boots. In order to add overrides, user should edit the file <i>/etc/kdump/sysctl.conf.</i></p>
<p>By default, hugepages overrides are set and is highly recommended to keep them in the file, to prevent kdump out-of-memory conditions.</p> <h2>EXAMPLES</h2>
<p>Use this option on x86 systems with PAE and more than 4 gig of memory:</p>
<p>KDUMP_KEXEC_ARGS=&quot;--elf64-core-headers&quot;</p>
<p>This option starts a shell if <b>kdump-tools</b> cannot save the vmcore file:</p>
<p>KDUMP_FAIL_CMD=&quot;/bin/bash; reboot -f&quot;</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/init.d/kdump-tools</i></dt> 
<dd>an init script to automatically load a kdump kernel, or save a vmcore and reboot.</dd> 
<dt><i>/etc/default/kdump-tools</i></dt> 
<dd>the <b>kdump-tools</b> configuration file</dd> 
<dt><i>/etc/kdump/sysctl.conf</i></dt> 
<dd>kdump-tools sysctl override file</dd> 
<dt><i>/var/crash/kernel_link</i></dt> 
<dd>a link to the current debug kernel</dd> 
<dt><i>/var/crash/kexec_cmd</i></dt> 
<dd>the last kexec_cmd executed by <b>kdump-config</b></dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>See <b>kdump-config</b>(8) for explanations of various error messages.</p> <h2>SEE ALSO</h2>
<p><i>/usr/share/doc/kdump-tools/README</i> <br/> <i>/usr/share/doc/kdump-tools/README.Debian</i> <br/> <b>kdump-config</b>(8), <b><a href="/docs/linux/man/8-kexec/">kexec</a></b>(8), <b><a href="/docs/linux/man/8-sysctl/">sysctl</a></b>(8), <b><a href="/docs/linux/man/8-makedumpfile/">makedumpfile</a></b>(8), <b><a href="/docs/linux/man/8-crash/">crash</a></b>(8), <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1),</p> <h2>AUTHOR</h2>
<p>Terry Loftin &lt;terry.loftin@hp.com&gt;</p>
