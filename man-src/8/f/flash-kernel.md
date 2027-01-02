---
title: "flash-kernel(8)"
name: "flash-kernel"
section: "8"
letter: "f"
url: "/docs/linux/man/8-flash-kernel/"
description: "flash-kernel – put kernel and initramfs in boot location"
---

<p>flash-kernel – put kernel and initramfs in boot location</p> <h2>SYNOPSIS</h2>
<pre><code>flash-kernel [--supported] [--force] [kvers]</code></pre><h2>DESCRIPTION</h2>
<p>flash-kernel is a script which will put the kernel and initramfs in the boot location of embedded devices that don't load the kernel and initramfs directly from /boot. flash-kernel supports devices that boot from flash memory (hence the name) as well as some devices that require a special boot image on the disk.</p>
<p>Optionally, it can be passed a version of the kernel to flash; only the highest version will be flashed and other versions will be ignored unless the --force option is used. Kernel and initrd are read from /boot.</p>
<p>Note that when the --force the kernel can be overwritten with the current version whenever a package is installed which changes the kernel, initramfs etc. Therefore this is only really useful for one-off testing.</p>
<p>Prior to flashing the kernel, a check is performed to verify that the subarchitectures of the machine and the image to be flashed match. Valid filenames for images to flash are suffixed with the subarchitecture.</p>
<p>If the --supported option is used, flash-kernel will test to see if the hardware is supported, and return a true or false value.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>FK_MACHINE</dt> 
<dd>Specify a specific machine, overriding the autodetection, also see the description of <b>/etc/flash-kernel/machine</b> below. Can be set to `none' to disable flash-kernel. This can be used when installing flash-kernel into a chroot, for example while preparing a filesystem image. <b>WARNING: Take great care when running flash-kernel in a chroot, since the</b> <b>choice of machine may cause host filesystem partitions to be mounted and</b> <b>modified.</b>  </dd> 
<dt>FK_IGNORE_EFI</dt> 
<dd>Skip EFI detection when this variable is set to `yes'. Normally, flash-kernel will abort if it detects that the system is running in EFI mode.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/usr/share/flash-kernel/db/all.db</b></dt> 
<dd>The database of machines which flash-kernel knows about. See <b>/usr/share/doc/flash-kernel/README.gz</b> For information on the database fields.</dd> 
<dt><b>/etc/default/flash-kernel</b></dt> 
<dd>may contain the following variables:</dd>
<dd><i>LINUX_KERNEL_CMDLINE</i>, which is used by bootscripts to set kernel command line options, overriding the firmwares defaults (e.g. u-boot's ${bootargs}).</dd> 
 
<dd><i>LINUX_KERNEL_CMDLINE_DEFAULTS</i>, which is used by bootscripts to set kernel options which should be overrideable by the firmware's defaults (e.g. u-boot's ${bootargs}).</dd> 
 
<dd><i>NO_CREATE_DOT_BAK_FILES</i>, which if set to &quot;true&quot; or &quot;yes&quot; will prevent flash-kernel from creating backup &quot;.bak&quot; versions of kernel, initrd, and dtb files when installing a new version. The default is to create such backups to aid in recovery from failed updates.</dd> 
 
<dd><i>MTD_BACKUP_DIR</i>, which if set, names a directory to which flash-kernel will write copies of files which would not normally be accessible in the regular filesystem (either written to a raw flash partition or to a firmware partition which is not normally mounted). If unset defaults to <i>/var/backups/flash-kernel.</i> Set to &quot;none&quot; to disable.</dd></dl>
<dl> 
<dt><b>/etc/flash-kernel/db</b></dt> 
<dd>Local overrides to the database of machines</dd> 
<dt><b>/etc/flash-kernel/machine</b></dt> 
<dd>If present this can be used to override the machine autodetection. The contents must be a string which matches an entry in the database. Or `none' to disable flash-kernel. <b>/etc/flash-kernel/ignore-efi</b> If present, the contents of this file are used to set the value of the FK_IGNORE_EFI environment variable.</dd>
</dl> <h2>AUTHOR</h2>
<p>Martin Michlmayr &lt;tbm@cyrius.com&gt;</p>
