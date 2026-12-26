---

title: "linux-check-removal(1)"
name: "linux-check-removal"
section: "1"
letter: "l"
url: "/docs/linux/man/1-linux-check-removal/"
description: "linux-check-removal – check whether removal of a kernel is safe"
---

<p>linux-check-removal – check whether removal of a kernel is safe</p> <h2>SYNOPSIS</h2>
<pre><code>linux-check-removal KERNEL-VER</code></pre><h2>DESCRIPTION</h2>
<p><b>linux-check-removal</b> is intended to be called from the prerm maintainer scripts of Linux kernel packages.</p>
<p>The <i>KERNEL-VER</i> argument must be the kernel version string as shown by <b>uname -r</b> and used in filenames, not the package version.</p>
<p>If the currently running kernel matches <i>KERNEL-VER</i>, <b>linux-check-removal</b> normally prompts the user to confirm this potentially dangerous action and fails if the user chooses to abort. There are two exceptions to this behaviour:</p>
<ul> <li>If the current environment is a chroot or container, it is assumed that the running kernel is independent of any installed kernel package and the command always quietly succeeds</li> <li>If debconf prompts are disabled, the command warns if removing the running kernel but always succeeds  </li>
</ul> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><i>DEBIAN_FRONTEND</i></dt> 
<dd>Name of the preferred debconf front-end. If set to <i>noninteractive</i>, debconf prompts are disabled and <b>linux-check-removal</b> always quietly succeeds.</dd> 
<dt><i>DPKG_MAINTSCRIPT_PACKAGE</i></dt> 
<dd>Name of the package to be removed, automatically set by dpkg.  </dd>
</dl> <h2>AUTHOR</h2>
<p><b>linux-check-removal</b> and this manual page were written by Ben Hutchings as part of the Debian <b>linux-base</b> package.</p>
