---
title: "Config::Model::models::Fstab::FsLine(3)"
name: "config-model-models-fstab-fsline"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-fstab-fsline/"
description: "Config::Model::models::Fstab::FsLine – Configuration class Fstab::FsLine"
---

<p>Config::Model::models::Fstab::FsLine – Configuration class Fstab::FsLine</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p>
<p>data of one /etc/fstab line</p> <h2>Elements</h2> <h3>fs_spec</h3>
<p>block special device or remote filesystem to be mounted. <i> Mandatory. Type uniline. </i></p> <h3>fs_file</h3>
<p>mount point for the filesystem. <i> Mandatory. Type uniline. </i></p> <h3>fs_vfstype</h3>
<p>file system type. <i> Mandatory. Type enum. choice: 'auto', 'davfs', 'ext2', 'ext3', 'ext4', 'swap', 'proc', 'iso9660', 'vfat', 'usbfs', 'ignore', 'nfs', 'nfs4', 'none', 'ignore', 'debugfs'. </i></p>
<p>Here are some explanations on the possible values:</p>
<dl> 
<dt>'auto'</dt> 
<dd>file system type is probed by the kernel when mounting the device</dd> 
<dt>'davfs'</dt> 
<dd>WebDav access</dd> 
<dt>'ext2'</dt> 
<dd>Common Linux file system.</dd> 
<dt>'ext3'</dt> 
<dd>Common Linux file system with journaling</dd> 
<dt>'ignore'</dt> 
<dd>unused disk partition</dd> 
<dt>'iso9660'</dt> 
<dd>CD-ROM or DVD file system</dd> 
<dt>'proc'</dt> 
<dd>Kernel info through a special file system</dd> 
<dt>'usbfs'</dt> 
<dd>USB pseudo file system. Gives a file system view of kernel data related to usb</dd> 
<dt>'vfat'</dt> 
<dd>Older Windows file system often used on removable media</dd>
</dl> <h3>fs_mntopts</h3>
<p>mount options associated with the filesystem. <i> Optional. Type warped_node. </i></p> <h3>fs_freq</h3>
<p>Specifies if the file system needs to be dumped. <i> Optional. Type enum. choice: '0', '1'. </i></p>
<dl> 
<dt>default value :</dt> 
<dd>0</dd>
</dl> <h3>fs_passno - fsck pass number</h3>
<p>used by the <b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8) program to determine the order in which filesystem checks are done at reboot time. <i> Optional. Type integer. </i></p>
<dl> 
<dt>default value :</dt> 
<dd>0</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>cme</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>Dominique Dumont</dt> 

</dl> <h2>COPYRIGHT</h2>
<dl> 
<dt>2010,2011 Dominique Dumont</dt> 

</dl> <h2>LICENSE</h2>
<dl> 
<dt>LGPL2</dt> 

</dl>
