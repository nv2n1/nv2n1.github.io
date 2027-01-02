---
title: "debvm-create(1)"
name: "debvm-create"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debvm-create/"
description: "debvm-create – Create a VM image for various Debian releases and architectures"
---

<p>debvm-create – Create a VM image for various Debian releases and architectures</p> <h2>SYNOPSIS</h2>
<pre><code>debvm-create [-h hostname] [-k sshkey] [-o output] [-r release] [-s &lt;task&gt;] [-z size] [-- mmdebstrap options]</code></pre><h2>DESCRIPTION</h2>
<p><b>debvm-create</b> is essentially a thin wrapper around <b>mmdebstrap</b> for creating a raw ext4 filesystem image for booting with <b>debvm-run</b>. The purpose of these images primarily is testing the different releases and architectures without access to a physical machine of that architecture. Beyond essential packages, the image will contain <b>apt</b>, an init system and a suitable kernel package. Notably absent is a bootloader and a partition table. In order to boot such an image, one is supposed to extract the kernel and initrd from the image and pass it to a suitable bootloader. No user account is created and root can login without specifying a password.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> <i>hostname</i>, <b>--hostname</b>=<i>hostname</i></dt> 
<dd>Set the hostname of the virtual machine. By default, the hostname is <b>testvm</b>.</dd> 
<dt><b>--initsystem</b>=<b>systemd</b> | <b>busybox</b> | <b>finit</b> | <b>runit</b> | <b>sysv</b> | <b>none</b></dt> 
<dd>Select an init system to be used. The default is <b>systemd</b> independently of the Debian release. Note that when selecting <b>none</b>, the resulting image will not be bootable unless something else takes care of creating <i>/sbin/init</i>. Automatic customizations that are specific to a particular init system will be skipped when a different init system is selected. When using the <b>finit</b> init system consider passing <b>--include=finit-plugins</b> to <b>mmdebstrap</b>.</dd> 
<dt><b>-k</b> <i>sshkey</i>, <b>--sshkey</b>=<i>sshkey</i></dt> 
<dd>Install the given ssh public key file into the virtual machine image for the root user. This option also causes the ssh server to be installed. By default, no key or server is installed. To connect to the vm, pass a port number to <b>debvm-run</b> with the <b>-s</b> option.</dd> 
<dt><b>-o</b> <i>output</i>, <b>--output</b>=<i>output</i></dt> 
<dd>Specify the file name of the resulting virtual machine image. By default, it is written to <i>rootfs.ext4</i>.</dd> 
<dt><b>-r</b> <i>release</i>, <b>--release</b>=<i>release</i></dt> 
<dd>Use the given Debian release. By default, <b>unstable</b> is being used. If you pass a complete <i>sources.list</i> that includes release names to <b>mmdebstrap</b>, you may pass an empty string here.</dd> 
<dt><b>-s</b> <i>task</i>, <b>--skip</b>=<i>task</i></dt> 
<dd>Skip a particular task or feature. The option may be specified multiple times or list multiple tasks to be skipped by separating them with a comma. By default, no tasks are skipped. The following tasks may be skipped.</dd>
</dl> <dl> 
<dt><b>autologin</b></dt> 
<dd>Do not setup the machine for automatic password-less root login on the console. This comprises the following changes that would normally be performed. Automatic root login is configured for the init systems <b>finit</b>, <b>runit</b>, <b>systemd</b> and <b>sysv</b>. Forwarding of the &quot;TERM&quot; kernel command line to <b>agetty</b> is configured. The root password is deleted such that a login does not ask for it and the system directly boots to a shell prompt.</dd> 
<dt><b>ext4</b></dt> 
<dd>Normally, <b>mmdebstrap</b> bootstraps to a temporary directory and we create the output ext4 image from that directory. This option causes the creation of the ext4 image to be skipped and the output file becomes a tar archive of the temporary directory instead. Such a tar archive is not suitable for being booted by <b>debvm-run</b>.</dd> 
<dt><b>ifupdown</b></dt> 
<dd>skips installing <b>ifupdown</b> configuration to automatically configure wired interfaces. This is specific to using <b>finit</b>, <b>runit</b> or <b>sysv</b> as init system.</dd> 
<dt><b>initsystem</b></dt> 
<dd>skips installing an init system. This is equivalent to specifying <b>--initsystem=none</b>.</dd> 
<dt><b>kernel</b></dt> 
<dd>skips installing a linux kernel image. This can be useful to install a kernel without a package. If a kernel is installed via <b>mmdebstrap</b> option &quot;--include&quot;, automatic kernel installation is automatically skipped.</dd> 
<dt><b>packagelists</b></dt> 
<dd>reduces the package lists inside the image. The <b>available</b> database for <b>dpkg</b> is not created. The package lists used by <b>apt</b> are deleted. This generally produces a smaller image, but you need to run <b>apt update</b> before installing packages and <b>dpkg --set-selections</b> does not work.</dd> 
<dt><b>systemdnetwork</b></dt> 
<dd>skips installing <b>libnss-resolve</b> as well as automatic network configuration via <b>systemd-networkd</b>. This is specific to using <b>systemd</b> as init system.</dd> 
<dt><b>usrmerge</b></dt> 
<dd>By default <b>debvm</b> adds a hook to enable merged-/usr without the <b>usrmerge</b> package given a sufficiently recent Debian release. Without the hook, dependencies will pull the <b>usrmerge</b> package as needed, which may result in a larger installation.</dd>
</dl> 
<dl> 
<dt><b>-z</b> <i>size</i>, <b>--size</b>=<i>size</i></dt> 
<dd>Specify the minimum image size as an integer and optional unit (example: 10K is 10*1024). Units are K,M,G,T (powers of 1024). The resulting image will be grown as a sparse file to this size if necessary. The default is 2 GB.</dd> 
<dt><b>--</b> <i>mmdebstrap options</i></dt> 
<dd>All options beyond a double dash are passed to <b>mmdebstrap</b> after the suite and target specification. This can be used to provide additional hooks for image customization. You can also request additional packages to be installed into the image using <b>mmdebstrap</b>'s <b>--include</b> option. Any positional arguments passed here will be treated as mirror specifications by <b>mmdebstrap</b>. In particular, you can also change the architecture of the resulting image using the <b>--architecture</b> option.</dd>
</dl> <h2>EXAMPLES</h2>
<p>When creating an image with multiple architectures, the kernel selection will prefer the sibling 64bit architecture.</p>

<pre>    debvm-create ... -- --architecture=armhf,arm64
</pre>
<p>In order to create images for Debian ports architectures, you can pass two options to mmdebstrap.</p>

<pre>    debvm-create ... -- http://deb.debian.org/debian-ports --keyring=/usr/share/keyrings/debian-ports-archive-keyring.gpg
</pre>
<p>You can also install a graphical desktop environment.</p>

<pre>    debvm-create ... -- --hook-dir=/usr/share/mmdebstrap/hooks/useradd --aptopt='Apt::Install-Recommends &quot;true&quot;' --include=linux-image-generic,task-gnome-desktop
</pre>
<p>Here the hook creates a password-less user &quot;user&quot;. In order for &quot;task-gnome-desktop&quot; to work reasonably well, &quot;Recommends&quot; should be enabled. By default a &quot;-cloud&quot; kernel that lacks graphics drivers is installed.</p>
<p>Installing Ubuntu is also supported somewhat.</p>

<pre>    debvm-create --release kinetic -- --keyring=/usr/share/keyrings/ubuntu-archive-keyring.gpg --components=main,universe --include=e2fsprogs
</pre>
<p>Note that &quot;universe&quot; must be enabled as the &quot;merged-usr&quot; and &quot;systemdnetwork&quot; hooks rely packages from that component. &quot;e2fsprogs&quot; should be pulled by &quot;initramfs-tools&quot;.</p>
<p>There also is an aid for sharing a directory with the VM.</p>

<pre>    debvm-create ... -- --include=linux-image-generic --hook-dir=/usr/share/mmdebstrap/hooks/9pmount
    debvm-run ... -- -virtfs local,security_model=none,path=/host_path,mount_tag=guest_tag
</pre>
<p>This will mount the directory &quot;/host_path&quot; from the host as &quot;/media/guest_tag&quot; in the VM during boot using 9P. Note that the &quot;-cloud&quot; kernel lacks the 9P filesystem driver.</p> <h2>SEE ALSO</h2>
<pre>    debvm-run(1) mmdebstrap(1)
</pre>
