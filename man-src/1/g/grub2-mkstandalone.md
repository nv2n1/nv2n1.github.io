---

title: "grub2-mkstandalone(1)"
name: "grub2-mkstandalone"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grub2-mkstandalone/"
description: "grub-mkstandalone — Generate a standalone image in the selected format."
---

<p> <code>grub-mkstandalone</code> &#8212; Generate a standalone image in the selected format. </p>
<h2>SYNOPSIS</h2>
<p> <code>grub-mkstandalone</code> [-o | --output=<i>FILE</i>] [-O | --format=<i>FORMAT</i>]</p>
<dl>
<dd> [-C | --compression=(<i>xz</i>|<i>none</i>|<i>auto</i>)]</dd></dl>
<dl>
<dd> [--modules=<i>MODULES</i>] [--install-modules=<i>MODULES</i>]</dd></dl>
<dl>
<dd> [--themes=<i>THEMES</i>] [--fonts=<i>FONTS</i>]</dd></dl>
<dl>
<dd> [--locales=<i>LOCALES</i>] [--compress[=<i>no</i>,<i>xz</i>,<i>gz</i>,<i>lzo</i>]]</dd></dl>
<dl>
<dd> [-d | --directory=<i>DIR</i>] [--grub-mkimage=<i>FILE</i>]</dd></dl>
<dl>
<dd> <i>SOURCE&#8230;</i> </dd>
</dl>
<h2>DESCRIPTION</h2>
<h2>OPTIONS</h2>
<dl>
<dt>--output=<i>FILE</i></dt>
<dd> Write the generated file to <i>FILE</i>. The default is to write to standard output. </dd>
<dt>--format=<i>FORMAT</i></dt>
<dd> Generate an image in the specified <i>FORMAT</i>. Valid values are:</dd>
<dl>
<dl>
<dd>
<p> i386-coreboot, i386-multiboot, i386-pc, i386-pc-pxe, i386-efi, i386-ieee1275, i386-qemu, x86_64-efi, mipsel-yeeloong-flash, mipsel-fuloong2f-flash, mipself-loongson-elf, powerpc-ieee1275, sparc64-ieee1275-raw, sparc64-ieee1275-cdcore, sparc64-ieee1275-aout, ia64-efi, mips-arc, mipsel-arc, mipsel-qemu_mips-elf, mips-qemu_mips-flash, mipsel-qemu_mips-flash, mips-qemu_mips-elf</dd></dl>
</dl>
<dt>--compression=(<i>xz</i>|<i>none</i>|<i>auto</i>)</dt>
<dd> Use one of <i>xz</i>, <i>none</i>, or <i>auto</i> as the compression method for the core image. </dd>
<dt>--modules=<i>MODULES</i></dt>
<dd> Pre-load modules specified by <i>MODULES</i>. </dd>
<dt>--install-modules=<i>MODULES</i></dt>
<dd> Install only <i>MODULES</i> and their dependencies. The default is to install all available modules. </dd>
<dt>--themes=<i>THEMES</i></dt>
<dd> Install <i>THEMES</i>. The default is to install the <i>starfield</i> theme, if available. </dd>
<dt>--fonts=<i>FONTS</i></dt>
<dd> Install <i>FONTS</i>. The default is to install the <i>unicode</i> font. </dd>
<dt>--locales=<i>LOCALES</i></dt>
<dd> Install only locales listed in <i>LOCALES</i>. The default is to install all available locales. </dd>
<dt>--compress[=<i>no</i>,<i>xz</i>,<i>gz</i>,<i>lzo</i>]</dt>
<dd> Compress GRUB files using the specified compression algorithm. </dd>
<dt>--directory=<i>DIR</i></dt>
<dd> Use images and modules in <i>DIR</i>. </dd>
<dt>--grub-mkimage=<i>FILE</i></dt>
<dd> Use <i>FILE</i> as <code>grub-mkimage</code>. The default is <i>/usr/bin/grub-mkimage</i>. </dd>
</dl>
<h2>SEE ALSO</h2>
<p> <code>info grub</code> </p>
