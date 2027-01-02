---
title: "mkosi-initrd(1)"
name: "mkosi-initrd"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkosi-initrd/"
description: "mkosi-initrd – Build initrds or unified kernel images for the current system using mkosi"
---

<p>mkosi-initrd – Build initrds or unified kernel images for the current system using mkosi</p> <h2>SYNOPSIS</h2>
<pre><code>mkosi-initrd [options...]</code></pre><h2>DESCRIPTION</h2>
<p><b>mkosi-initrd</b> is wrapper on top of <b>mkosi</b> to simplify the generation of initrds and Unified Kernel Images for the current running system.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--kernel-version=</b>, <b>-k</b></dt> 
<dd>Kernel version where to look for the kernel modules to include. Defaults to the kernel version of the running system (<b>uname</b> <b>-r</b>).</dd> 
<dt><b>--format=</b>, <b>-t</b></dt> 
<dd>Output format. One of <b>cpio</b> (CPIO archive), <b>uki</b> (a unified kernel image with the image in the <b>.initrd</b> PE section) or <b>directory</b> (for generating an image directly in a local directory). Defaults to <b>cpio</b>.</dd> 
<dt><b>--output=</b>, <b>-o</b></dt> 
<dd>Name to use for the generated output image file or directory. Defaults to <b>initrd</b>.</dd> 
<dt><b>--output-dir=</b>, <b>-O</b></dt> 
<dd>Path to a directory where to place all generated artifacts. Defaults to the current working directory.</dd> 
<dt><b>--generic</b>, <b>-g</b></dt> 
<dd>Build a generic initrd without host-specific kernel modules, which should allow the local system to boot on different hardware, although it’s tied to the kernel version of the running system or set with <b>--kernel-version=</b>.</dd> 
<dt><b>--profile=</b></dt> 
<dd>Set the profiles to enable for the initrd. By default, all profiles are disabled.</dd>
</dl>
<p>The <b>lvm</b> profile enables support for LVM. The <b>network</b> profile enables support for network via <b>systemd-networkd</b>. The <b>nfs</b> profile enables support for NFS. It requires networking in the initrd, using the <b>network</b> profile, or some other custom method. The <b>pkcs11</b> profile enables support for PKCS#11. The <b>plymouth</b> profile provides a graphical interface at boot (animation and password prompt). The <b>raid</b> profile enables support for RAID arrays.</p>
<dl> 
<dt><b>--debug</b></dt> 
<dd>Enable additional debugging output.</dd> 
<dt><b>--debug-shell</b></dt> 
<dd>Spawn debug shell in sandbox if a sandboxed command fails.</dd> 
<dt><b>--debug-sandbox</b></dt> 
<dd>Run <b>mkosi-sandbox</b> with <b>strace</b>.</dd> 
<dt><b>--show-documentation</b>, <b>-D</b></dt> 
<dd>Show the man page for mkosi-initrd.</dd> 
<dt><b>--show-summary</b>, <b>-S</b></dt> 
<dd>Show the summary of configuration.</dd> 
<dt><b>--version</b></dt> 
<dd>Show package version.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Show brief usage information.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>Configuration for <b>mkosi-initrd</b> is read from <b>/usr/lib</b>, <b>/usr/local/lib</b>, <b>/run</b>, <b>/etc</b>, in increasing order of priority. Under any of those directories, <b>mkosi.conf.d/</b> can be used for config files, <b>mkosi.extra/</b> can be used for extra files to include in the initrd, and so on. See the <b>Configuration Settings</b> and <b>FILES</b> sections in <b>mkosi</b>(1) for full details.</p>
<p>For configuration files, use drop-ins, e.g. <b>/etc/mkosi-initrd/mkosi.conf.d/local.conf</b>.</p> <h2>SEE ALSO</h2>
<p><b>mkosi</b>(1)</p>
