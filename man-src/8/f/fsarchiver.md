---
title: "fsarchiver(8)"
name: "fsarchiver"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fsarchiver/"
description: "fsarchiver – filesystem archiver"
---

<p>fsarchiver – filesystem archiver</p>
 <h2>DESCRIPTION</h2>
<p>fsarchiver is a system tool that allows you to save the contents of a filesystem to a compressed archive file. The filesystem contents can be restored on a device which has a different size and it can be restored on a different filesystem. Unlike tar/dar, fsarchiver also creates the filesystem when it extracts the data to devices. Everything is checksummed in the archive in order to protect the data. If the archive is corrupt, you just lose the current file, not the whole archive.</p>
 <h2>LINKS</h2> <h3>Official project homepage:</h3>
<p>http://www.fsarchiver.org</p> <h3>Quick Start guide:</h3>
<p>http://www.fsarchiver.org/quickstart/</p> <h3>Git repository:</h3>
<p>https://github.com/fdupoux/fsarchiver</p> <h3>Report a bug:</h3>
<p>https://github.com/fdupoux/fsarchiver/issues</p>
 <h2>SYNOPSIS</h2>
<p>fsarchiver [ options ] savefs archive device ...</p><p>fsarchiver [ options ] restfs archive id=n,dest=device[,mkfs=fstype,mkfsopt=options,label=newlabel,uuid=newuuid] ...</p><p>fsarchiver [ options ] savedir archive directory ...</p><p>fsarchiver [ options ] restdir archive destination</p><p>fsarchiver [ options ] archinfo archive</p><p>fsarchiver [ options ] probe [detailed]</p><h2>COMMANDS</h2>
<dl> 
<dt><b>savefs</b></dt> 
<dd>Save <i>device</i> filesystem to <i>archive</i>.</dd> 
<dt><b>restfs</b></dt> 
<dd>Restore filesystems from <i>archive</i>. This overwrites the existing data on <i>device</i>. Zero-based index <i>n</i> indicates the part of the archive to restore. Optionally, a filesystem may be converted to <i>fstype</i> and extra mkfs <i>options</i> specified. <i>newlabel</i> and <i>newuuid</i> override values stored in the archive.  </dd> 
<dt><b>savedir</b></dt> 
<dd>Save <i>directories</i> to <i>archive</i> (similar to a compressed tarball).</dd> 
<dt><b>restdir</b></dt> 
<dd>Restore data from <i>archive</i> which is not based on a filesystem to <i>destination</i>.</dd> 
<dt><b>archinfo</b></dt> 
<dd>Show information about an existing <i>archive</i> file and its contents.</dd> 
<dt><b>probe</b></dt> 
<dd>Show list of filesystems detected on the disks.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help and information about how to use fsarchiver with examples.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show program version and exit.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Verbose mode (can be used several times to increase the level of details). The details will be printed to the console.</dd> 
<dt><b>-o, --overwrite</b></dt> 
<dd>Overwrite the archive if it already exists instead of failing.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Debug mode (can be used several times to increase the level of details). The details will be written in /var/log/fsarchiver.log.</dd> 
<dt><b>-x, --experimental</b></dt> 
<dd>Allow to save filesystems which support is considered experimental in fsarchiver.</dd> 
<dt><b>-A, --allow-rw-mounted</b></dt> 
<dd>Allow to save a filesystem which is mounted in read-write (live backup). By default fsarchiver fails with an error if the device is mounted in read-write mode which allows modifications to be done on the filesystem during the backup. Modifications can drive to inconsistencies in the backup. Using LVM snapshots is the recommended way to make backups since it will provide consistency, but it is only available for filesystems which are on LVM logical volumes. Deleted files during the backup process are ignored when this option is used.</dd> 
<dt><b>-a, --allow-no-acl-xattr</b></dt> 
<dd>Allow to save a filesystem when ACLs and extended attributes are not supported (or are disabled) by the kernel. By default fsarchiver fails with an error if it cannot access ACLs and extended attributes, since they would not be saved. If you do not need ACLs and extended attributes preserved then it is safe to use this option.</dd> 
<dt><b>-e pattern, --exclude=pattern</b></dt> 
<dd>Exclude files and directories that match specified pattern. The pattern can contain shell wildcards such as * and ? or may be either a simple file/dir name or an absolute file/dir path. You must use quotes around the pattern each time you use wildcards, else it would be interpreted by the shell. The wildcards must be interpreted by fsarchiver. See examples below for more details about this option.</dd> 
<dt><b>-L label, --label=label</b></dt> 
<dd>Set the label of the archive: it is just a comment about its contents. It can be used to remember a particular thing about the archive or the state of the filesystem for instance.</dd> 
<dt><b>-z level, --compress=level</b></dt> 
<dd>Legacy compression levels are between 0 (very fast) and 9 (very good). The memory requirement increases a lot with the best compression levels, and it is multiplied by the number of compression threads (option -j). Level 9 is considered as an extreme compression level and requires an huge amount of memory to run. For more details please read this page: http://www.fsarchiver.org/compression/</dd> 
<dt><b>-Z level, --zstd=level</b></dt> 
<dd>Zstd compression levels are between 1 (very fast) and 22 (very good). The memory requirement increases a lot with the best compression levels, and it is multiplied by the number of compression threads (option -j). Levels above 20 are considered as extreme compression levels and requires an huge amount of memory to run. For more details please read this page: http://www.fsarchiver.org/compression/</dd> 
<dt><b>-s mbsize, --split=mbsize</b></dt> 
<dd>Split the archive into several files of mbsize megabytes each.</dd> 
<dt><b>-j count, --jobs=count</b></dt> 
<dd>Create more than one (de)compression thread. Useful on multi-core CPUs. By default fsarchiver will only use one (de)compression thread (-j 1) and then only one logical processor will be used for the task. You should use this option if you have a multi-core CPU or more than one physical CPU on your computer. The typical way to use it is to specify the number of logical processors available so that all the processing power is used to (de)compress the archive very quickly. You may also want to use all logical processors but one so that your system stays responsive for other applications.</dd> 
<dt><b>-c password, --cryptpass=password</b></dt> 
<dd>Encrypt/decrypt data in archive. Password length: 6 to 64 characters. You can either provide a real password or a dash (-c -). Use the dash if you do not want to provide the password in the command line. It will be prompted in the terminal instead.  </dd>
</dl> <h2>EXAMPLES</h2> <h3>save only one filesystem (/dev/sda1) to an archive:</h3>
<p>fsarchiver savefs /data/myarchive1.fsa /dev/sda1</p> <h3>save two filesystems (/dev/sda1 and /dev/sdb1) to an archive:</h3>
<p>fsarchiver savefs /data/myarchive2.fsa /dev/sda1 /dev/sdb1</p> <h3>restore the first filesystem from an archive (first = number 0):</h3>
<p>fsarchiver restfs /data/myarchive2.fsa id=0,dest=/dev/sda1</p> <h3>restore the second filesystem from an archive (second = number 1):</h3>
<p>fsarchiver restfs /data/myarchive2.fsa id=1,dest=/dev/sdb1</p> <h3>restore two filesystems from an archive (number 0 and 1):</h3>
<p>fsarchiver restfs /data/arch2.fsa id=0,dest=/dev/sda1 id=1,dest=/dev/sdb1</p> <h3>restore a filesystem from an archive and convert it to reiserfs:</h3>
<p>fsarchiver restfs /data/myarchive1.fsa id=0,dest=/dev/sda1,mkfs=reiserfs</p> <h3>restore a filesystem from an archive and specify extra mkfs options:</h3>
<p>fsarchiver restfs /data/myarchive1.fsa id=0,dest=/dev/sda1,mkfs=ext4,mkfsopt=&quot;-I 256&quot;</p> <h3>restore a filesystem from an archive and specify a new filesystem label:</h3>
<p>fsarchiver restfs /data/myarchive1.fsa id=0,dest=/dev/sda1,label=root</p> <h3>restore a filesystem from an archive and specify a new filesystem UUID:</h3>
<p>fsarchiver restfs /data/myarchive1.fsa id=0,dest=/dev/sda1,uuid=5f6e5f4f-dc2a-4dbd-a6ea-9ca997cde75e</p> <h3>save the contents of /usr/src/linux to an archive (similar to tar):</h3>
<p>fsarchiver savedir /data/linux-sources.fsa /usr/src/linux</p> <h3>save a filesystem (/dev/sda1) to an archive split into volumes of 680MB:</h3>
<p>fsarchiver savefs -s 680 /data/myarchive1.fsa /dev/sda1</p> <h3>save a filesystem and exclude all files/dirs called 'pagefile.*':</h3>
<p>fsarchiver savefs /data/myarchive.fsa /dev/sda1 --exclude='pagefile.*'</p> <h3>generic exclude for 'share' such as '/usr/share' and '/usr/local/share':</h3>
<p>fsarchiver savefs /data/myarchive.fsa --exclude=share</p> <h3>absolute exclude valid for '/usr/share' but not for '/usr/local/share':</h3>
<p>fsarchiver savefs /data/myarchive.fsa --exclude=/usr/share</p> <h3>save a filesystem (/dev/sda1) to an encrypted archive:</h3>
<p>fsarchiver savefs -c mypassword /data/myarchive1.fsa /dev/sda1</p> <h3>same as before but prompt for password in the terminal:</h3>
<p>fsarchiver savefs -c - /data/myarchive1.fsa /dev/sda1</p> <h3>extract an archive made of simple files to /tmp/extract:</h3>
<p>fsarchiver restdir /data/linux-sources.fsa /tmp/extract</p> <h3>show information about an archive and its filesystems:</h3>
<p>fsarchiver archinfo /data/myarchive2.fsa</p>
 <h2>WARNING</h2>
<p><b>fsarchiver</b> is considered stable for Linux filesystems such as EXT4 and XFS but unstable for NTFS.</p>
 <h2>AUTHOR</h2>
<p>fsarchiver was written by Francois Dupoux. It is released under the GPL2 (GNU General Public License version 2). This manpage was written by Ilya Barygin and Francois Dupoux.</p>
