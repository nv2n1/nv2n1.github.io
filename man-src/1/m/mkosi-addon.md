---
title: "mkosi-addon(1)"
name: "mkosi-addon"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkosi-addon/"
description: "mkosi-addon – Build addons for unified kernel images for the current system using mkosi"
---

<p>mkosi-addon – Build addons for unified kernel images for the current system using mkosi</p> <h2>SYNOPSIS</h2>
<pre><code>mkosi-addon [options...]</code></pre><h2>DESCRIPTION</h2>
<p><b>mkosi-addon</b> is a wrapper on top of <b>mkosi</b> to simplify the generation of PE addons containing customizations for unified kernel images specific to the running or local system. Will include entries in <b>/etc/crypttab</b> marked with <b>x-initrd.attach</b>, and <b>/etc/kernel/cmdline</b>. Kernel modules and firmwares for the running hardware can be included if a local configuration with the option <b>KernelModulesIncludeHost=</b> is provided.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--kernel-version=</b></dt> 
<dd>Kernel version where to look for the kernel modules to include. Defaults to the kernel version of the running system (<b>uname</b> <b>-r</b>).</dd> 
<dt><b>--output=</b>, <b>-o</b></dt> 
<dd>Name to use for the generated output addon. Defaults to <b>mkosi-local.addon.efi</b>.</dd> 
<dt><b>--output-dir=</b>, <b>-O</b></dt> 
<dd>Path to a directory where to place all generated artifacts. Defaults to the current working directory.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable additional debugging output.</dd> 
<dt><b>--debug-shell</b></dt> 
<dd>Spawn debug shell in sandbox if a sandboxed command fails.</dd> 
<dt><b>--debug-sandbox</b></dt> 
<dd>Run <b>mkosi-sandbox</b> with <b>strace</b>.</dd> 
<dt><b>--show-documentation</b>, <b>-D</b></dt> 
<dd>Show the man page for mkosi-addon.</dd> 
<dt><b>--version</b></dt> 
<dd>Show package version.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Show brief usage information.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mkosi</b>(1)</p>
