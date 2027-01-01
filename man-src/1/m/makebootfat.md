---

title: "makebootfat(1)"
name: "makebootfat"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makebootfat/"
description: "makebootfat ‐ Makebootfat Bootable FAT Disk Creation"
---

<p>makebootfat ‐ Makebootfat Bootable FAT Disk Creation</p> <h2>SYNOPSIS</h2>
<pre><code>makebootfat [options] IMAGE</code></pre><h2>DESCRIPTION</h2>
<p>This utility creates a bootable FAT filesystem and populates it with files and boot tools.</p>
<p>It is mainly designed to create bootable USB and Fixed disk for the AdvanceCD project.</p>
<p>The official site of AdvanceCD and makebootfat is:</p>

<p>http://advancemame.sourceforge.net/</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>‐o, ‐‐output DEVICE</b></dt> 
<dd>Specify the output device. It must be the device where you want to setup the filesystem. You can use the special ˝usb˝ value to automatically select the USB Mass Storage device connected at the system. This option is always required.</dd> 
<dt><b>‐b, ‐‐boot FILE</b></dt> 
 
<dt><b>‐1, ‐‐boot‐fat12 FILE</b></dt> 
 
<dt><b>‐2, ‐‐boot‐fat16 FILE</b></dt> 
 
<dt><b>‐3, ‐‐boot‐fat32 FILE</b></dt> 
<dd>Specify the FAT boot sector images to use. The ‐b option uses the same sector for all the FAT types. The other options can be used to specify a different sector for different FAT types. The FAT types for which a boot sector is not specified are not used. This option is always required.</dd> 
<dt><b>‐m, ‐‐mbr FILE</b></dt> 
<dd>Specify the MBR sector image to use. If this option is specified a partition table is created on the disk. Otherwise the disk is filled without a partition table like a floppy disk.</dd> 
<dt><b>‐F, ‐‐mbrfat</b></dt> 
<dd>Change the MBR image specified with the ‐m option to pretend to be a FAT filesystem starting from the first sector of the disk. This allows booting from USB‐FDD (Floppy Disk Drive) also using a partition table generally required by USB‐HDD (Hard Disk Drive). The MBR image specified with the ‐m option must have executable code positioned like a FAT boot sector. You can use the included ‘mbrfat.bin’ file.</dd> 
<dt><b>‐c, ‐‐copy FILE</b></dt> 
<dd>Copy the specified file in the root directory of the disk. The file is copied using the readonly attribute.</dd> 
<dt><b>‐x, ‐‐exclude FILE</b></dt> 
<dd>Exclude the specified files and subdirectories in the IMAGE directory to copy. The path must be specified using the same format used in the IMAGE directory specification.</dd> 
<dt><b>‐X, ‐‐syslinux2</b></dt> 
<dd>Enforce the syslinux 2.xx FAT limitations. Syslinux 2.xx doesn’t support FAT32 at all, and FAT16 with 64 and 128 sectors per cluster formats. This option excludes all the FAT formats not supported by syslinux. Please note that it limits the maximum size of filesystem to 1 GB.</dd> 
<dt><b>‐Y, ‐‐syslinux3</b></dt> 
<dd>Enforce the syslinux 3.xx FAT support. Syslinux 3.00 supports all the FAT types and sizes but it requires a special customisation of the boot sector and of the file ‘ldlinux.sys’. This option does this customisation without the need to use the syslinux installer if the ‘ldlinux.sys’ file is copied on disk with the ‐c option.</dd> 
<dt><b>‐Z, ‐‐zip</b></dt> 
<dd>If possible force the ZIP‐Disk compatibility. It sets a geometry of 32 sectors and 64 heads. It also uses the 4’th partition entry in the partition table. It’s required to boot also in USB‐ZIP mode.</dd> 
<dt><b>‐P, ‐‐partition</b></dt> 
<dd>Ensure to operate on a partition and not on a disk.</dd> 
<dt><b>‐D, ‐‐disk</b></dt> 
<dd>Ensure to operate on a disk and not on a partition.</dd> 
<dt><b>‐L, ‐‐label LABEL</b></dt> 
<dd>Set the FAT label. The label is a string of 11 chars.</dd> 
<dt><b>‐O, ‐‐oem OEM</b></dt> 
<dd>Set the FAT OEM name. The OEM name is a string of 11 chars.</dd> 
<dt><b>‐S, ‐‐serial SERIAL</b></dt> 
<dd>Set the FAT serial number. The serial number is a 32 bit unsigned integer.</dd> 
<dt><b>‐E, ‐‐drive DRIVE</b></dt> 
<dd>Set the BIOS drive to setup in the FAT boot sector. Generally this value is ignored by boot sectors, with the exception of the FAT12 and FAT16 FreeDOS boot sectors that require the correct value or the value 255 to force auto detection.</dd> 
<dt><b>‐v, ‐‐verbose</b></dt> 
<dd>Print some information on the device and on the filesystem created.</dd> 
<dt><b>‐i, ‐‐interactive</b></dt> 
<dd>Show the errors in a message box. Only for Windows.</dd> 
<dt><b>‐h, ‐‐help</b></dt> 
<dd>Print a short help.</dd> 
<dt><b>‐V, ‐‐version</b></dt> 
<dd>Print the version number.</dd> 
<dt><b>IMAGE</b></dt> 
<dd>Directory image to copy on the disk. All the files and subdirectories present in this directory are copied on the disk.</dd>
</dl> <h2>DISKS AND PARTITIONS NAMES</h2>
<p>In Linux disk devices are named /dev/hdX or /dev/sdX where X is a letter. Partition devices are named /dev/hdXN or /dev/sdXN where X is a letter and N a digit.</p>
<p>In Windows disk devices are named \\.\PhysicalDriveN where N is a digit. Partition devices are named \\.\X: where X is a letter, but sometimes \\.\X: is a disk and not a partition, for example on floppies and on all the USB Mass Storage devices without a partition table.</p> <h2>SYSLINUX</h2>
<p>To make a bootable FAT using syslinux you must use the ‐X option for syslinux version 2.xx or the ‐Y option for syslinux version 3.xx. You must also copy in the root directory of the disk the files:</p> <p><i>ldlinux.sys</i> The syslinux loader.</p>
<p><i>syslinux.cfg</i> The syslinux configuration file.</p>
<p><i>linux</i> The Linux kernel image (the file name may be different).</p>
<p><i>initrd.img</i> The initrd filesystem (the file name may be different or missing).</p> <p>You must also specify the ‘ldlinux.bss’ boot sector with the ‐b option and possibly the ‘mbr.bin’ MBR sector with the ‐m option. Both the sector images are present in the syslinux package.</p>
<p>For example:</p>

<p>makebootfat ‐o usb \</p><p>	‐Y \</p>
<p>	‐b ldlinux.bss ‐m mbr.bin \</p>
<p>	‐c ldlinux.sys ‐c syslinux.cfg \</p>
<p>	‐c linux ‐c initrd.img \</p>
<p>	image</p>
 <h2>LOADLIN AND FREEDOS</h2>
<p>To make a bootable FAT using loadlin and FreeDOS you must copy in the root directory of the disk the files:</p> <p><i>kernel.sys</i> The FreeDOS kernel. Remember to use the ˝32˝ kernel version to support FAT32.</p>
<p><i>command.com</i> The FreeDOS shell.</p>
<p><i>autoexec.bat</i> Used to start loadlin.</p>
<p><i>loadlin.exe</i> The loadlin executable.</p>
<p><i>linux</i> The Linux kernel image (the file name may be different).</p>
<p><i>initrd.img</i> The initrd filesystem (the file name may be different or missing).</p> <p>You must also specify the FreeDOS boot sectors available on the FreeDOS ‘sys’ source package with the ‐1, ‐2, ‐3 option. For the MBR you can use the sectors image available on the FreeDOS ‘fdisk’ source package.</p>
<p>For example:</p>

<p>makebootfat ‐o /dev/hda1 \</p><p>	‐E 255 \</p>
<p>	‐1 fat12com.bin ‐2 fat16com.bin ‐3 fat32lba.bin \</p>
<p>	‐c kernel.sys ‐c command.com \</p>
<p>	‐c autoexec.bat ‐c loadlin.exe \</p>
<p>	‐c linux ‐c initrd.img \</p>
<p>	image</p>
 <h2>MULTI STANDARD USB BOOTING</h2>
<p>The BIOS USB boot support is generally differentiated in three categories: USB‐HDD, USB‐FDD and USB‐ZIP.</p>
<p>The USB‐HDD (Hard Disk Drive) standard is the preferred choice and it requires the presence of a partition table in the first sector of the disk. You can create this type of disk using the ‐m option.</p>
<p>The USB‐FDD (Floppy Disk Drive) standard requires the presence of a filesystem starting from the first sector of the disk without a partition table. You can create this type of disk without using the ‐m option.</p>
<p>The USB‐ZIP (ZIP Drive) standard requires the presence of a device with a very specific geometry. Specifically, it requires a geometry with 32 sectors and 64 heads. It also requires the presence of a partition table with only a bootable partition in the fourth entry. You can create this type of disk using the ‐m and ‐Z option.</p>
<p>Generally these standards are incompatible, but using the ‐m, ‐F and ‐Z options you can create a disk compatible with all of them.</p>
<p>To use the ‐F option, the MBR image specified must follow the constrains:</p>
<ul> <li>It must start with a standard FAT 3 bytes jump instruction.</li> <li>It must have the bytes from address 3 to 89 (included) unused.</li>
</ul>
<p>And example of such image is in the ‘mbrfat.bin’ file.</p>
<p>For example to create a syslinux image:</p>

<p>makebootfat ‐o usb \</p><p>	‐Y \</p>
<p>	‐Z \</p>
<p>	‐b ldlinux.bss ‐m mbrfat.bin ‐F \</p>
<p>	‐c ldlinux.sys ‐c syslinux.cfg \</p>
<p>	‐c linux ‐c initrd.img \</p>
<p>	image</p>
 <p>and for a FreeDOS and loadlin image:</p>

<p>makebootfat ‐o usb \</p><p>	‐E 255 \</p>
<p>	‐Z \</p>
<p>	‐1 fat12com.bin ‐2 fat16com.bin ‐3 fat32chs.bin \</p>
<p>	‐m mbrfat.bin ‐F \</p>
<p>	‐c kernel.sys ‐c command.com \</p>
<p>	‐c autoexec.bat ‐c loadlin.exe \</p>
<p>	‐c linux ‐c initrd.img \</p>
<p>	image</p>
 <p>Please note that FreeDos has some problems booting from USB. It works only on very few conditions.</p> <h2>EXCLUSION</h2>
<p>To exclude some files or directories in the image copy, you can use the ‐x option using the same path specification which are you using for the image directory.</p>
<p>For example, if you need to exclude the ‘isolinux’ and ‘syslinux’ subdirectories from the ‘image’ directory you can use the command:</p>

<p>makebootfat ... \</p><p>	‐x image/isolinux \</p>
<p>	‐x image/syslinux \</p>
<p>	image</p>
 <h2>COPYRIGHT</h2>
<p>This file is Copyright (C) 2004, 2005 Andrea Mazzoleni</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-syslinux/">syslinux</a>(1), mkdosfs(1), dosfsck(1)</p>
