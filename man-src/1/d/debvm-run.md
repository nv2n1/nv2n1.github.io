---
title: "debvm-run(1)"
name: "debvm-run"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debvm-run/"
description: "debvm-run – Run a VM image created by debvm-create"
---

<p>debvm-run – Run a VM image created by debvm-create</p> <h2>SYNOPSIS</h2>
<pre><code>debvm-run [-g] [-i image] [-s sshport] [-- qemu options]</code></pre><h2>DESCRIPTION</h2>
<p><b>debvm-run</b> is essentially a thin wrapper around <b>qemu</b> for running a virtual machine image created by <b>debvm-create</b> or something compatible. The virtual machine image is expected to be a raw ext4 image with a non-empty file system label. The architecture of the machine is detected from the contained <i>/bin/true</i>. It must contain a symbolic link pointing to a kernel image at one of <i>(|/boot)/vmlinu[xz]</i> a symbolic link pointing to an initrd image at <i>initrd.img</i> in the same directory as the kernel image. Both are extracted and passed to <b>qemu</b>. A net interface configured for user mode is added automatically.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--append</b>=<i>cmdline</i></dt> 
<dd>While the kernel command line can be modified by passing <b>-append</b> to <b>qemu</b> directly, doing that always replaces the entire command line and thus removes important values passed by <b>debvm-run</b>. This variant instead appends given command line arguments to the automatic ones. Repeated use also causes appending rather than replacement.</dd> 
<dt><b>-g</b>, <b>--graphical</b></dt> 
<dd>By default, the option <b>-nographic</b> is passed to <b>qemu</b> and one interacts with the serial console of the machine. This configuration is skipped in the presence of this option. Note that <b>debvm-create</b> defaults to installing a cloud kernel if available, so you may have to pass &quot;--include=linux-image-generic&quot; during image construction to get graphics drivers.</dd> 
<dt><b>-i</b> <i>image</i>, <b>--image</b>=<i>image</i></dt> 
<dd>This option specifies the location of the virtual machine image file. By default <i>rootfs.ext4</i> in the working directory is used.</dd> 
<dt><b>--netopt</b>=<i>option</i></dt> 
<dd><b>debvm-run</b> sets up a user mode network by default. It therefore passes a <b>-netdev</b> option to <b>qemu</b>. Using this option, you can customize the value of that <b>-netdev</b> option. For instance, you can set up additional port forwards by passing e.g. &quot;--netopt hostfwd=:127.0.0.1:8080-:80&quot;. It can be used multiple times.</dd> 
<dt><b>--skip</b>=<i>task</i></dt> 
<dd>Skip a particular task or feature. The option may be specified multiple times or list multiple tasks to be skipped by separating them with a comma. By default, no tasks are skipped. The following tasks may be skipped.</dd>
</dl> <dl> 
<dt><b>network</b></dt> 
<dd>Do not configure a network card. Use this if you want to configure network on your own. This should also be passed in addition to passing &quot;-nic none&quot; when you want to disable networking.</dd> 
<dt><b>rngdev</b></dt> 
<dd>Do not pass a random number generator device.</dd> 
<dt><b>root</b></dt> 
<dd>Skip all of the following tasks matching &quot;root/*&quot;. If either of these is present, the VM will not boot unless a suitable replacement is added in another way.</dd> 
<dt><b>root/cmd</b></dt> 
<dd>Since <b>debvm-run</b> uses <b>qemu</b> as bootloader it normally passes the label of the root block device via the kernel command line. This passing can be inhibited to supply a different location.</dd> 
<dt><b>root/dev</b></dt> 
<dd>A block device for the root filesystem is no longer passed. This can be used to customize the block device.</dd>
</dl> 
<dl> 
<dt><b>--transport</b>=<i>transport</i></dt> 
<dd>When <b>debvm</b> adds devices to <b>qemu</b>, it has to select a transport and it most often guesses <b>pci</b>. When specifying a different machine such as <b>-machine microvm</b>, a different transport such as <b>device</b> may be needed.</dd> 
<dt><b>-s</b> <i>sshport</i>, <b>--sshport</b>=<i>sshport</i></dt> 
<dd>If given, <b>qemu</b> is configured to pass connections to <i>127.0.0.1:sshport</i> to port 22 of the virtual machine. You can connect to your virtual machine without updating your known hosts like this:  <pre>    ssh -o NoHostAuthenticationForLocalhost=yes -p $sshport root@127.0.0.1
    </pre> <p>The option is a shorthand for &quot;--netopt hostfwd=tcp:127.0.0.1:sshport-:22&quot;.</p> </dd> 
<dt><b>--</b> <i>qemu options</i></dt> 
<dd>All options beyond a double dash are passed to <b>qemu</b>. This can be used to configure additional hardware components. One possible use of this method is passing <b>-snapshot</b> to avoid modifying the virtual machine image.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Run a virtual machine stored in the image <i>rootfs.ext4</i> (the default) with local port 8022 routed to port 22 of the virtual machine. The <b>-snapshot</b> argument is passed to QEMU and prevents any permanent changes to <i>rootfs.ext4</i>, resulting in an ephemeral run.</p>

<pre>    debvm-run -s 8022 -i rootfs.ext4 -- -snapshot
</pre> <h2>FAQ</h2>
<dl> 
<dt>The debvm-run console renders wrong.</dt> 
<dd>Make sure $TERM is set to a value known inside the VM. You may need to install <b>ncurses-term</b> for more definitions. The serial console will miss events of resizing the terminal emulator. You may run &quot;setterm --resize&quot; in that case.</dd> 
<dt>How can I kill debvm-run?</dt> 
<dd>The wrapped <b>qemu</b> can be terminated by pressing Ctrl-a x. Refer to the <b>qemu</b> manual page for more escape sequences.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>Due to the way kernel and bootloader are being extracted before running <b>qemu</b>, one cannot upgrade a kernel and then just reboot. Attempting to do so, will still use the old kernel. Instead, <b>qemu</b> must be terminated and <b>debvm-run</b> should be launched again to pick up the new kernel. In order to avoid accidental reboots, one may pass <b>-no-reboot</b> to <b>qemu</b>.</p>
<p>For 32bit arm, highmem is actively disabled, because the default kernel flavour fails to boot. If you want to pass more ram, please also pass <b>-machine virt</b> and install a <b>lpae</b> kernel. Alternatively, use an <b>arm64</b> kernel.</p> <h2>SEE ALSO</h2>
<pre>    debvm-create(1) qemu(1)
</pre>
