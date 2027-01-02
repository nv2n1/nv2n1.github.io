---
title: "debefivm-create(1)"
name: "debefivm-create"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debefivm-create/"
description: "debefivm-create – Create an EFI-bootable VM image for various Debian releases and architectures"
---

<p>debefivm-create – Create an EFI-bootable VM image for various Debian releases and architectures</p> <h2>SYNOPSIS</h2>
<pre><code>debefivm-create [-h hostname] [-k sshkey] [-o output] [-r release] [-s &lt;task&gt;] [-z size] [-- mmdebstrap options]</code></pre><h2>DESCRIPTION</h2>
<p>Create an EFI-bootable disk image image booting into Debian. This essentially is a thin wrapper around <b>mmdebstrap</b> much like <b>debvm-create</b>. The resulting image contains a GPT partition table with an EFI system partition. A Unified Kernel Image is constructed from the installed kernel and initrd and placed into said partition. As a result, such an image may be booted with a variety of virtual machine emulators such as incus, libvirt or VirtualBox. It may also be booted using <b>debefivm-run</b>. No user account is created and root can login without specifying a password.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> <i>architecture</i>, <b>--architecture</b>=<i>architecture</i></dt> 
<dd>Set the architecture of the virtual machine. This option is forwarded to <b>mmdebstrap</b> and multiple architectures may be supplied. The first architecture is used to assemble the Unified Kernel Image. It defaults to the native architecture of the installation.</dd> 
<dt><b>-h</b> <i>hostname</i>, <b>--hostname</b>=<i>hostname</i></dt> 
<dd>Set the hostname of the virtual machine. By default, the hostname is <b>testvm</b>.</dd> 
<dt><b>-k</b> <i>sshkey</i>, <b>--sshkey</b>=<i>sshkey</i></dt> 
<dd>Install the given ssh public key file into the virtual machine image for the root user. This option also causes the ssh server to be installed. By default, no key or server is installed. To connect to the vm, pass a port number to <b>debefivm-run</b> with the <b>-s</b> option.</dd> 
<dt><b>-o</b> <i>output</i>, <b>--output</b>=<i>output</i></dt> 
<dd>Specify the file name of the resulting virtual machine image. By default, it is written to <i>vm.img</i>.</dd> 
<dt><b>-r</b> <i>release</i>, <b>--release</b>=<i>release</i></dt> 
<dd>Use the given Debian release. By default, <b>unstable</b> is being used. If you pass a complete <i>sources.list</i> that includes release names to <b>mmdebstrap</b>, you may pass an empty string here.</dd> 
<dt><b>-s</b> <i>task</i>, <b>--skip</b>=<i>task</i></dt> 
<dd>Skip a particular task or feature. The option may be specified multiple times or list multiple tasks to be skipped by separating them with a comma. By default, no tasks are skipped. The following tasks may be skipped.</dd>
</dl> <dl> 
<dt><b>autologin</b></dt> 
<dd>Do not setup the machine for automatic password-less root login on the console. This comprises the following changes that would normally be performed. Automatic root login is configured for the init systems <b>finit</b>, <b>runit</b>, <b>systemd</b> and <b>sysv</b>. Forwarding of the &quot;TERM&quot; kernel command line to <b>agetty</b> is configured. The root password is deleted such that a login does not ask for it and the system directly boots to a shell prompt.</dd> 
<dt><b>kernel</b></dt> 
<dd>skips installing a linux kernel image. This can be useful to install a kernel without a package. If a kernel is installed via <b>mmdebstrap</b> option &quot;--include&quot;, automatic kernel installation is automatically skipped.</dd> 
<dt><b>packagelists</b></dt> 
<dd>reduces the package lists inside the image. The <b>available</b> database for <b>dpkg</b> is not created. The package lists used by <b>apt</b> are deleted. This generally produces a smaller image, but you need to run <b>apt update</b> before installing packages and <b>dpkg --set-selections</b> does not work.</dd> 
<dt><b>systemdnetwork</b></dt> 
<dd>skips installing <b>libnss-resolve</b> as well as automatic network configuration via <b>systemd-networkd</b>.</dd> 
<dt><b>usrmerge</b></dt> 
<dd>By default <b>debefivm-create</b> adds a hook to enable merged-/usr without the <b>usrmerge</b> package given a sufficiently recent Debian release. Without the hook, dependencies will pull the <b>usrmerge</b> package as needed, which may result in a larger installation.</dd>
</dl> 
<dl> 
<dt><b>--rootsize</b>=<i>size</i></dt> 
<dd>This option may be used as an alternative to <b>--imagesize</b> to determine the size of the output image. It is also composed of an integer with optional unit. Unlike <b>--imagesize</b> it determines the size of the root filesystem partition and the resulting image will be slightly larger than the size given here.</dd> 
<dt><b>-z</b> <i>size</i>, <b>--imagesize</b>=<i>size</i></dt> 
<dd>Specify the total image size as an integer and optional unit (example: 10K is 10*1024). Units are K,M,G,T (powers of 1024). The disk image contains an EFI system partition and an ext4 root filesystem. The EFI partition has a static size of about 128MB and the remaining space will be allocated to the root filesystem. The default is 10 GB.</dd> 
<dt><b>--</b> <i>mmdebstrap options</i></dt> 
<dd>All options beyond a double dash are passed to <b>mmdebstrap</b> after the suite and target specification. This can be used to provide additional hooks for image customization. You can also request additional packages to be installed into the image using <b>mmdebstrap</b>'s <b>--include</b> option. Any positional arguments passed here will be treated as mirror specifications by <b>mmdebstrap</b>. The <b>--architecture</b> option should not be given here as <b>debefivm-create</b> needs to know its value to construct a Unified Kernel Image.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Create an image suitable for use with <b>autopkgtest-virt-qemu</b> <b>--efi</b>.</p>

<pre>    debefivm-create ... -- --include=linux-image-generic,libpam-systemd,passwd,python3 --hook-dir=/usr/share/mmdebstrap/hooks/useradd --customize-hook=/usr/share/autopkgtest/setup-commands/setup-testbed
</pre> <h2>SEE ALSO</h2>
<pre>    debefivm-run(1) debefivm-ukify(1) debvm-create(1) mmdebstrap(1)
</pre>
