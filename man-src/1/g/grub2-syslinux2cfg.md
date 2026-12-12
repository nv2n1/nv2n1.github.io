---

title: "grub2-syslinux2cfg(1)"
name: "grub2-syslinux2cfg"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grub2-syslinux2cfg/"
description: "grub-syslinux2cfg — Transform a syslinux config file into a GRUB config."
---

<p> <code>grub-syslinux2cfg</code> &#8212; Transform a syslinux config file into a GRUB config. </p>
<h2>SYNOPSIS</h2>
<p> <code>grub-syslinux2cfg</code> [-c | --cwd=DIR<i>] [-r | --root=DIR</i>] [-v | --verbose]</p>
<dl>
<dd> [-t | --target-root=<i>DIR</i>] [-T | --target-cwd=<i>DIR</i>]</dd></dl>
<dl>
<dd> [-o | --output=<i>FILE</i>] [[-i | --isolinux] |</dd></dl>
<dl>
<dd>
&nbsp;[-s | --syslinux]&nbsp;|</dd></dl>
<dl>
<dd>
&nbsp;[-p | --pxelinux]]&nbsp;<i>FILE</i> </dd>
</dl>
<h2>DESCRIPTION</h2>
<p> <code>grub-syslinux2cfg</code> builds a GRUB configuration file out of an existing syslinux configuration file. </p>
<h2>OPTIONS</h2>
<dl>
<dt>--cwd=<i>DIR</i></dt>
<dd> Set <i>DIR</i> as syslinux&#8217;s working directory. The default is to use the parent directory of the input file. </dd>
<dt>--root=<i>DIR</i></dt>
<dd> Set <i>DIR</i> as the root directory of the syslinux disk. The default value is &quot;/&quot;. </dd>
<dt>--verbose</dt>
<dd> Print verbose messages. </dd>
<dt>--target-root=<i>DIR</i></dt>
<dd> Root directory as it will be seen at runtime. The default value is &quot;/&quot;. </dd>
<dt>--target-cwd=<i>DIR</i></dt>
<dd> Working directory of syslinux as it will be seen at runtime. The default value is the parent directory of the input file. </dd>
<dt>--output=<i>FILE</i></dt>
<dd> Write the new config file to <i>FILE</i>. The default value is standard output. </dd>
<dt>--isolinux</dt>
<dd> Assume that the input file is an isolinux configuration file. </dd>
<dt>--pxelinux</dt>
<dd> Assume that the input file is a pxelinux configuration file. </dd>
<dt>--syslinux</dt>
<dd> Assume that the input file is a syslinux configuration file. </dd>
</dl>
<h2>SEE ALSO</h2>
<p> <code>info grub</code> </p>
