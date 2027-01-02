---
title: "mvrefind(8)"
name: "mvrefind"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mvrefind/"
description: "mvrefind – Move a rEFInd installation from one location to another"
---

<p>any later version</p><h2>NAME</h2>
<p>mvrefind - Move a rEFInd installation from one location to another</p> <h2>SYNOPSIS</h2>
<pre><code>mvrefind SOURCE DEST</code></pre><h2>DESCRIPTION</h2>
<p>Move a rEFInd installation from <i>SOURCE</i> to <i>DEST</i>, where both <i>SOURCE</i> and <i>DEST</i> are directories on the EFI System Partition (ESP), with <i>SOURCE</i> containing a working rEFInd installation. This operation entails taking several actions:</p>

<dl> 
<dt><b>*</b></dt> 
<dd>Renaming the <i>SOURCE</i> directory to <i>DEST</i>.  </dd> 
<dt><b>*</b></dt> 
<dd>Renaming the rEFInd binary to a suitable value given the new destination. For instance, if <i>DEST</i> is EFI/BOOT on the EFI System Partition (ESP), the rEFInd binary should be <i>bootx64.efi</i> (or something similar but with a different architecture code).  </dd> 
<dt><b>*</b></dt> 
<dd>Altering the computer's NVRAM entries to point to rEFInd at its new location.  </dd> 
<dt><b>*</b></dt> 
<dd>If Shim is detected, renaming operations and NVRAM entry pointers are adjusted appropriately.  </dd> 
<dt><b>*</b></dt> 
<dd>If the <i>DEST</i> exists, its contents are preserved.  </dd>
</dl>
<p>Broadly speaking, <i>mvrefind</i> understands three types of locations for both <i>SOURCE</i> and <i>DEST</i>, relative to the root of the ESP:</p>

<dl> 
<dt><b>*</b></dt> 
<dd><b>EFI/BOOT</b> -- The <i>bootx64.efi</i> (or similar for other architectures) filename in this location is the &quot;fallback filename,&quot; which is used by removable boot media and as a boot loader of last resort on hard disks. Some EFIs can't remember their normal boot entries, and on them, rEFInd must be installed here (or as the Windows boot loader). When this directory is the <i>DEST</i> and it already exists, the existing <i>EFI/BOOT</i> is backed up to <i>EFI/BOOT-rEFIndBackup</i>; and if the <i>SOURCE</i> is <i>EFI/BOOT</i> and <i>EFI/BOOT-rEFIndBackup</i> exists, it is renamed to <i>EFI/BOOT</i> after rEFInd is moved to its destination.  </dd> 
<dt><b>*</b></dt> 
<dd><b>EFI/Microsoft/boot</b> -- The <i>bootmgfw.efi</i> file in this location normally holds the Windows boot loader. Machines with broken EFIs may refuse to accept or remember proper boot entries and will instead boot this entry in preference to all others. In such cases, using rEFInd requires moving the Microsoft boot loader elsewhere and replacing it with rEFInd. When this directory is the <i>DEST</i>, <i>mvrefind</i> moves the original <i>bootmgfw.efi</i> file down one level (to <i>EFI/Microsoft</i>) and stores <i>refind_x64.efi</i> (or Shim) in that location. When moving from <i>EFI/Microsoft/boot</i>, this process is reversed.  </dd> 
<dt><b>*</b></dt> 
<dd><b>Anything else</b> -- Any other <i>SOURCE</i> or <i>DEST</i> location is treated as a regular rEFInd installation, with a proper NVRAM entry created by <i>efibootmgr</i>.  </dd>
</dl>
<p><i>mvrefind</i> attempts to identify the ESP and refuses to move between the ESP and any other partition. When it does move files, it moves the main rEFInd binary, the <i>refind.conf</i> file, any identified Shim binary, and the <i>icons</i>, <i>icons-backup</i>, <i>drivers_*</i>, and <i>keys</i> subdirectories. If other rEFInd files or directories are present in <i>SOURCE</i> (such as a custom theme/icons directory), they will not be moved. If <i>SOURCE</i> is empty after the specified files and subdirectories are moved, <i>SOURCE</i> will be deleted.</p>
 <h2>AUTHORS</h2>
<p>Primary author: Roderick W. Smith (rodsmith@rodsbooks.com)</p>
 <h2>SEE ALSO</h2>
<p><b>mkrlconf</b>(8), <b>refind-install</b>(8), <b>refind-sb-healthcheck</b>(8).</p>
<p><i>https://www.rodsbooks.com/refind/</i></p>
 <h2>AVAILABILITY</h2>
<p>The <b>mvrefind</b> command is part of the <i>rEFInd</i> package and is available from Roderick W. Smith.</p>
