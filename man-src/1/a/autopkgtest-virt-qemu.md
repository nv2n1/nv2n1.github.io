---
title: "autopkgtest-virt-qemu(1)"
name: "autopkgtest-virt-qemu"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autopkgtest-virt-qemu/"
description: "autopkgtest-virt-qemu – autopkgtest virtualisation server using QEMU"
---

<p>autopkgtest-virt-qemu – autopkgtest virtualisation server using QEMU</p>
 <h2>SYNOPSIS</h2>
<pre><code>autopkgtest [...] -- qemu [options] image [ro-image ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>autopkgtest-virt-qemu</b> provides an autopkgtest virtualisation server using QEMU.</p>
<p>Normally <b>autopkgtest-virt-qemu</b> will be invoked by <b>autopkgtest</b>.</p>
<p>You always need to specify at least one QEMU VM image. If your VM needs more disks, you can specify arbitrarily many additional images which will be added in order.</p>
<p><b>autopkgtest-virt-qemu</b> does <b>not modify</b> the given images, but will instead create a temporary overlay for the primary image, and add all other images as read-only.</p>
 <h2>REQUIREMENTS</h2>
<p><b>autopkgtest-virt-qemu</b> assumes that you have already prepared a suitable Debian based QEMU image (see <b>BUILDING IMAGES</b> below for how to create them). But you can use any VM which has <b>python3</b> or <b>python</b> installed and either</p>

<ul> <li>opens a root shell on hvc1, or  </li> <li>opens a root shell on ttyS1 (x86 only), or  </li> <li>has a serial console on the first serial port where you can log in (getty or similar) with specified user and password. This will then be used to start a root shell on hvc1 or ttyS1, to reduce this to the first case and to not assume that the first serial port stays operational throughout the whole test. <p>Depending on the CPU architecture, the first serial port might be ttyS0, ttyAMA0, hvc0 or something else.</p>  </li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u</b><i> user</i><b> | --user=</b><i>user</i></dt> 
<dd> <p>User name for running tests that don't require root privileges.</p> <p>If the VM is not already prepared to start a root shell on hvc1 or ttyS1 this will be also used for logging in on the first serial port. If this is not root, it must be able to run sudo without a password to become root for that purpose.</p>  </dd> 
<dt><b>-p</b><i> password</i><b> | --password=</b><i>password</i></dt> 
<dd>Password for above user for logging into the VM on the first serial port. This is necessary if the VM is not already prepared to start a root shell on hvc1 or ttyS1.  </dd> 
<dt><b>--qemu-architecture=</b>ARCHITECTURE</dt> 
<dd> <p>Set the architecture according to qemu's vocabulary, for example x86_64 or ppc64le. The default is the <b>--dpkg-architecture</b> if specified, or guessed from the <b>--qemu-command</b> if specified, or the host system's architecture.</p>  </dd> 
<dt><b>--dpkg-architecture=</b>ARCHITECTURE</dt> 
<dd> <p>Set the architecture according to dpkg's vocabulary, for example amd64 or ppc64el. If both <b>--qemu-architecture</b> and <b>--dpkg-architecture</b> are specified, the <b>--qemu-architecture</b> takes precedence.</p>  </dd> 
<dt><b>-q</b><i> command</i><b> | --qemu-command=</b><i>command</i></dt> 
<dd>QEMU command to run. If not specified, this defaults to <b>qemu-system-</b><i>ARCHITECTURE</i> for the architecture chosen by <b>--qemu-architecture</b> or <b>--dpkg-architecture</b>, or the host system's architecture.  </dd> 
<dt><b>-o</b><i> dir</i><b> | --overlay-dir=</b><i>dir</i></dt> 
<dd>Directory where the temporary image overlay for the primary image is created. By default this will happen in a work directory in <i>/tmp</i> (or <i>$TMPDIR</i>), but you can use this to e. g. ensure that the overlay is placed on a tmpfs if your <i>/tmp</i> directory is not on tmpfs. This will greatly increase the speed.  </dd> 
<dt><b>-c</b><i> num</i><b> | --cpus=</b><i>num&quot;</i></dt> 
<dd>Number of (virtual) CPUs in the VM. Default is 1.  </dd> 
<dt><b>--ram-size=</b><i>MiB</i></dt> 
<dd>VM RAM size in MiB. Default is 2048, i. e. 2 GiB.  </dd> 
<dt><b>--shared-dir=</b><i>src=/host/path,dst=/guest/path[,rw]</i></dt> 
<dd>Host directory to share with the guest. The directory SRC on the host will be mounted read-only at DST within the guest. Use 'rw' to mount read-write. This option can be passed multiple times.  </dd> 
<dt><b>--timeout-reboot=</b><i>SECONDS</i></dt> 
<dd>Timeout for waiting for reboot. Default is 60 seconds.  </dd> 
<dt><b>--show-boot</b></dt> 
<dd>Show boot messages from serial console.  </dd> 
<dt><b>--timeout-poweroff</b></dt> 
<dd>Rather than terminating the VM process, initiate poweroff from within the VM, and terminate only when timeout occurs. This can be useful where host devices are shared with the VM, and a clean poweroff is necessary for the host device to be re-initialized by the next test.  </dd> 
<dt><b>-d</b> | <b>--debug</b></dt> 
<dd>Enable debugging output.  </dd> 
<dt><b>--baseimage</b></dt> 
<dd>Add a read-only copy of the first image without the overlay as an additional read-only hard drive, which will be available for tests as <i>/dev/baseimage</i>. This allows tests that require nested VMs to reuse the same image. Be aware that <i>/dev/baseimage</i> will not be accessible between calling <b>autopkgtest-reboot-prepare</b> and the next boot, thus make sure to stop accessing it before.  </dd> 
<dt><b>--boot=auto</b>|<b>bios</b>|<b>efi</b>|<b>ieee1275</b>|<b>none</b></dt> 
<dd> <p>Select how the qemu virtual machine will boot the image.</p> <p><b>auto</b> chooses a suitable boot mode for the architecture, and is the default.</p> <p><b>bios</b>, <b>ieee1275</b> and <b>none</b> do not do anything special, and assume the image is bootable by a default qemu configuration. <b>auto</b> is equivalent to one of these options on amd64, i386, ppc64el and unknown architectures.</p> <p><b>efi</b> loads EFI firmware on supported architectures, currently meaning amd64, arm64, armhf or i386. The <b>--efi</b> option is an alias for this mode. <b>auto</b> selects this mode on arm64 or armhf. This requires the ovmf, qemu-efi-arm or qemu-efi-aarch64 package, as appropriate for the architecture.</p>  </dd> 
<dt><b>--qemu-options=</b><i>arguments</i></dt> 
<dd>Pass through arguments to QEMU command; e. g. --qemu-options='-readconfig qemu.cfg'  </dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p>If you use lots of options or images, you can put parts of, or the whole command line into a text file, with one line per option. E. g. you can create a file <i>sid-desktop.cfg</i> with contents like</p>
 <pre>-utestuser
-ps3kr1t
--ram-size=4096
/home/bob/autopkgtest/sid-desktop.img
</pre> <p>and then run</p>
 <pre>autopkgtest [...] -- qemu @sid-desktop.cfg
</pre> <p>The contents of the configuration file will be expanded in-place as if you would have given its contents on the command line. Please ensure that you <b>don't place spaces</b> between short options and their values, they would become a part of the argument value.</p>
 <h2>INPUT, OUTPUT AND EXIT STATUS</h2>
<p>The behaviour of <b>autopkgtest-virt-qemu</b> is as described by the AutomatedTesting virtualisation regime specification.</p>
 <h2>NOTES</h2>
<p><b>autopkgtest</b> does not run <b>apt-get update</b> at the start of a package build, which can cause a build failure if you are using a development series template. You will need to run <b>apt-get update</b> in the template yourself (e. g. using <b>--setup-commands</b>).</p>
<p>If the <b>--qemu-command</b> option has not been specified and no custom CPU type was selected in <b>--qemu-options</b>, <b>autopkgtest-virt-qemu</b> will try to enable nested KVM support by default on x86_64 platforms if the hardware supports this. To fully enable this, one needs to additionally set some module parameters on the host, by creating a file <i>/etc/modprobe.d/nested_kvm.conf</i> with the contents</p>

<pre>options kvm_intel nested=1
options kvm_amd   nested=1
</pre>
<p>and rebooting or reloading the KVM modules. It is still possible to use QEMU in tests without this, albeit without hardware acceleration. On Ubuntu systems these module options are typically already set.</p>
 <h2>BUILDING IMAGES</h2> <h3>Debian</h3>
<p>For Debian you can use <b>autopkgtest-build-qemu(1)</b> to build a suitable image. E. g. for unstable:</p>
 <pre>autopkgtest-build-qemu unstable autopkgtest-unstable.img
</pre> 
<p>See <b>autopkgtest-build-qemu</b>(1) for more information.</p>
 <h3>Ubuntu</h3>
<p>For Ubuntu, autopkgtest provides <b>autopkgtest-buildvm-ubuntu-cloud</b>(1) to build a VM based on the Ubuntu cloud images. To create an image for the current development series and the i386 architecture:</p>
 <pre>autopkgtest-buildvm-ubuntu-cloud -v -a i386
</pre> <p>This will produce e. g. <b>autopkgtest-trusty-i386-cloud.img.</b></p>
 <h2>EXAMPLE</h2>
<p>Run the tests of the gdk-pixbuf source package, using an Ubuntu cloud image:</p>
 <pre>autopkgtest gdk-pixbuf -- qemu autopkgtest-trusty-i386-cloud.img
</pre>  <h2>SEE ALSO</h2>
<p><b>autopkgtest</b>(1), <b>autopkgtest-schroot</b>(1), <b>autopkgtest-virt-lxc</b>(1), <b>autopkgtest-build-qemu</b>(1), <b>autopkgtest-buildvm-ubuntu-cloud</b>(1), <b>/usr/share/doc/autopkgtest/</b>.</p>
 <h2>AUTHORS AND COPYRIGHT</h2>
<p><b>autopkgtest-virt-qemu</b> was written by Martin Pitt &lt;martin.pitt@ubuntu.com&gt;</p>
<p>This manpage is part of autopkgtest, a tool for testing Debian binary packages. autopkgtest is Copyright (C) 2006-2014 Canonical Ltd and others.</p>
<p>See <b>/usr/share/doc/autopkgtest/CREDITS</b> for the list of contributors and full copying conditions.</p>
