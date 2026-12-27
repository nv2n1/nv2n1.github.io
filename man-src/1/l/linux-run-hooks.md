---
title: "linux-run-hooks(1)"
name: "linux-run-hooks"
section: "1"
letter: "l"
url: "/docs/linux/man/1-linux-run-hooks/"
description: "linux-run-hooks – run package installation or removal hooks"
---

<p>linux-run-hooks – run package installation or removal hooks</p>
 <h2>SYNOPSIS</h2>
<p>linux-run-hooks image MAINT-SCRIPT KERNEL-VER IMAGE-PATH -- MAINT-PARAMS ...</p><p>linux-run-hooks headers MAINT-SCRIPT KERNEL-VER -- MAINT-PARAMS ...</p><h2>DESCRPTION</h2>
<p><b>linux-run-hooks</b> is intended to be called from the maintainer scripts of Linux kernel image and headers packages. It uses the <b>run-parts</b> command to execute hooks installed in the appropriate subdirectories of <b>/etc/kernel</b> and <b>/usr/share/kernel</b>.</p>
<p>The first argument is the package type; either <b>image</b> or <b>headers</b>.</p>
<p>The <i>MAINT-SCRIPT</i> argument must be the name of the maintainer script: <b>preinst</b>, <b>postinst</b>, <b>prerm</b>, or <b>postrm</b>.</p>
<p>The <i>KERNEL-VER</i> argument must be the kernel version string as shown by <b>uname -r</b> and used in filenames, not the package version.</p>
<p>The <i>IMAGE-PATH</i> argument must be the absolute filename of the kernel image.</p>
<p>The <i>MAINT-PARAMS</i> arguments must be the parameters received by the maintainer script.</p> <h2>AUTHOR</h2>
<p><b>linux-run-hooks</b> and this manual page were written by Ben Hutchings as part of the Debian <b>linux-base</b> package.</p>
