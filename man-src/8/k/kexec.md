---
title: "kexec(8)"
name: "kexec"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kexec/"
description: "kexec – directly boot into a new kernel"
---

<p>kexec – directly boot into a new kernel</p> <h2>SYNOPSIS</h2>
<pre><code>/sbin/kexec [-v (--version)] [-f (--force)] [-x (--no-ifdown)] [-y (--no-sync)] [-l (--load)] [-p (--load-panic)] [-u (--unload)] [-e (--exec)] [-t (--type)] [--mem-min=addr] [--mem-max=addr]</code></pre><h2>DESCRIPTION</h2>
<p><b>kexec</b> is a system call that enables you to load and boot into another kernel from the currently running kernel. <b>kexec</b> performs the function of the boot loader from within the kernel. The primary difference between a standard system boot and a <b>kexec</b> boot is that the hardware initialization normally performed by the BIOS or firmware (depending on architecture) is not performed during a <b>kexec</b> boot. This has the effect of reducing the time required for a reboot.</p>
<p>Make sure you have selected <b>CONFIG_KEXEC=y</b> when configuring the kernel. The <b>CONFIG_KEXEC</b> option enables the <b>kexec</b> system call.</p> <h2>USAGE</h2>
<p>Using <b>kexec</b> consists of</p>

<p>(1) loading the kernel to be rebooted to into memory, and</p>
<p>(2) actually rebooting to the pre-loaded kernel.</p>
<p>To load a kernel, the syntax is as follows:</p>

<p><b>kexec</b> -l <i>kernel-image</i> --append=<i>command-line-options</i> --initrd=<i>initrd-image</i></p>
<p>where <i>kernel-image</i> is the kernel file that you intend to reboot to.</p>
<p>Insert the command-line parameters that must be passed to the new kernel into <i>command-line-options</i>. Passing the exact contents of /proc/cmdline into <i>command-line-options</i> is the safest way to ensure that correct values are passed to the rebooting kernel.</p>
<p>The optional <i>initrd-image</i> is the initrd image to be used during boot.</p>
<p>It's also possible to invoke <b>kexec</b> without an option parameter. In that case, kexec loads the specified kernel and then invokes <b><a href="/docs/linux/man/8-shutdown/">shutdown</a></b>(8). If the shutdown scripts of your Linux distribution support kexec-based rebooting, they then call <b>kexec</b> <i>-e</i> just before actually rebooting the machine. That way, the machine does a clean shutdown including all shutdown scripts.</p>
 <h2>EXAMPLE</h2>
<p>For example, if the kernel image you want to reboot to is <b>/boot/vmlinux</b>, the contents of /proc/cmdline is <b>root=/dev/hda1</b>, and the path to the initrd is <b>/boot/initrd</b>, then you would use the following command to load the kernel:</p>

<p><b>kexec</b> -l <b>/boot/vmlinux</b> --append=<b>root=/dev/hda1</b> --initrd=<b>/boot/initrd</b></p>
<p>After this kernel is loaded, assuming the user-space supports kexec-based rebooting, it can be booted to, with a clean shutdown, using the command:</p>

<p><b>reboot</b></p>
<p>Alternatively, it can also be booted to, without calling <a href="/docs/linux/man/8-shutdown/">shutdown</a>(8), with the command:</p>

<p><b>kexec</b> -e</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d (--debug)</b></dt> 
<dd>Enable debugging messages.</dd> 
<dt><b>-S (--status)</b></dt> 
<dd>Return 1 if the type (by default crash) is loaded, 0 if not. Can be used in conjuction with -l or -p to toggle the type. Note this option supersedes other options and it will <b>not load or unload the kernel.</b></dd> 
<dt><b>-e (--exec)</b></dt> 
<dd>Run the currently loaded kernel. Note that it will reboot into the loaded kernel without calling <a href="/docs/linux/man/8-shutdown/">shutdown</a>(8).</dd> 
<dt><b>-f (--force)</b></dt> 
<dd>Force an immediate <b>kexec</b> call, do not call <b><a href="/docs/linux/man/8-shutdown/">shutdown</a></b>(8) (contrary to the default action without any option parameter). This option performs the same actions like executing <i>-l</i> and <i>-e</i> in one call.</dd> 
<dt><b>-h (--help)</b></dt> 
<dd>Open a help file for <b>kexec</b>.</dd> 
<dt><b>--hotplug</b></dt> 
<dd>Setup kexec segments such that kernel can safely update them on CPU/Memory hot add/remove events. If this option is enabled, kernel does in-kernel update of kexec segments on CPU/Memory hot add/remove events, thus avoiding the need to reload kdump kernel.</dd> 
<dt><b>-i (--no-checks)</b></dt> 
<dd>Fast reboot, no memory integrity checks.</dd> 
<dt><b>-l (--load)</b><i> kernel</i></dt> 
<dd>Load the specified <i>kernel</i> into the current kernel.</dd> 
<dt><b>-p (--load-panic)</b></dt> 
<dd>Load the new kernel for use on panic.</dd> 
<dt><b>-t (--type=</b><i>type</i><b>)</b></dt> 
<dd>Specify that the new kernel is of this <i>type.</i></dd> 
<dt><b>-s (--kexec-file-syscall)</b></dt> 
<dd>Specify that the new KEXEC_FILE_LOAD syscall should be used exclusively. Ignored on XEN.</dd> 
<dt><b>-c (--kexec-syscall)</b></dt> 
<dd>Specify that the old KEXEC_LOAD syscall should be used exclusively.</dd> 
<dt><b>-a (--kexec-syscall-auto)</b></dt> 
<dd>Try the new KEXEC_FILE_LOAD syscall first and when it is not supported or the kernel does not understand the supplied image fall back to the old KEXEC_LOAD interface. <p>There is no one single interface that always works, so this is the default.</p> <p>KEXEC_FILE_LOAD is required on systems that use locked-down secure boot to verify the kernel signature. KEXEC_LOAD may be also disabled in the kernel configuration.</p> <p>KEXEC_LOAD is required for some kernel image formats and on architectures that do not implement KEXEC_FILE_LOAD.</p> </dd> 
<dt><b>-u (--unload)</b></dt> 
<dd>Unload the current <b>kexec</b> target kernel. If a capture kernel is being unloaded then specify -p with -u.</dd> 
<dt><b>-v (--version)</b></dt> 
<dd>Return the version number of the installed utility.</dd> 
<dt><b>-x (--no-ifdown)</b></dt> 
<dd>Shut down the running kernel, but restore the interface on reload.</dd> 
<dt><b>-y (--no-sync)</b></dt> 
<dd>Shut down the running kernel, but skip syncing the filesystems.</dd> 
<dt><b>--mem-min=</b><i>addr</i></dt> 
<dd>Specify the lowest memory address <i>addr</i> to load code into.</dd> 
<dt><b>--mem-max=</b><i>addr</i></dt> 
<dd>Specify the highest memory address <i>addr</i> to load code into.</dd> 
<dt><b>--entry=</b><i>addr</i></dt> 
<dd>Specify the jump back address. (0 means it's not jump back or preserve context)</dd> 
<dt><b>--load-preserve-context</b></dt> 
<dd>Load the new kernel and preserve context of current kernel during kexec.</dd> 
<dt><b>--load-jump-back-helper</b></dt> 
<dd>Load a helper image to jump back to original kernel.</dd> 
<dt><b>--reuseinitrd</b></dt> 
<dd>Reuse initrd from first boot.</dd> 
<dt><b>--print-ckr-size</b></dt> 
<dd>Print crash kernel region size, if available.   </dd>
</dl> <h2>SUPPORTED KERNEL FILE TYPES AND OPTIONS</h2>
<p><b>Beoboot-x86</b></p> <dl> 
<dt><b>--args-elf</b></dt> 
<dd>Pass ELF boot notes.</dd> 
<dt><b>--args-linux</b></dt> 
<dd>Pass Linux kernel style options.</dd> 
<dt><b>--real-mode</b></dt> 
<dd>Use the kernel's real mode entry point.</dd>
</dl> <p><b>elf-x86</b></p> <dl> 
<dt><b>--append=</b><i>string</i></dt> 
<dd>Append <i>string</i> to the kernel command line.</dd> 
<dt><b>--command-line=</b><i>string</i></dt> 
<dd>Set the kernel command line to <i>string</i>.</dd> 
<dt><b>--reuse-cmdline</b></dt> 
<dd>Use the command line from the running system. When a panic kernel is loaded, it strips the <i>crashkernel</i> parameter automatically. The <i>BOOT_IMAGE</i> parameter is also stripped.</dd> 
<dt><b>--initrd=</b><i>file</i></dt> 
<dd>Use <i>file</i> as the kernel's initial ramdisk.</dd> 
<dt><b>--ramdisk=</b><i>file</i></dt> 
<dd>Use <i>file</i> as the kernel's initial ramdisk.</dd>
</dl> <p><b>bzImage-x86</b></p> <dl> 
<dt><b>--append=</b><i>string</i></dt> 
<dd>Append <i>string</i> to the kernel command line.</dd> 
<dt><b>--command-line=</b><i>string</i></dt> 
<dd>Set the kernel command line to <i>string</i>.</dd> 
<dt><b>--reuse-cmdline</b></dt> 
<dd>Use the command line from the running system. When a panic kernel is loaded, it strips the <i>crashkernel</i> parameter automatically. The <i>BOOT_IMAGE</i> parameter is also stripped.</dd> 
<dt><b>--initrd=</b><i>file</i></dt> 
<dd>Use <i>file</i> as the kernel's initial ramdisk.</dd> 
<dt><b>--ramdisk=</b><i>file</i></dt> 
<dd>Use <i>file</i> as the kernel's initial ramdisk.</dd> 
<dt><b>--real-mode</b></dt> 
<dd>Use real-mode entry point.</dd>
</dl> <p><b>multiboot-x86</b></p> <dl> 
<dt><b>--command-line=</b><i>string</i></dt> 
<dd>Set the kernel command line to <i>string</i>.</dd> 
<dt><b>--reuse-cmdline</b></dt> 
<dd>Use the command line from the running system. When a panic kernel is loaded, it strips the <i>crashkernel</i> parameter automatically. The <i>BOOT_IMAGE</i> parameter is also stripped.</dd> 
<dt><b>--module=</b><i>mod arg1 arg2 ...</i></dt> 
<dd>Load module <i>mod</i> with command-line arguments <i>arg1 arg2 ...</i> This parameter can be specified multiple times.</dd>
</dl> <p><b>multiboot2-x86</b></p> <dl> 
<dt><b>--command-line=</b><i>string</i></dt> 
<dd>Set the kernel command line to <i>string</i>.</dd> 
<dt><b>--reuse-cmdline</b></dt> 
<dd>Use the command line from the running system. When a panic kernel is loaded, it strips the <i>crashkernel</i> parameter automatically. The <i>BOOT_IMAGE</i> parameter is also stripped.</dd> 
<dt><b>--module=</b><i>mod arg1 arg2 ...</i></dt> 
<dd>Load module <i>mod</i> with command-line arguments <i>arg1 arg2 ...</i> This parameter can be specified multiple times.</dd>
</dl> <p><b>elf-ppc64</b></p> <dl> 
<dt><b>--reuse-cmdline</b></dt> 
<dd>Use the kernel command line from the running system.</dd> 
<dt><b>--command-line=</b><i>string</i></dt> 
<dd>Set the kernel command line to <i>string.</i></dd> 
<dt><b>--append=</b><i>string</i></dt> 
<dd>Set the kernel command line to <i>string.</i></dd> 
<dt><b>--ramdisk=</b><i>file</i></dt> 
<dd>Use <i>file</i> as the initial RAM disk.</dd> 
<dt><b>--initrd=</b><i>file</i></dt> 
<dd>Use <i>file</i> as the initial RAM disk.</dd> 
<dt><b>--devicetreeblob=</b><i>file</i></dt> 
<dd>Specify device tree blob file. Not applicable while using --kexec-file-syscall.</dd> 
<dt><b>--dtb=</b><i>file</i></dt> 
<dd>Specify device tree blob file. Not applicable while using --kexec-file-syscall.</dd>
</dl>  <h2>ARCHITECTURE OPTIONS</h2>
<dl> 
<dt><b>--console-serial</b></dt> 
<dd>Enable the serial console.</dd> 
<dt><b>--console-vga</b></dt> 
<dd>Enable the VGA console.</dd> 
<dt><b>--elf32-core-headers</b></dt> 
<dd>Prepare core headers in ELF32 format.</dd> 
<dt><b>--elf64-core-headers</b></dt> 
<dd>Prepare core headers in ELF64 format.</dd> 
<dt><b>--reset-vga</b></dt> 
<dd>Attempt to reset a standard VGA device.</dd> 
<dt><b>--serial=</b><i>port</i></dt> 
<dd>Specify the serial <i>port</i> for debug output.</dd> 
<dt><b>--serial-baud=</b><i>baud_rate</i></dt> 
<dd>Specify the <i>baud rate</i> of the serial port.</dd> 
<dt><b>--dt-no-old-root</b></dt> 
<dd>Do not reuse old kernel root=&lt;device&gt; param while creating flatten device tree.</dd>
</dl>
