---
title: "grub-install(8)"
name: "grub-install"
section: "8"
letter: "g"
url: "/docs/linux/man/8-grub-install/"
description: "grub-install – install GRUB to a device"
---

<p>grub-install &#8211; install GRUB to a device</p>
<h2>Synopsis</h2>
<p><code>grub-install</code> [<i>OPTION</i>&#8230;] [<i>OPTION</i>] [<i>INSTALL_DEVICE</i>]</p>
<h2>Description</h2>
<p>Install GRUB on your drive.</p>
<dl>
<dt><code>--compress</code>=<i>no</i>|xz|gz|lzo</dt>
<dd>compress GRUB files [optional]</dd>
<dt><code>--disable-shim-lock</code></dt>
<dd>disable shim_lock verifier</dd>
<dt><code>--dtb</code>=<i>FILE</i></dt>
<dd>embed a specific DTB</dd>
<dt><code>-d</code>, <code>--directory</code>=<i>DIR</i></dt>
<dd>use images and modules under DIR [default=/usr/lib/grub/&lt;platform&gt;]</dd>
<dt><code>--fonts</code>=<i>FONTS</i></dt>
<dd>install FONTS [default=unicode]</dd>
<dt><code>--install-modules</code>=<i>MODULES</i></dt>
<dd>install only MODULES and their dependencies [default=all]</dd>
<dt><code>-k</code>, <code>--pubkey</code>=<i>FILE</i></dt>
<dd>embed FILE as public key for signature checking</dd>
<dt><code>--locale-directory</code>=<i>DIR</i> use translations under DIR</dt>
<dd>[default=/usr/share/locale]</dd>
<dt><code>--locales</code>=<i>LOCALES</i></dt>
<dd>install only LOCALES [default=all]</dd>
<dt><code>--modules</code>=<i>MODULES</i></dt>
<dd>pre-load specified modules MODULES</dd>
<dt><code>--sbat</code>=<i>FILE</i></dt>
<dd>SBAT metadata</dd>
<dt><code>--themes</code>=<i>THEMES</i></dt>
<dd>install THEMES [default=starfield]</dd>
<dt><code>-v</code>, <code>--verbose</code></dt>
<dd>print verbose messages.</dd>
<dt><code>--allow-floppy</code></dt>
<dd>make the drive also bootable as floppy (default for fdX devices). May break on some BIOSes.</dd>
<dt><code>--boot-directory</code>=<i>DIR</i></dt>
<dd>install GRUB images under the directory DIR/grub instead of the boot/grub directory</dd>
<dt><code>--bootloader-id</code>=<i>ID</i></dt>
<dd>the ID of bootloader. This option is only available on EFI and Macs.</dd>
<dt><code>--core-compress</code>=<i>xz</i>|none|auto</dt>
<dd>choose the compression to use for core image</dd>
<dt><code>--disk-module</code>=<i>MODULE</i></dt>
<dd>disk module to use (biosdisk or native). This option is only available on BIOS target.</dd>
<dt><code>--efi-directory</code>=<i>DIR</i></dt>
<dd>use DIR as the EFI System Partition root.</dd>
<dt><code>--force</code></dt>
<dd>install even if problems are detected</dd>
<dt><code>--force-file-id</code></dt>
<dd>use identifier file even if UUID is available</dd>
<dt><code>--label-bgcolor</code>=<i>COLOR</i></dt>
<dd>use COLOR for label background</dd>
<dt><code>--label-color</code>=<i>COLOR</i></dt>
<dd>use COLOR for label</dd>
<dt><code>--label-font</code>=<i>FILE</i></dt>
<dd>use FILE as font for label</dd>
<dt> <code>--macppc-directory</code>=<i>DIR</i> use DIR for PPC MAC install.</dt>
<dt><code>--no-bootsector</code></dt>
<dd>do not install bootsector</dd>
<dt><code>--no-extra-removable</code></dt>
<dd>Do not install bootloader code to the removable media path. This option is only available on EFI.</dd>
<dt><code>--no-nvram</code></dt>
<dd>don&#8217;t update the `boot-device&#8217;/`Boot*&#8217; NVRAM variables. This option is only available on EFI and IEEE1275 targets.</dd>
<dt><code>--no-rs-codes</code></dt>
<dd>Do not apply any reed-solomon codes when embedding core.img. This option is only available on x86 BIOS targets.</dd>
<dt><code>--no-uefi-secure-boot</code></dt>
<dd>do not install an image usable with UEFI Secure Boot, even if the system was currently started using it. This option is only available on EFI.</dd>
<dt><code>--product-version</code>=<i>STRING</i></dt>
<dd>use STRING as product version</dd>
<dt><code>--recheck</code></dt>
<dd>delete device map if it already exists</dd>
<dt><code>--removable</code></dt>
<dd>the installation device is removable. This option is only available on EFI.</dd>
<dt><code>-s</code>, <code>--skip-fs-probe</code></dt>
<dd>do not probe for filesystems in DEVICE</dd>
<dt><code>--target</code>=<i>TARGET</i></dt>
<dd>install GRUB for TARGET platform [default=i386-pc]; available targets: arm-coreboot, arm-efi, arm-uboot, arm64-efi, i386-coreboot, i386-efi, i386-ieee1275, i386-multiboot, i386-pc, i386-qemu, i386-xen, i386-xen_pvh, ia64-efi, mips-arc, mips-qemu_mips, mipsel-arc, mipsel-loongson, mipsel-qemu_mips, powerpc-ieee1275, riscv32-efi, riscv64-efi, sparc64-ieee1275, x86_64-efi, x86_64-xen</dd>
<dt><code>--uefi-secure-boot</code></dt>
<dd>install an image usable with UEFI Secure Boot. This option is only available on EFI and if the grub-efi-amd64-signed package is installed.</dd>
<dt>-?, <code>--help</code></dt>
<dd>give this help list</dd>
<dt><code>--usage</code></dt>
<dd>give a short usage message</dd>
<dt><code>-V</code>, <code>--version</code></dt>
<dd>print program version</dd></dl>
<p> Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options. </p>
<p> INSTALL_DEVICE must be system device filename. grub-install copies GRUB images into boot/grub. On some platforms, it may also install GRUB into the boot sector.</p>
<h2>Reporting Bugs</h2>
<p>Report bugs to &lt;bug-grub [at] gnu.org&gt;.</p>
<h2>See Also</h2>
<p><code><a href="/docs/linux/man/8-grub-mkconfig/">grub-mkconfig</a></code>(8), <code><a href="/docs/linux/man/1-grub-mkimage/">grub-mkimage</a></code>(1), <code><a href="/docs/linux/man/1-grub-mkrescue/">grub-mkrescue</a></code>(1) The full documentation for <code>grub-install</code> is maintained as a Texinfo manual. If the <code>info</code> and <code>grub-install</code> programs are properly installed at your site, the command</p>
<dl>
<dd><code>info grub-install</code></dd></dl>
<p> should give you access to the complete manual. </p>
