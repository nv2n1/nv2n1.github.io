---
title: "kexec(8)"
name: "kexec"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kexec/"
description: "kexec – directly boot into a new kernel"
---

<p>kexec &#8211; directly boot into a new kernel</p>
<h2>Synopsis</h2>
<p><code>/sbin/kexec</code> <code>[-v (--version)] [-f (--force)] [-x (--no-ifdown)] [-y (--no-sync)] [-l (--load)] [-p (--load-panic)] [-u (--unload)] [-e (--exec)] [-t (--type)]</code> <code>[--mem-min=</code><i>addr</i><code>]</code> <code>[--mem-max=</code><i>addr</i><code>]</code> </p>
<h2>Description</h2>
<p><code>kexec</code> is a system call that enables you to load and boot into another kernel from the currently running kernel. <code>kexec</code> performs the function of the boot loader from within the kernel. The primary difference between a standard system boot and a <code>kexec</code> boot is that the hardware initialization normally performed by the BIOS or firmware (depending on architecture) is not performed during a <code>kexec</code> boot. This has the effect of reducing the time required for a reboot. </p>
<p> Make sure you have selected <code>CONFIG_KEXEC=y</code> when configuring the kernel. The <code>CONFIG_KEXEC</code> option enables the <code>kexec</code> system call.</p>
<h2>Usage</h2>
<p>Using <code>kexec</code> consists of </p>
<dl>
<dd>(1) loading the kernel to be rebooted to into memory, and</dd></dl>
<dl>
<dd>(2) actually rebooting to the pre-loaded kernel.</dd></dl>
<p> To load a kernel, the syntax is as follows: </p>
<dl>
<dd><code>kexec</code> -l&nbsp;<i>kernel-image</i> &#8211;append=<i>command-line-options</i> &#8211;initrd=<i>initrd-image</i></dd></dl>
<p> where <i>kernel-image</i> is the kernel file that you intend to reboot to. </p>
<p> Insert the command-line parameters that must be passed to the new kernel into <i>command-line-options</i>. Passing the exact contents of /proc/cmdline into <i>command-line-options</i> is the safest way to ensure that correct values are passed to the rebooting kernel. </p>
<p> The optional <i>initrd-image</i> is the initrd image to be used during boot. </p>
<p> It&#8217;s also possible to invoke <code>kexec</code> without an option parameter. In that case, kexec loads the specified kernel and then invokes <code><a href="/docs/linux/man/8-shutdown/">shutdown</a></code>(8). If the shutdown scripts of your Linux distribution support kexec-based rebooting, they then call <code>kexec</code> <i>-e</i> just before actually rebooting the machine. That way, the machine does a clean shutdown including all shutdown scripts.</p>
<h2>Example</h2>
<p>For example, if the kernel image you want to reboot to is <code>/boot/vmlinux</code>, the contents of /proc/cmdline is <code>root=/dev/hda1</code>, and the path to the initrd is <code>/boot/initrd</code>, then you would use the following command to load the kernel:</p>
<dl>
<dd><code>kexec</code> -l&nbsp;<code>/boot/vmlinux</code> &#8211;append=<code>root=/dev/hda1</code>&nbsp;&#8211;initrd=<code>/boot/initrd</code></dd></dl>
<p> After this kernel is loaded, it can be booted to at any time using the command:</p>
<dl>
<dd><code>kexec</code>&nbsp;-e</dd></dl>
<h2>Options</h2>
<dl>
<dt><code>-d&nbsp;(--debug)</code></dt>
<dd>Enable debugging messages.</dd>
<dt><code>-e&nbsp;(--exec)</code></dt>
<dd>Run the currently loaded kernel. Note that it will reboot into the loaded kernel without calling <a href="/docs/linux/man/8-shutdown/">shutdown</a>(8).</dd>
<dt><code>-f&nbsp;(--force)</code></dt>
<dd>Force an immediate <code>kexec</code> call, do not call <code><a href="/docs/linux/man/8-shutdown/">shutdown</a></code>(8) (contrary to the default action without any option parameter). This option performs the same actions like executing <i>-l</i> and <i>-e</i> in one call.</dd>
<dt><code>-h&nbsp;(--help)</code></dt>
<dd>Open a help file for <code>kexec</code>.</dd>
<dt><code>-l&nbsp;(--load)</code><i>&nbsp;kernel</i></dt>
<dd>Load the specified <i>kernel</i> into the current kernel.</dd>
<dt><code>-p&nbsp;(--load-panic)</code></dt>
<dd>Load the new kernel for use on panic.</dd>
<dt><code>-t&nbsp;(--type=</code><i>type</i><code>)</code></dt>
<dd>Specify that the new kernel is of this <i>type.</i></dd>
<dt><code>-u&nbsp;(--unload)</code></dt>
<dd>Unload the current <code>kexec</code> target kernel. If a capture kernel is being unloaded then specify -p with -u.</dd>
<dt><code>-v&nbsp;(--version)</code></dt>
<dd>Return the version number of the installed utility.</dd>
<dt><code>-x&nbsp;(--no-ifdown)</code></dt>
<dd>Shut down the running kernel, but restore the interface on reload.</dd>
<dt><code>-y&nbsp;(--no-sync)</code></dt>
<dd>Shut down the running kernel, but skip syncing the filesystems.</dd>
<dt><code>--mem-min=</code><i>addr</i></dt>
<dd>Specify the lowest memory address <i>addr</i> to load code into.</dd>
<dt><code>--mem-max=</code><i>addr</i></dt>
<dd>Specify the highest memory address <i>addr</i> to load code into.</dd>
<dt><code>--entry=</code><i>addr</i></dt>
<dd>Specify the jump back address. (0 means it&#8217;s not jump back or preserve context)</dd>
<dt><code>--load-preserve-context</code></dt>
<dd>Load the new kernel and preserve context of current kernel during kexec.</dd>
<dt><code>--load-jump-back-helper</code></dt>
<dd>Load a helper image to jump back to original kernel.</dd>
<dt><code>--reuseinitrd</code></dt>
<dd>Reuse initrd from first boot. </dd>
</dl>
<h2>Supported Kernel File Types And Options</h2>
<p><code>Beoboot-x86</code></p>
<dl>
<dl>
<dt><code>--args-elf</code></dt>
<dd>Pass ELF boot notes.</dd>
<dt><code>--args-linux</code></dt>
<dd>Pass Linux kernel style options.</dd>
<dt><code>--real-mode</code></dt>
<dd>Use the kernel&#8217;s real mode entry point.</dd></dl>
</dl>
<p> <code>elf-x86</code></p>
<dl>
<dl>
<dt><code>--append=</code><i>string</i></dt>
<dd>Append <i>string</i> to the kernel command line.</dd>
<dt><code>--command-line=</code><i>string</i></dt>
<dd>Set the kernel command line to <i>string</i>.</dd>
<dt><code>--reuse-cmdline</code></dt>
<dd>Use the command line from the running system. When a panic kernel is loaded, it strips the <i>crashkernel</i> parameter automatically. The <i>BOOT_IMAGE</i> parameter is also stripped.</dd>
<dt><code>--initrd=</code><i>file</i></dt>
<dd>Use <i>file</i> as the kernel&#8217;s initial ramdisk.</dd>
<dt><code>--ramdisk=</code><i>file</i></dt>
<dd>Use <i>file</i> as the kernel&#8217;s initial ramdisk.</dd></dl>
</dl>
<p> <code>bzImage-x86</code></p>
<dl>
<dl>
<dt><code>--append=</code><i>string</i></dt>
<dd>Append <i>string</i> to the kernel command line.</dd>
<dt><code>--command-line=</code><i>string</i></dt>
<dd>Set the kernel command line to <i>string</i>.</dd>
<dt><code>--reuse-cmdline</code></dt>
<dd>Use the command line from the running system. When a panic kernel is loaded, it strips the <i>crashkernel</i> parameter automatically. The <i>BOOT_IMAGE</i> parameter is also stripped.</dd>
<dt><code>--initrd=</code><i>file</i></dt>
<dd>Use <i>file</i> as the kernel&#8217;s initial ramdisk.</dd>
<dt><code>--ramdisk=</code><i>file</i></dt>
<dd>Use <i>file</i> as the kernel&#8217;s initial ramdisk.</dd>
<dt><code>--real-mode</code></dt>
<dd>Use real-mode entry point.</dd></dl>
</dl>
<p> <code>multiboot-x86</code></p>
<dl>
<dl>
<dt><code>--command-line=</code><i>string</i></dt>
<dd>Set the kernel command line to <i>string</i>.</dd>
<dt><code>--reuse-cmdline</code></dt>
<dd>Use the command line from the running system. When a panic kernel is loaded, it strips the <i>crashkernel</i> parameter automatically. The <i>BOOT_IMAGE</i> parameter is also stripped.</dd>
<dt><code>--module=</code><i>mod arg1 arg2 &#8230;</i></dt>
<dd>Load module <i>mod</i> with command-line arguments <i>arg1 arg2 &#8230;</i> This parameter can be specified multiple times.</dd></dl>
</dl>
<h2>Architecture Options</h2>
<dl>
<dt><code>--console-serial</code></dt>
<dd>Enable the serial console.</dd>
<dt><code>--console-vga</code></dt>
<dd>Enable the VGA console.</dd>
<dt><code>--elf32-core-headers</code></dt>
<dd>Prepare core headers in ELF32 format.</dd>
<dt><code>--elf64-core-headers</code></dt>
<dd>Prepare core headers in ELF64 format.</dd>
<dt><code>--reset-vga</code></dt>
<dd>Attempt to reset a standard VGA device.</dd>
<dt><code>--serial=</code><i>port</i></dt>
<dd>Specify the serial <i>port</i> for debug output.</dd>
<dt><code>--serial-baud=</code><i>baud_rate</i></dt>
<dd>Specify the <i>baud rate</i> of the serial port. </dd>
</dl>
