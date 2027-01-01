---
title: "umount.crypt_LUKS(8)"
name: "umount-crypt_luks"
section: "8"
letter: "u"
url: "/docs/linux/man/8-umount-crypt_luks/"
description: "umount.crypt – unmount a dm-crypt encrypted volume"
---

<p>umount.crypt - unmount a dm-crypt encrypted volume</p> <h2>Syntax</h2>
<p><b>umount.crypt</b> [<b>-n</b>] <i>directory</i></p> <h2>Options</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>This option is ignored (originally is &quot;force unmount for NFS&quot;).</dd> 
<dt><b>-n</b></dt> 
<dd>Do not update /etc/mtab.</dd> 
<dt><b>-r</b></dt> 
<dd>Try mounting read-only if unmounting fails. This option is currently not implemented and is ignored.</dd>
</dl> <h2>Description</h2>
<p>umount.crypt will unmount <i>directory</i> and disassociates the underlying crypto device, and loop device if such was used.</p>
