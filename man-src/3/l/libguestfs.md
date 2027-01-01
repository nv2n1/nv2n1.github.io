---
title: "libguestfs(3)"
name: "libguestfs"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libguestfs/"
description: "guestfs – Library for accessing and modifying virtual machine images"
---

<p>guestfs – Library for accessing and modifying virtual machine images</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;guestfs.h&gt;
 
 guestfs_h *g = guestfs_create ();
 guestfs_add_drive (g, "guest.img");
 guestfs_launch (g);
 guestfs_mount (g, "/dev/sda1", "/");
 guestfs_touch (g, "/hello");
 guestfs_umount (g, "/");
 guestfs_shutdown (g);
 guestfs_close (g);
 cc prog.c -o prog -lguestfs
or:
 cc prog.c -o prog `pkg-config libguestfs --cflags --libs`</code></pre><h2>DESCRIPTION</h2>
<p>Libguestfs is a library for accessing and modifying disk images and virtual machines.</p>
<p>This manual page documents the C API.</p>
<p>If you are looking for an introduction to libguestfs, see the web site: http://libguestfs.org/</p>
<p>Each virt tool has its own man page (for a full list, go to &quot;SEE ALSO&quot; at the end of this file).</p>
<p>Other libguestfs manual pages:</p>
<dl> 
<dt><b><a href="/docs/linux/man/1-guestfs-faq/">guestfs-faq</a></b>(1)</dt> 
<dd>Frequently Asked Questions (FAQ).</dd> 
<dt><b>guestfs-examples</b>(3)</dt> 
<dd>Examples of using the API from C. For examples in other languages, see &quot;USING LIBGUESTFS WITH OTHER PROGRAMMING LANGUAGES&quot; below.</dd> 
<dt><b><a href="/docs/linux/man/1-guestfs-recipes/">guestfs-recipes</a></b>(1)</dt> 
<dd>Tips and recipes.</dd> 
<dt><b><a href="/docs/linux/man/1-guestfs-performance/">guestfs-performance</a></b>(1)</dt> 
<dd>Performance tips and solutions.</dd> 
<dt><b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1)</dt> 
 
<dt><b><a href="/docs/linux/man/1-guestfs-testing/">guestfs-testing</a></b>(1)</dt> 
<dd>Help testing libguestfs.</dd> 
<dt><b><a href="/docs/linux/man/1-guestfs-building/">guestfs-building</a></b>(1)</dt> 
<dd>How to build libguestfs from source.</dd> 
<dt><b><a href="/docs/linux/man/1-guestfs-hacking/">guestfs-hacking</a></b>(1)</dt> 
<dd>Contribute code to libguestfs.</dd> 
<dt><b><a href="/docs/linux/man/1-guestfs-internals/">guestfs-internals</a></b>(1)</dt> 
<dd>How libguestfs works.</dd> 
<dt><b><a href="/docs/linux/man/1-guestfs-security/">guestfs-security</a></b>(1)</dt> 
<dd>Security information, including CVEs affecting libguestfs.</dd>
</dl> <h2>API OVERVIEW</h2>
<p>This section provides a gentler overview of the libguestfs API. We also try to group API calls together, where that may not be obvious from reading about the individual calls in the main section of this manual.</p> <h3>HANDLES</h3>
<p>Before you can use libguestfs calls, you have to create a handle. Then you must add at least one disk image to the handle, followed by launching the handle, then performing whatever operations you want, and finally closing the handle. By convention we use the single letter &quot;g&quot; for the name of the handle variable, although of course you can use any name you want.</p>
<p>The general structure of all libguestfs-using programs looks like this:</p>

<pre> guestfs_h *g = guestfs_create ();
 
 /* Call guestfs_add_drive additional times if there are
  * multiple disk images.
  */
 guestfs_add_drive (g, &quot;guest.img&quot;);
 
 /* Most manipulation calls won't work until you've launched
  * the handle 'g'.  You have to do this _after_ adding drives
  * and _before_ other commands.
  */
 guestfs_launch (g);
 
 /* Either: examine what partitions, LVs etc are available: */
 char **partitions = guestfs_list_partitions (g);
 char **logvols = guestfs_lvs (g);
 
 /* Or: ask libguestfs to find filesystems for you: */
 char **filesystems = guestfs_list_filesystems (g);
 
 /* Or: use inspection (see INSPECTION section below). */
 
 /* To access a filesystem in the image, you must mount it. */
 guestfs_mount (g, &quot;/dev/sda1&quot;, &quot;/&quot;);
 
 /* Now you can perform filesystem actions on the guest
  * disk image.
  */
 guestfs_touch (g, &quot;/hello&quot;);
 
 /* Synchronize the disk.  This is the opposite of guestfs_launch. */
 guestfs_shutdown (g);
 
 /* Close and free the handle 'g'. */
 guestfs_close (g);
</pre>
<p>The code above doesn't include any error checking. In real code you should check return values carefully for errors. In general all functions that return integers return -1 on error, and all functions that return pointers return &quot;NULL&quot; on error. See section &quot;ERROR HANDLING&quot; below for how to handle errors, and consult the documentation for each function call below to see precisely how they return error indications.</p>
<p>The code above does not <b><a href="/docs/linux/man/3-free/">free</a></b>(3) the strings and arrays returned from functions. Consult the documentation for each function to find out how to free the return value.</p>
<p>See <b>guestfs-examples</b>(3) for fully worked examples.</p> <h3>DISK IMAGES</h3>
<p>The image filename (&quot;guest.img&quot; in the example above) could be a disk image from a virtual machine, a <b><a href="/docs/linux/man/1-dd/">dd</a></b>(1) copy of a physical hard disk, an actual block device, or simply an empty file of zeroes that you have created through <b><a href="/docs/linux/man/3-posix_fallocate/">posix_fallocate</a></b>(3). Libguestfs lets you do useful things to all of these.</p>
<p>The call you should use in modern code for adding drives is &quot;guestfs_add_drive_opts&quot;. To add a disk image, allowing writes, and specifying that the format is raw, do:</p>

<pre> guestfs_add_drive_opts (g, filename,
                         GUESTFS_ADD_DRIVE_OPTS_FORMAT, &quot;raw&quot;,
                         -1);
</pre>
<p>You can add a disk read-only using:</p>

<pre> guestfs_add_drive_opts (g, filename,
                         GUESTFS_ADD_DRIVE_OPTS_FORMAT, &quot;raw&quot;,
                         GUESTFS_ADD_DRIVE_OPTS_READONLY, 1,
                         -1);
</pre>
<p>or by calling the older function &quot;guestfs_add_drive_ro&quot;. If you use the readonly flag, libguestfs won't modify the file. (See also &quot;DISK IMAGE FORMATS&quot; below).</p>
<p>Be extremely cautious if the disk image is in use, eg. if it is being used by a virtual machine. Adding it read-write will almost certainly cause disk corruption, but adding it read-only is safe.</p>
<p>You should usually add at least one disk image, and you may add multiple disk images. If adding multiple disk images, they usually have to be &quot;related&quot;, ie. from the same guest. In the API, the disk images are usually referred to as <i>/dev/sda</i> (for the first one you added), <i>/dev/sdb</i> (for the second one you added), etc.</p>
<p>Once &quot;guestfs_launch&quot; has been called you cannot add any more images. You can call &quot;guestfs_list_devices&quot; to get a list of the device names, in the order that you added them. See also &quot;BLOCK DEVICE NAMING&quot; below.</p> <h3>MOUNTING</h3>
<p>Before you can read or write files, create directories and so on in a disk image that contains filesystems, you have to mount those filesystems using &quot;guestfs_mount&quot; or &quot;guestfs_mount_ro&quot;. If you already know that a disk image contains (for example) one partition with a filesystem on that partition, then you can mount it directly:</p>

<pre> guestfs_mount (g, &quot;/dev/sda1&quot;, &quot;/&quot;);
</pre>
<p>where <i>/dev/sda1</i> means literally the first partition (1) of the first disk image that we added (<i>/dev/sda</i>). If the disk contains Linux LVM2 logical volumes you could refer to those instead (eg. <i>/dev/VG/LV</i>). Note that these are libguestfs virtual devices, and are nothing to do with host devices.</p>
<p>If you are given a disk image and you don’t know what it contains then you have to find out. Libguestfs can do that too: use &quot;guestfs_list_partitions&quot; and &quot;guestfs_lvs&quot; to list possible partitions and LVs, and either try mounting each to see what is mountable, or else examine them with &quot;guestfs_vfs_type&quot; or &quot;guestfs_file&quot;. To list just filesystems, use &quot;guestfs_list_filesystems&quot;.</p>
<p>Libguestfs also has a set of APIs for inspection of unknown disk images (see &quot;INSPECTION&quot; below). You might also want to look at higher level programs built on top of libguestfs, in particular <b><a href="/docs/linux/man/1-virt-inspector/">virt-inspector</a></b>(1).</p>
<p>To mount a filesystem read-only, use &quot;guestfs_mount_ro&quot;. There are several other variations of the &quot;guestfs_mount_*&quot; call.</p> <h3>FILESYSTEM ACCESS AND MODIFICATION</h3>
<p>The majority of the libguestfs API consists of fairly low-level calls for accessing and modifying the files, directories, symlinks etc on mounted filesystems. There are over a hundred such calls which you can find listed in detail below in this man page, and we don't even pretend to cover them all in this overview.</p>
<p>Specify filenames as full paths, starting with &quot;/&quot; and including the mount point.</p>
<p>For example, if you mounted a filesystem at &quot;/&quot; and you want to read the file called &quot;etc/passwd&quot; then you could do:</p>

<pre> char *data = guestfs_cat (g, &quot;/etc/passwd&quot;);
</pre>
<p>This would return &quot;data&quot; as a newly allocated buffer containing the full content of that file (with some conditions: see also &quot;DOWNLOADING&quot; below), or &quot;NULL&quot; if there was an error.</p>
<p>As another example, to create a top-level directory on that filesystem called &quot;var&quot; you would do:</p>

<pre> guestfs_mkdir (g, &quot;/var&quot;);
</pre>
<p>To create a symlink you could do:</p>

<pre> guestfs_ln_s (g, &quot;/etc/init.d/portmap&quot;,
               &quot;/etc/rc3.d/S30portmap&quot;);
</pre>
<p>Libguestfs will reject attempts to use relative paths and there is no concept of a current working directory.</p>
<p>Libguestfs can return errors in many situations: for example if the filesystem isn't writable, or if a file or directory that you requested doesn't exist. If you are using the C API (documented here) you have to check for those error conditions after each call. (Other language bindings turn these errors into exceptions).</p>
<p>File writes are affected by the per-handle umask, set by calling &quot;guestfs_umask&quot; and defaulting to 022. See &quot;UMASK&quot;.</p>
<p>Since libguestfs 1.18, it is possible to mount the libguestfs filesystem on a local directory, subject to some restrictions. See &quot;MOUNT LOCAL&quot; below.</p> <h3>PARTITIONING</h3>
<p>Libguestfs contains API calls to read, create and modify partition tables on disk images.</p>
<p>In the common case where you want to create a single partition covering the whole disk, you should use the &quot;guestfs_part_disk&quot; call:</p>

<pre> const char *parttype = &quot;mbr&quot;;
 if (disk_is_larger_than_2TB)
   parttype = &quot;gpt&quot;;
 guestfs_part_disk (g, &quot;/dev/sda&quot;, parttype);
</pre>
<p>Obviously this effectively wipes anything that was on that disk image before.</p> <h3>LVM2</h3>
<p>Libguestfs provides access to a large part of the LVM2 API, such as &quot;guestfs_lvcreate&quot; and &quot;guestfs_vgremove&quot;. It won't make much sense unless you familiarize yourself with the concepts of physical volumes, volume groups and logical volumes.</p>
<p>This author strongly recommends reading the LVM HOWTO, online at http://tldp.org/HOWTO/LVM-HOWTO/.</p> <h3>DOWNLOADING</h3>
<p>Use &quot;guestfs_cat&quot; to download small, text only files. This call cannot handle files containing any ASCII NUL (&quot;\0&quot;) characters. However the API is very simple to use.</p>
<p>&quot;guestfs_read_file&quot; can be used to read files which contain arbitrary 8 bit data, since it returns a (pointer, size) pair.</p>
<p>&quot;guestfs_download&quot; can be used to download any file, with no limits on content or size.</p>
<p>To download multiple files, see &quot;guestfs_tar_out&quot; and &quot;guestfs_tgz_out&quot;.</p> <h3>UPLOADING</h3>
<p>To write a small file with fixed content, use &quot;guestfs_write&quot;. To create a file of all zeroes, use &quot;guestfs_truncate_size&quot; (sparse) or &quot;guestfs_fallocate64&quot; (with all disk blocks allocated). There are a variety of other functions for creating test files, for example &quot;guestfs_fill&quot; and &quot;guestfs_fill_pattern&quot;.</p>
<p>To upload a single file, use &quot;guestfs_upload&quot;. This call has no limits on file content or size.</p>
<p>To upload multiple files, see &quot;guestfs_tar_in&quot; and &quot;guestfs_tgz_in&quot;.</p>
<p>However the fastest way to upload <i>large numbers of arbitrary files</i> is to turn them into a squashfs or CD ISO (see <b>mksquashfs</b>(8) and <b>mkisofs</b>(8)), then attach this using &quot;guestfs_add_drive_ro&quot;. If you add the drive in a predictable way (eg. adding it last after all other drives) then you can get the device name from &quot;guestfs_list_devices&quot; and mount it directly using &quot;guestfs_mount_ro&quot;. Note that squashfs images are sometimes non-portable between kernel versions, and they don't support labels or UUIDs. If you want to pre-build an image or you need to mount it using a label or UUID, use an ISO image instead.</p> <h3>COPYING</h3>
<p>There are various different commands for copying between files and devices and in and out of the guest filesystem. These are summarised in the table below.</p>
<dl> 
<dt><b>file</b> to <b>file</b></dt> 
<dd>Use &quot;guestfs_cp&quot; to copy a single file, or &quot;guestfs_cp_a&quot; to copy directories recursively. <p>To copy part of a file (offset and size) use &quot;guestfs_copy_file_to_file&quot;.</p> </dd> 
<dt><b>file</b> to <b>device</b></dt> 
 
<dt><b>device</b> to <b>file</b></dt> 
 
<dt><b>device</b> to <b>device</b></dt> 
<dd>Use &quot;guestfs_copy_file_to_device&quot;, &quot;guestfs_copy_device_to_file&quot;, or &quot;guestfs_copy_device_to_device&quot;. <p>Example: duplicate the contents of an LV:</p>  <pre> guestfs_copy_device_to_device (g,
         &quot;/dev/VG/Original&quot;, &quot;/dev/VG/Copy&quot;,
         /* -1 marks the end of the list of optional parameters */
         -1);
    </pre> <p>The destination (<i>/dev/VG/Copy</i>) must be at least as large as the source (<i>/dev/VG/Original</i>). To copy less than the whole source device, use the optional &quot;size&quot; parameter:</p>  <pre> guestfs_copy_device_to_device (g,
         &quot;/dev/VG/Original&quot;, &quot;/dev/VG/Copy&quot;,
         GUESTFS_COPY_DEVICE_TO_DEVICE_SIZE, 10000,
         -1);
    </pre> </dd> 
<dt><b>file on the host</b> to <b>file or device</b></dt> 
<dd>Use &quot;guestfs_upload&quot;. See &quot;UPLOADING&quot; above.</dd> 
<dt><b>file or device</b> to <b>file on the host</b></dt> 
<dd>Use &quot;guestfs_download&quot;. See &quot;DOWNLOADING&quot; above.</dd>
</dl> <h3>UPLOADING AND DOWNLOADING TO PIPES AND FILE DESCRIPTORS</h3>
<p>Calls like &quot;guestfs_upload&quot;, &quot;guestfs_download&quot;, &quot;guestfs_tar_in&quot;, &quot;guestfs_tar_out&quot; etc appear to only take filenames as arguments, so it appears you can only upload and download to files. However many Un*x-like hosts let you use the special device files <i>/dev/stdin</i>, <i>/dev/stdout</i>, <i>/dev/stderr</i> and <i>/dev/fd/N</i> to read and write from stdin, stdout, stderr, and arbitrary file descriptor N.</p>
<p>For example, <b><a href="/docs/linux/man/1-virt-cat/">virt-cat</a></b>(1) writes its output to stdout by doing:</p>

<pre> guestfs_download (g, filename, &quot;/dev/stdout&quot;);
</pre>
<p>and you can write tar output to a file descriptor &quot;fd&quot; by doing:</p>

<pre> char devfd[64];
 snprintf (devfd, sizeof devfd, &quot;/dev/fd/%d&quot;, fd);
 guestfs_tar_out (g, &quot;/&quot;, devfd);
</pre> <h3>LISTING FILES</h3>
<p>&quot;guestfs_ll&quot; is just designed for humans to read (mainly when using the <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1)-equivalent command &quot;ll&quot;).</p>
<p>&quot;guestfs_ls&quot; is a quick way to get a list of files in a directory from programs, as a flat list of strings.</p>
<p>&quot;guestfs_readdir&quot; is a programmatic way to get a list of files in a directory, plus additional information about each one. It is more equivalent to using the <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3) call on a local filesystem.</p>
<p>&quot;guestfs_find&quot; and &quot;guestfs_find0&quot; can be used to recursively list files.</p> <h3>RUNNING COMMANDS</h3>
<p>Although libguestfs is primarily an API for manipulating files inside guest images, we also provide some limited facilities for running commands inside guests.</p>
<p>There are many limitations to this:</p>
<ul> <li>The kernel version that the command runs under will be different from what it expects.</li> <li>If the command needs to communicate with daemons, then most likely they won't be running.</li> <li>The command will be running in limited memory.</li> <li>The network may not be available unless you enable it (see &quot;guestfs_set_network&quot;).</li> <li>Only supports Linux guests (not Windows, BSD, etc).</li> <li>Architecture limitations (eg. won’t work for a PPC guest on an X86 host).</li> <li>For SELinux guests, you may need to relabel the guest after creating new files. See &quot;SELINUX&quot; below.</li> <li><i>Security:</i> It is not safe to run commands from untrusted, possibly malicious guests. These commands may attempt to exploit your program by sending unexpected output. They could also try to exploit the Linux kernel or qemu provided by the libguestfs appliance. They could use the network provided by the libguestfs appliance to bypass ordinary network partitions and firewalls. They could use the elevated privileges or different SELinux context of your program to their advantage. <p>A secure alternative is to use libguestfs to install a &quot;firstboot&quot; script (a script which runs when the guest next boots normally), and to have this script run the commands you want in the normal context of the running guest, network security and so on. For information about other security issues, see <b><a href="/docs/linux/man/1-guestfs-security/">guestfs-security</a></b>(1).</p> </li>
</ul>
<p>The two main API calls to run commands are &quot;guestfs_command&quot; and &quot;guestfs_sh&quot; (there are also variations).</p>
<p>The difference is that &quot;guestfs_sh&quot; runs commands using the shell, so any shell globs, redirections, etc will work.</p> <h3>CONFIGURATION FILES</h3>
<p>To read and write configuration files in Linux guest filesystems, we strongly recommend using Augeas. For example, Augeas understands how to read and write, say, a Linux shadow password file or X.org configuration file, and so avoids you having to write that code.</p>
<p>The main Augeas calls are bound through the &quot;guestfs_aug_*&quot; APIs. We don't document Augeas itself here because there is excellent documentation on the http://augeas.net/ website.</p>
<p>If you don’t want to use Augeas (you fool!) then try calling &quot;guestfs_read_lines&quot; to get the file as a list of lines which you can iterate over.</p> <h3>SYSTEMD JOURNAL FILES</h3>
<p>To read the systemd journal from a Linux guest, use the &quot;guestfs_journal_*&quot; APIs starting with &quot;guestfs_journal_open&quot;.</p>
<p>Consult the journal documentation here: <b><a href="/docs/linux/man/3-sd-journal/">sd-journal</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_open/">sd_journal_open</a></b>(3).</p> <h3>SELINUX</h3>
<p>We support SELinux guests. However it is not possible to load the SELinux policy of the guest into the appliance kernel. Therefore the strategy for dealing with SELinux guests is to relabel them after making changes.</p>
<p>In libguestfs ≥ 1.34 there is a new API, &quot;guestfs_setfiles&quot;, which can be used for this. To properly use this API you have to parse the guest SELinux configuration. See the <b><a href="/docs/linux/man/1-virt-customize/">virt-customize</a></b>(1) module <i>customize/SELinux_relabel.ml</i> for how to do this.</p>
<p>A simpler but slower alternative is to touch <i>/.autorelabel</i> in the guest, which means that the guest will relabel itself at next boot.</p>
<p>Libguestfs ≤ 1.32 had APIs &quot;guestfs_set_selinux&quot;, &quot;guestfs_get_selinux&quot;, &quot;guestfs_setcon&quot; and &quot;guestfs_getcon&quot;. These did not work properly, are deprecated, and should not be used in new code.</p> <h3>UMASK</h3>
<p>Certain calls are affected by the current file mode creation mask (the &quot;umask&quot;). In particular ones which create files or directories, such as &quot;guestfs_touch&quot;, &quot;guestfs_mknod&quot; or &quot;guestfs_mkdir&quot;. This affects either the default mode that the file is created with or modifies the mode that you supply.</p>
<p>The default umask is 022, so files are created with modes such as 0644 and directories with 0755.</p>
<p>There are two ways to avoid being affected by umask. Either set umask to 0 (call &quot;guestfs_umask (g, 0)&quot; early after launching). Or call &quot;guestfs_chmod&quot; after creating each file or directory.</p>
<p>For more information about umask, see <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2).</p> <h3>LABELS AND UUIDS</h3>
<p>Many filesystems, devices and logical volumes support either labels (short strings like &quot;BOOT&quot; which might not be unique) and/or UUIDs (globally unique IDs).</p>
<p>For filesystems, use &quot;guestfs_vfs_label&quot; or &quot;guestfs_vfs_uuid&quot; to read the label or UUID. Some filesystems let you call &quot;guestfs_set_label&quot; or &quot;guestfs_set_uuid&quot; to change the label or UUID.</p>
<p>You can locate a filesystem by its label or UUID using &quot;guestfs_findfs_label&quot; or &quot;guestfs_findfs_uuid&quot;.</p>
<p>For LVM2 (which supports only UUIDs), there is a rich set of APIs for fetching UUIDs, fetching UUIDs of the contained objects, and changing UUIDs. See: &quot;guestfs_lvuuid&quot;, &quot;guestfs_vguuid&quot;, &quot;guestfs_pvuuid&quot;, &quot;guestfs_vglvuuids&quot;, &quot;guestfs_vgpvuuids&quot;, &quot;guestfs_vgchange_uuid&quot;, &quot;guestfs_vgchange_uuid_all&quot;, &quot;guestfs_pvchange_uuid&quot;, &quot;guestfs_pvchange_uuid_all&quot;.</p>
<p>Note when cloning a filesystem, device or whole guest, it is a good idea to set new randomly generated UUIDs on the copy.</p> <h3>ENCRYPTED DISKS</h3>
<p>Libguestfs allows you to access Linux guests which have been encrypted using whole disk encryption that conforms to the Linux Unified Key Setup (LUKS) standard. This includes nearly all whole disk encryption systems used by modern Linux guests. Windows BitLocker is also supported.</p>
<p>Use &quot;guestfs_vfs_type&quot; to identify encrypted block devices. For LUKS it returns the string &quot;crypto_LUKS&quot;. For Windows BitLocker it returns &quot;BitLocker&quot;.</p>
<p>Then open these devices by calling &quot;guestfs_cryptsetup_open&quot;. Obviously you will require the passphrase!</p>
<p>Passphrase-less unlocking is supported for LUKS (not BitLocker) block devices that have been encrypted with network-bound disk encryption (NBDE), using Clevis on the Linux guest side, and Tang on a separate Linux server. Open such devices with &quot;guestfs_clevis_luks_unlock&quot;. The appliance will need networking enabled (refer to &quot;guestfs_set_network&quot;) and actual connectivity to the Tang servers noted in the &quot;tang&quot; Clevis pins that are bound to the LUKS header. (This includes the ability to resolve the names of the Tang servers.)</p>
<p>Opening an encrypted device creates a new device mapper device called <i>/dev/mapper/mapname</i> (where &quot;mapname&quot; is the string you supply to &quot;guestfs_cryptsetup_open&quot; or &quot;guestfs_clevis_luks_unlock&quot;). Reads and writes to this mapper device are decrypted from and encrypted to the underlying block device respectively.</p>
<p>LVM volume groups on the device can be made visible by calling &quot;guestfs_vgscan&quot; followed by &quot;guestfs_vg_activate_all&quot;. The logical volume(s) can now be mounted in the usual way.</p>
<p>Use the reverse process to close an encrypted device. Unmount any logical volumes on it, deactivate the volume groups by calling &quot;guestfs_vg_activate (g, 0, [&quot;/dev/VG&quot;])&quot;. Then close the mapper device by calling &quot;guestfs_cryptsetup_close&quot; on the <i>/dev/mapper/mapname</i> device (<i>not</i> the underlying encrypted block device).</p> <h3>MOUNT LOCAL</h3>
<p>In libguestfs ≥ 1.18, it is possible to mount the libguestfs filesystem on a local directory and access it using ordinary POSIX calls and programs.</p>
<p>Availability of this is subject to a number of restrictions: it requires FUSE (the Filesystem in USErspace), and libfuse must also have been available when libguestfs was compiled. FUSE may require that a kernel module is loaded, and it may be necessary to add the current user to a special &quot;fuse&quot; group. See the documentation for your distribution and http://fuse.sf.net for further information.</p>
<p>The call to mount the libguestfs filesystem on a local directory is &quot;guestfs_mount_local&quot; (q.v.) followed by &quot;guestfs_mount_local_run&quot;. The latter does not return until you unmount the filesystem. The reason is that the call enters the FUSE main loop and processes kernel requests, turning them into libguestfs calls. An alternative design would have been to create a background thread to do this, but libguestfs doesn't require pthreads. This way is also more flexible: for example the user can create another thread for &quot;guestfs_mount_local_run&quot;.</p>
<p>&quot;guestfs_mount_local&quot; needs a certain amount of time to set up the mountpoint. The mountpoint is not ready to use until the call returns. At this point, accesses to the filesystem will block until the main loop is entered (ie. &quot;guestfs_mount_local_run&quot;). So if you need to start another process to access the filesystem, put the fork between &quot;guestfs_mount_local&quot; and &quot;guestfs_mount_local_run&quot;.</p>
<p><i>MOUNT LOCAL COMPATIBILITY</i></p>
<p>Since local mounting was only added in libguestfs 1.18, and may not be available even in these builds, you should consider writing code so that it doesn't depend on this feature, and can fall back to using libguestfs file system calls.</p>
<p>If libguestfs was compiled without support for &quot;guestfs_mount_local&quot; then calling it will return an error with errno set to &quot;ENOTSUP&quot; (see &quot;guestfs_last_errno&quot;).</p>
<p><i>MOUNT LOCAL PERFORMANCE</i></p>
<p>Libguestfs on top of FUSE performs quite poorly. For best performance do not use it. Use ordinary libguestfs filesystem calls, upload, download etc. instead.</p> <h3>REMOTE STORAGE</h3>
<p><i>CEPH</i></p>
<p>Libguestfs can access Ceph (librbd/RBD) disks.</p>
<p>To do this, set the optional &quot;protocol&quot; and &quot;server&quot; parameters of &quot;guestfs_add_drive_opts&quot; like this:</p>

<pre> char **servers = { &quot;ceph1.example.org:3000&quot;, /* ... */, NULL };
 guestfs_add_drive_opts (g, &quot;pool/image&quot;,
                         GUESTFS_ADD_DRIVE_OPTS_FORMAT, &quot;raw&quot;,
                         GUESTFS_ADD_DRIVE_OPTS_PROTOCOL, &quot;rbd&quot;,
                         GUESTFS_ADD_DRIVE_OPTS_SERVER, servers,
                         GUESTFS_ADD_DRIVE_OPTS_USERNAME, &quot;rbduser&quot;,
                         GUESTFS_ADD_DRIVE_OPTS_SECRET, &quot;AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA==&quot;,
                         -1);
</pre>
<p>&quot;servers&quot; (the &quot;server&quot; parameter) is a list of one or more Ceph servers. The server string is documented in &quot;guestfs_add_drive_opts&quot;. The &quot;username&quot; and &quot;secret&quot; parameters are also optional, and if not given, then no authentication will be used.</p>
<p>An encrypted RBD disk -- <i>directly</i> opening which would require the &quot;username&quot; and &quot;secret&quot; parameters -- cannot be accessed if the following conditions all hold:</p>
<ul> <li>the backend is libvirt,</li> <li>the image specified by the &quot;filename&quot; parameter is different from the encrypted RBD disk,</li> <li>the image specified by the &quot;filename&quot; parameter has qcow2 format,</li> <li>the encrypted RBD disk is specified as a backing file at some level in the qcow2 backing chain.</li>
</ul>
<p>This limitation is due to libvirt's (justified) separate handling of disks vs. secrets. When the RBD username and secret are provided inside a qcow2 backing file specification, libvirt does not construct an ephemeral secret object from those, for Ceph authentication. Refer to https://bugzilla.redhat.com/2033247.</p>
<p><i>FTP AND HTTP</i></p>
<p>Libguestfs can access remote disks over FTP, FTPS, HTTP or HTTPS protocols.</p>
<p>To do this, set the optional &quot;protocol&quot; and &quot;server&quot; parameters of &quot;guestfs_add_drive_opts&quot; like this:</p>

<pre> char **servers = { &quot;www.example.org&quot;, NULL };
 guestfs_add_drive_opts (g, &quot;/disk.img&quot;,
                         GUESTFS_ADD_DRIVE_OPTS_FORMAT, &quot;raw&quot;,
                         GUESTFS_ADD_DRIVE_OPTS_PROTOCOL, &quot;http&quot;,
                         GUESTFS_ADD_DRIVE_OPTS_SERVER, servers,
                         -1);
</pre>
<p>The &quot;protocol&quot; can be one of &quot;ftp&quot;, &quot;ftps&quot;, &quot;http&quot;, or &quot;https&quot;.</p>
<p>&quot;servers&quot; (the &quot;server&quot; parameter) is a list which must have a single element. The single element is a string defining the web or FTP server. The format of this string is documented in &quot;guestfs_add_drive_opts&quot;.</p>
<p><i>GLUSTER</i></p>
<p>Glusterfs support was removed in libguestfs 1.54 (2024).</p>
<p><i>ISCSI</i></p>
<p>Libguestfs can access iSCSI disks remotely.</p>
<p>To do this, set the optional &quot;protocol&quot; and &quot;server&quot; parameters like this:</p>

<pre> char **server = { &quot;iscsi.example.org:3000&quot;, NULL };
 guestfs_add_drive_opts (g, &quot;target-iqn-name/lun&quot;,
                         GUESTFS_ADD_DRIVE_OPTS_FORMAT, &quot;raw&quot;,
                         GUESTFS_ADD_DRIVE_OPTS_PROTOCOL, &quot;iscsi&quot;,
                         GUESTFS_ADD_DRIVE_OPTS_SERVER, server,
                         -1);
</pre>
<p>The &quot;server&quot; parameter is a list which must have a single element. The single element is a string defining the iSCSI server. The format of this string is documented in &quot;guestfs_add_drive_opts&quot;.</p>
<p><i>NETWORK BLOCK DEVICE</i></p>
<p>Libguestfs can access Network Block Device (NBD) disks remotely.</p>
<p>To do this, set the optional &quot;protocol&quot; and &quot;server&quot; parameters of &quot;guestfs_add_drive_opts&quot; like this:</p>

<pre> char **server = { &quot;nbd.example.org:3000&quot;, NULL };
 guestfs_add_drive_opts (g, &quot;&quot; /* export name - see below */,
                         GUESTFS_ADD_DRIVE_OPTS_FORMAT, &quot;raw&quot;,
                         GUESTFS_ADD_DRIVE_OPTS_PROTOCOL, &quot;nbd&quot;,
                         GUESTFS_ADD_DRIVE_OPTS_SERVER, server,
                         -1);
</pre>
<p>Notes:</p>
<ul> <li>&quot;server&quot; is in fact a list of servers. For NBD you must always supply a list with a single element. (Other remote protocols require zero or more than one server, hence the requirement for this parameter to be a list).</li> <li>The &quot;server&quot; string is documented in &quot;guestfs_add_drive_opts&quot;. To connect to a local qemu-nbd instance over a Unix domain socket, use &quot;unix:/path/to/socket&quot;.</li> <li>The &quot;filename&quot; parameter is the NBD export name. Use an empty string to mean the default export. Many NBD servers, including qemu-nbd, do not support export names.</li> <li>If using qemu-nbd as your server, you should always specify the &quot;-t&quot; option. The reason is that libguestfs may open several connections to the server.</li> <li>The libvirt backend requires that you set the &quot;format&quot; parameter of &quot;guestfs_add_drive_opts&quot; accurately when you use writable NBD disks.</li> <li>The libvirt backend has a bug that stops Unix domain socket connections from working: https://bugzilla.redhat.com/show_bug.cgi?id=922888</li> <li>The direct backend does not support readonly connections because of a bug in qemu: https://bugs.launchpad.net/qemu/+bug/1155677</li>
</ul>
<p><i>SHEEPDOG</i></p>
<p>Sheepdog support was removed in libguestfs 1.54 (2024).</p>
<p><i>SSH</i></p>
<p>Libguestfs can access disks over a Secure Shell (SSH) connection.</p>
<p>To do this, set the &quot;protocol&quot; and &quot;server&quot; and (optionally) &quot;username&quot; parameters of &quot;guestfs_add_drive_opts&quot; like this:</p>

<pre> char **server = { &quot;remote.example.com&quot;, NULL };
 guestfs_add_drive_opts (g, &quot;/path/to/disk.img&quot;,
                         GUESTFS_ADD_DRIVE_OPTS_FORMAT, &quot;raw&quot;,
                         GUESTFS_ADD_DRIVE_OPTS_PROTOCOL, &quot;ssh&quot;,
                         GUESTFS_ADD_DRIVE_OPTS_SERVER, server,
                         GUESTFS_ADD_DRIVE_OPTS_USERNAME, &quot;remoteuser&quot;,
                         -1);
</pre>
<p>The format of the server string is documented in &quot;guestfs_add_drive_opts&quot;.</p> <h3>INSPECTION</h3>
<p>Libguestfs has APIs for inspecting an unknown disk image to find out if it contains operating systems, an install CD or a live CD.</p>
<p>Add all disks belonging to the unknown virtual machine and call &quot;guestfs_launch&quot; in the usual way.</p>
<p>Then call &quot;guestfs_inspect_os&quot;. This function uses other libguestfs calls and certain heuristics, and returns a list of operating systems that were found. An empty list means none were found. A single element is the root filesystem of the operating system. For dual- or multi-boot guests, multiple roots can be returned, each one corresponding to a separate operating system. (Multi-boot virtual machines are extremely rare in the world of virtualization, but since this scenario can happen, we have built libguestfs to deal with it.)</p>
<p>For each root, you can then call various &quot;guestfs_inspect_get_*&quot; functions to get additional details about that operating system. For example, call &quot;guestfs_inspect_get_type&quot; to return the string &quot;windows&quot; or &quot;linux&quot; for Windows and Linux-based operating systems respectively.</p>
<p>Un*x-like and Linux-based operating systems usually consist of several filesystems which are mounted at boot time (for example, a separate boot partition mounted on <i>/boot</i>). The inspection rules are able to detect how filesystems correspond to mount points. Call &quot;guestfs_inspect_get_mountpoints&quot; to get this mapping. It might return a hash table like this example:</p>

<pre> /boot =&gt; /dev/sda1
 /     =&gt; /dev/vg_guest/lv_root
 /usr  =&gt; /dev/vg_guest/lv_usr
</pre>
<p>The caller can then make calls to &quot;guestfs_mount&quot; to mount the filesystems as suggested.</p>
<p>Be careful to mount filesystems in the right order (eg. <i>/</i> before <i>/usr</i>). Sorting the keys of the hash by length, shortest first, should work.</p>
<p>Inspection currently only works for some common operating systems. Contributors are welcome to send patches for other operating systems that we currently cannot detect.</p>
<p>Encrypted disks must be opened before inspection. See &quot;ENCRYPTED DISKS&quot; for more details. The &quot;guestfs_inspect_os&quot; function just ignores any encrypted devices.</p>
<p>A note on the implementation: The call &quot;guestfs_inspect_os&quot; performs inspection and caches the results in the guest handle. Subsequent calls to &quot;guestfs_inspect_get_*&quot; return this cached information, but <i>do not</i> re-read the disks. If you change the content of the guest disks, you can redo inspection by calling &quot;guestfs_inspect_os&quot; again. (&quot;guestfs_inspect_list_applications2&quot; works a little differently from the other calls and does read the disks. See documentation for that function for details).</p>
<p><i>INSPECTING INSTALL DISKS</i></p>
<p>Libguestfs (since 1.9.4) can detect some install disks, install CDs, live CDs and more.</p>
<p>Further information is available about the operating system that can be installed using the regular inspection APIs like &quot;guestfs_inspect_get_product_name&quot;, &quot;guestfs_inspect_get_major_version&quot; etc.</p> <h3>SPECIAL CONSIDERATIONS FOR WINDOWS GUESTS</h3>
<p>Libguestfs can mount NTFS partitions. It does this using the http://www.ntfs-3g.org/ driver.</p>
<p><i>DRIVE LETTERS AND PATHS</i></p>
<p>DOS and Windows still use drive letters, and the filesystems are always treated as case insensitive by Windows itself, and therefore you might find a Windows configuration file referring to a path like &quot;c:\windows\system32&quot;. When the filesystem is mounted in libguestfs, that directory might be referred to as <i>/WINDOWS/System32</i>.</p>
<p>Drive letter mappings can be found using inspection (see &quot;INSPECTION&quot; and &quot;guestfs_inspect_get_drive_mappings&quot;)</p>
<p>Dealing with separator characters (backslash vs forward slash) is outside the scope of libguestfs, but usually a simple character replacement will work.</p>
<p>To resolve the case insensitivity of paths, call &quot;guestfs_case_sensitive_path&quot;.</p>
<p><i>LONG FILENAMES ON NTFS</i></p>
<p>NTFS supports filenames up to 255 characters long. &quot;Character&quot; means a 2 byte UTF-16 codepoint which can encode the most common Unicode codepoints.</p>
<p>Most Linux filesystems support filenames up to 255 <i>bytes</i>. This means you may get an error:</p>

<pre> File name too long
</pre>
<p>when you copy a file from NTFS to a Linux filesystem if the name, when reencoded as UTF-8, would exceed 255 bytes in length.</p>
<p>This will most often happen when using non-ASCII names that are longer than ~127 characters (eg. Greek, Cyrillic) or longer than ~85 characters (Asian languages).</p>
<p>A workaround is not to try to store such long filenames on Linux native filesystems. Since the <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1) format can store unlimited length filenames, keep the files in a tarball.</p>
<p><i>ACCESSING THE WINDOWS REGISTRY</i></p>
<p>Libguestfs also provides some help for decoding Windows Registry &quot;hive&quot; files, through a separate C library called <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3).</p>
<p>Before libguestfs 1.19.35 you had to download the hive file, operate on it locally using hivex, and upload it again. Since this version, we have included the major hivex APIs directly in the libguestfs API (see &quot;guestfs_hivex_open&quot;). This means that if you have opened a Windows guest, you can read and write the registry directly.</p>
<p>See also <b><a href="/docs/linux/man/1-virt-win-reg/">virt-win-reg</a></b>(1).</p>
<p><i>SYMLINKS ON NTFS-3G FILESYSTEMS</i></p>
<p>Ntfs-3g tries to rewrite &quot;Junction Points&quot; and NTFS &quot;symbolic links&quot; to provide something which looks like a Linux symlink. The way it tries to do the rewriting is described here:</p>
<p>https://github.com/tuxera/ntfs-3g/wiki/Junctions-Points,-Symbolic-Links-and-Reparse-Points</p>
<p>The essential problem is that ntfs-3g simply does not have enough information to do a correct job. NTFS links can contain drive letters and references to external device GUIDs that ntfs-3g has no way of resolving. It is almost certainly the case that libguestfs callers should ignore what ntfs-3g does (ie. don't use &quot;guestfs_readlink&quot; on NTFS volumes).</p>
<p>Instead if you encounter a symbolic link on an ntfs-3g filesystem, use &quot;guestfs_lgetxattr&quot; to read the &quot;system.ntfs_reparse_data&quot; extended attribute, and read the raw reparse data from that (you can find the format documented in various places around the web).</p>
<p><i>EXTENDED ATTRIBUTES ON NTFS-3G FILESYSTEMS</i></p>
<p>There are other useful extended attributes that can be read from ntfs-3g filesystems (using &quot;guestfs_getxattr&quot;). See:</p>
<p>https://github.com/tuxera/ntfs-3g/wiki/Using-Extended-Attributes</p>
<p><i>WINDOWS HIBERNATION AND WINDOWS 8 FAST STARTUP</i></p>
<p>Windows guests which have been hibernated (instead of fully shut down) cannot be mounted. This is a limitation of ntfs-3g. You will see an error like this:</p>

<pre> The disk contains an unclean file system (0, 0).
 Metadata kept in Windows cache, refused to mount.
 Failed to mount '/dev/sda2': Operation not permitted
 The NTFS partition is in an unsafe state. Please resume
 and shutdown Windows fully (no hibernation or fast
 restarting), or mount the volume read-only with the
 'ro' mount option.
</pre>
<p>In Windows 8, the shutdown button does not shut down the guest at all. Instead it usually hibernates the guest. This is known as &quot;fast startup&quot;.</p>
<p>Some suggested workarounds are:</p>
<ul> <li>Mount read-only (eg. &quot;guestfs_mount_ro&quot;).</li> <li>On Windows 8, turn off fast startup. It is in the Control Panel → Power Options → Choose what the power buttons do → Change settings that are currently unavailable → Turn on fast startup.</li> <li>On Windows 7 and earlier, shut the guest off properly instead of hibernating it.</li>
</ul> <h3>RESIZE2FS ERRORS</h3>
<p>The &quot;guestfs_resize2fs&quot;, &quot;guestfs_resize2fs_size&quot; and &quot;guestfs_resize2fs_M&quot; calls are used to resize ext2/3/4 filesystems.</p>
<p>The underlying program (<b><a href="/docs/linux/man/8-resize2fs/">resize2fs</a></b>(8)) requires that the filesystem is clean and recently fsck'd before you can resize it. Also, if the resize operation fails for some reason, then you had to call fsck the filesystem again to fix it.</p>
<p>In libguestfs &quot;lt&quot; 1.17.14, you usually had to call &quot;guestfs_e2fsck_f&quot; before the resize. However, in &quot;ge&quot; 1.17.14, <b><a href="/docs/linux/man/8-e2fsck/">e2fsck</a></b>(8) is called automatically before the resize, so you no longer need to do this.</p>
<p>The <b><a href="/docs/linux/man/8-resize2fs/">resize2fs</a></b>(8) program can still fail, in which case it prints an error message similar to:</p>

<pre> Please run 'e2fsck -fy &lt;device&gt;' to fix the filesystem
 after the aborted resize operation.
</pre>
<p>You can do this by calling &quot;guestfs_e2fsck&quot; with the &quot;forceall&quot; option. However in the context of disk images, it is usually better to avoid this situation, eg. by rolling back to an earlier snapshot, or by copying and resizing and on failure going back to the original.</p> <h3>USING LIBGUESTFS WITH OTHER PROGRAMMING LANGUAGES</h3>
<p>Although we don’t want to discourage you from using the C API, we will mention here that the same API is also available in other languages.</p>
<p>The API is broadly identical in all supported languages. This means that the C call &quot;guestfs_add_drive_ro(g,file)&quot; is &quot;$g-&gt;add_drive_ro($file)&quot; in Perl, &quot;g.add_drive_ro(file)&quot; in Python, and &quot;g#add_drive_ro file&quot; in OCaml. In other words, a straightforward, predictable isomorphism between each language.</p>
<p>Error messages are automatically transformed into exceptions if the language supports it.</p>
<p>We don’t try to &quot;object orientify&quot; parts of the API in OO languages, although contributors are welcome to write higher level APIs above what we provide in their favourite languages if they wish.</p>
<dl> 
<dt><b>C++</b></dt> 
<dd>You can use the <i>guestfs.h</i> header file from C++ programs. The C++ API is identical to the C API. C++ classes and exceptions are not used.</dd> 
<dt><b>C#</b></dt> 
<dd>The C# bindings are highly experimental. Please read the warnings at the top of <i>csharp/Libguestfs.cs</i>.</dd> 
<dt><b>Erlang</b></dt> 
<dd>See <b>guestfs-erlang</b>(3).</dd> 
<dt><b>Go</b></dt> 
<dd>See <b>guestfs-golang</b>(3).</dd> 
<dt><b>Haskell</b></dt> 
<dd>This language binding is working but incomplete:</dd>
</dl> <ul> <li>Functions with optional arguments are not bound. Implementing optional arguments in Haskell seems to be very complex.</li> <li>Events are not bound.</li> <li>Functions with the following return types are not bound:</li>
</ul> <ul> <li>Any function returning a struct.</li> <li>Any function returning a list of structs.</li> <li>A few functions that return fixed length buffers (specifically ones declared &quot;RBufferOut&quot; in the generator).</li> <li>A tiny number of obscure functions that return constant strings (specifically ones declared &quot;RConstOptString&quot; in the generator).</li>
</ul>  
<dl> 
<dt><b>Java</b></dt> 
<dd>Full documentation is contained in the Javadoc which is distributed with libguestfs. For examples, see <b>guestfs-java</b>(3).</dd> 
<dt><b>Lua</b></dt> 
<dd>See <b><a href="/docs/linux/man/3-guestfs-lua/">guestfs-lua</a></b>(3).</dd> 
<dt><b>OCaml</b></dt> 
<dd>See <b><a href="/docs/linux/man/3-guestfs-ocaml/">guestfs-ocaml</a></b>(3).</dd> 
<dt><b>Perl</b></dt> 
<dd>See <b><a href="/docs/linux/man/3-guestfs-perl/">guestfs-perl</a></b>(3) and <b>Sys::Guestfs</b>(3).</dd> 
<dt><b>PHP</b></dt> 
<dd>For documentation see &quot;README-PHP&quot; supplied with libguestfs sources or in the php-libguestfs package for your distribution. <p>The PHP binding only works correctly on 64 bit machines.</p> </dd> 
<dt><b>Python</b></dt> 
<dd>See <b><a href="/docs/linux/man/3-guestfs-python/">guestfs-python</a></b>(3).</dd> 
<dt><b>Ruby</b></dt> 
<dd>See <b>guestfs-ruby</b>(3). <p>For JRuby, use the Java bindings.</p> </dd> 
<dt><b>shell scripts</b></dt> 
<dd>See <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</dd>
</dl> <h3>LIBGUESTFS GOTCHAS</h3>
<p>http://en.wikipedia.org/wiki/Gotcha_(programming): &quot;A feature of a system [...] that works in the way it is documented but is counterintuitive and almost invites mistakes.&quot;</p>
<p>Since we developed libguestfs and the associated tools, there are several things we would have designed differently, but are now stuck with for backwards compatibility or other reasons. If there is ever a libguestfs 2.0 release, you can expect these to change. Beware of them.</p>
<dl> 
<dt>Read-only should be the default.</dt> 
<dd>In <b>guestfish</b>(3), <i>--ro</i> should be the default, and you should have to specify <i>--rw</i> if you want to make changes to the image. <p>This would reduce the potential to corrupt live VM images.</p> <p>Note that many filesystems change the disk when you just mount and unmount, even if you didn't perform any writes. You need to use &quot;guestfs_add_drive_ro&quot; to guarantee that the disk is not changed.</p> </dd> 
<dt>guestfish command line is hard to use.</dt> 
<dd><i>guestfish disk.img</i> doesn't do what people expect (open <i>disk.img</i> for examination). It tries to run a guestfish command <i>disk.img</i> which doesn't exist, so it fails. In earlier versions of guestfish the error message was also unintuitive, but we have corrected this since. Like the Bourne shell, we should have used &quot;guestfish -c command&quot; to run commands.</dd> 
<dt>guestfish megabyte modifiers don’t work right on all commands</dt> 
<dd>In recent guestfish you can use &quot;1M&quot; to mean 1 megabyte (and similarly for other modifiers). What guestfish actually does is to multiply the number part by the modifier part and pass the result to the C API. However this doesn't work for a few APIs which aren't expecting bytes, but are already expecting some other unit (eg. megabytes). <p>The most common is &quot;guestfs_lvcreate&quot;. The guestfish command:</p>  <pre> lvcreate LV VG 100M
    </pre> <p>does not do what you might expect. Instead because &quot;guestfs_lvcreate&quot; is already expecting megabytes, this tries to create a 100 <i>terabyte</i> (100 megabytes * megabytes) logical volume. The error message you get from this is also a little obscure.</p> <p>This could be fixed in the generator by specially marking parameters and return values which take bytes or other units.</p> </dd> 
<dt>Ambiguity between devices and paths</dt> 
<dd>There is a subtle ambiguity in the API between a device name (eg. <i>/dev/sdb2</i>) and a similar pathname. A file might just happen to be called &quot;sdb2&quot; in the directory <i>/dev</i> (consider some non-Unix VM image). <p>In the current API we usually resolve this ambiguity by having two separate calls, for example &quot;guestfs_checksum&quot; and &quot;guestfs_checksum_device&quot;. Some API calls are ambiguous and (incorrectly) resolve the problem by detecting if the path supplied begins with <i>/dev/</i>.</p> <p>To avoid both the ambiguity and the need to duplicate some calls, we could make paths/devices into structured names. One way to do this would be to use a notation like grub (&quot;hd(0,0)&quot;), although nobody really likes this aspect of grub. Another way would be to use a structured type, equivalent to this OCaml type:</p>  <pre> type path = Path of string | Device of int | Partition of int * int
    </pre> <p>which would allow you to pass arguments like:</p>  <pre> Path &quot;/foo/bar&quot;
 Device 1            (* /dev/sdb, or perhaps /dev/sda *)
 Partition (1, 2)    (* /dev/sdb2 (or is it /dev/sda2 or /dev/sdb3?) *)
 Path &quot;/dev/sdb2&quot;    (* not a device *)
    </pre> <p>As you can see there are still problems to resolve even with this representation. Also consider how it might work in guestfish.</p> </dd>
</dl> <h3>KEYS AND PASSPHRASES</h3>
<p>Certain libguestfs calls take a parameter that contains sensitive key material, passed in as a C string.</p>
<p>In libguestfs ≥ 1.60 you can pass in 8 bit binary key data (allowing '\n' or '\0') by prefixing the string with:</p>
<dl> 
<dt>&quot;base64:...&quot;</dt> 
<dd>Pass in base64-encoded key data. This supports 8 bit binary key data.</dd> 
<dt>&quot;text:...&quot;</dt> 
<dd>Pass in regular text passphrase. This does not support 8 bit binary key data.</dd> 
<dt>Unprefixed</dt> 
<dd>For backwards compatibility with libguestfs ≤ 1.58, a text passphrase can be passed in unprefixed. However this does not support 8 bit binary key data.</dd>
</dl>
<p>In the future we would hope to change the libguestfs implementation so that keys are <b><a href="/docs/linux/man/2-mlock/">mlock</a></b>(2)-ed into physical RAM, and thus can never end up in swap. However this is <i>not</i> done at the moment, because of the complexity of such an implementation.</p>
<p>Therefore you should be aware that any key parameter you pass to libguestfs might end up being written out to the swap partition. If this is a concern, scrub the swap partition or don't use libguestfs on encrypted devices.</p> <h3>MULTIPLE HANDLES AND MULTIPLE THREADS</h3>
<p>All high-level libguestfs actions are synchronous. If you want to use libguestfs asynchronously then you must create a thread.</p>
<p><i>Threads in libguestfs ≥ 1.38</i></p>
<p>In libguestfs ≥ 1.38, each handle (&quot;guestfs_h&quot;) contains a lock which is acquired automatically when you call a libguestfs function. The practical effect of this is you can call libguestfs functions with the same handle from multiple threads without needing to do any locking.</p>
<p>Also in libguestfs ≥ 1.38, the last error on the handle (&quot;guestfs_last_error&quot;, &quot;guestfs_last_errno&quot;) is stored in thread-local storage, so it is safe to write code like:</p>

<pre> if (guestfs_add_drive_ro (g, drive) == -1)
   fprintf (stderr, &quot;error was: %s\n&quot;, guestfs_last_error (g));
</pre>
<p>even when other threads may be concurrently using the same handle &quot;g&quot;.</p>
<p><i>Threads in libguestfs &lt; 1.38</i></p>
<p>In libguestfs &lt; 1.38, you must use the handle only from a single thread. Either use the handle exclusively from one thread, or provide your own mutex so that two threads cannot issue calls on the same handle at the same time. Even apparently innocent functions like &quot;guestfs_get_trace&quot; are <i>not</i> safe to be called from multiple threads without a mutex in libguestfs &lt; 1.38.</p>
<p>Use &quot;guestfs_set_identifier&quot; to make it simpler to identify threads in trace output.</p> <h3>PATH</h3>
<p>Libguestfs needs a supermin appliance, which it finds by looking along an internal path.</p>
<p>By default it looks for these in the directory &quot;$libdir/guestfs&quot; (eg. <i>/usr/local/lib/guestfs</i> or <i>/usr/lib64/guestfs</i>).</p>
<p>Use &quot;guestfs_set_path&quot; or set the environment variable &quot;LIBGUESTFS_PATH&quot; to change the directories that libguestfs will search in. The value is a colon-separated list of paths. The current directory is <i>not</i> searched unless the path contains an empty element or &quot;.&quot;. For example &quot;LIBGUESTFS_PATH=:/usr/lib/guestfs&quot; would search the current directory and then <i>/usr/lib/guestfs</i>.</p> <h3>QEMU WRAPPERS</h3>
<p>If you want to compile your own qemu, run qemu from a non-standard location, or pass extra arguments to qemu, then you can write a shell-script wrapper around qemu.</p>
<p>There is one important rule to remember: you <i>must </i><i>&quot;exec qemu&quot;</i> as the last command in the shell script (so that qemu replaces the shell and becomes the direct child of the libguestfs-using program). If you don't do this, then the qemu process won't be cleaned up correctly.</p>
<p>Here is an example of a wrapper, where I have built my own copy of qemu from source:</p>

<pre> #!/bin/sh -
 qemudir=/home/rjones/d/qemu
 exec $qemudir/x86_64-softmmu/qemu-system-x86_64 -L $qemudir/pc-bios &quot;$@&quot;
</pre>
<p>Save this script as <i>/tmp/qemu.wrapper</i> (or wherever), &quot;chmod +x&quot;, and then use it by setting the LIBGUESTFS_HV environment variable. For example:</p>

<pre> LIBGUESTFS_HV=/tmp/qemu.wrapper guestfish
</pre>
<p>Note that libguestfs also calls qemu with the -help and -version options in order to determine features.</p>
<p>Wrappers can also be used to edit the options passed to qemu. In the following example, the &quot;-machine ...&quot; option (&quot;-machine&quot; and the following argument) are removed from the command line and replaced with &quot;-machine pc,accel=tcg&quot;. The while loop iterates over the options until it finds the right one to remove, putting the remaining options into the &quot;args&quot; array.</p>

<pre> #!/bin/bash -
 
 i=0
 while [ $# -gt 0 ]; do
     case &quot;$1&quot; in
     -machine)
         shift 2;;
     *)
         args[i]=&quot;$1&quot;
         (( i++ ))
         shift ;;
     esac
 done
 
 exec qemu-kvm -machine pc,accel=tcg &quot;${args[@]}&quot;
</pre> <h3>BACKEND</h3>
<p>The backend (previously known as the &quot;attach method&quot;) controls how libguestfs creates and/or connects to the backend daemon, eg. by starting qemu directly, or using libvirt to manage an appliance, running User-Mode Linux, or connecting to an already running daemon.</p>
<p>You can set the backend by calling &quot;guestfs_set_backend&quot;, or by setting the environment variable &quot;LIBGUESTFS_BACKEND&quot;.</p>
<p>Possible backends are described below:</p>
<dl> 
<dt>&quot;direct&quot;</dt> 
 
<dt>&quot;appliance&quot;</dt> 
<dd>Run qemu directly to launch an appliance. <p>&quot;direct&quot; and &quot;appliance&quot; are synonyms.</p> <p>This is the ordinary method and normally the default, but see the note below.</p> </dd> 
<dt>&quot;libvirt&quot;</dt> 
 
<dt>&quot;libvirt:null&quot;</dt> 
 
<dt>&quot;libvirt:<i>URI</i>&quot;</dt> 
<dd>Use libvirt to launch and manage the appliance. <p>&quot;libvirt&quot; causes libguestfs to choose a suitable URI for creating session guests. If using the libvirt backend, you almost always should use this.</p> <p>&quot;libvirt:null&quot; causes libguestfs to use the &quot;NULL&quot; connection URI, which causes libvirt to try to guess what the user meant. You probably don't want to use this.</p> <p>&quot;libvirt:<i>URI</i>&quot; uses <i>URI</i> as the libvirt connection URI (see http://libvirt.org/uri.html). The typical libvirt backend with a URI would be &quot;libvirt:qemu:///session&quot;</p> <p>The libvirt backend supports more features, including sVirt.</p> </dd>
</dl>
<p>&quot;direct&quot; is usually the default backend. However since libguestfs ≥ 1.19.24, libguestfs can be built with a different default by doing:</p>

<pre> ./configure --with-default-backend=...
</pre>
<p>To find out if libguestfs was compiled with a different default backend, do:</p>

<pre> unset LIBGUESTFS_BACKEND
 guestfish get-backend
</pre> <h3>BACKEND SETTINGS</h3>
<p>Each backend can be configured by passing a list of strings. You can either call &quot;guestfs_set_backend_settings&quot; with a list of strings, or set the &quot;LIBGUESTFS_BACKEND_SETTINGS&quot; environment variable to a colon-separated list of strings (before creating the handle).</p>
<p><i>force_tcg</i></p>
<p>Using:</p>

<pre> export LIBGUESTFS_BACKEND_SETTINGS=force_tcg
</pre>
<p>will force the direct and libvirt backends to use TCG (software emulation) instead of KVM (hardware accelerated virtualization).</p>
<p><i>force_kvm</i></p>
<p>Using:</p>

<pre> export LIBGUESTFS_BACKEND_SETTINGS=force_kvm
</pre>
<p>will force the direct and libvirt backends to use KVM (hardware accelerated virtualization) instead of TCG (software emulation).</p>
<p><i>gdb</i></p>
<p>The direct backend supports:</p>

<pre> export LIBGUESTFS_BACKEND_SETTINGS=gdb
</pre>
<p>When this is set, qemu will not start running the appliance immediately. It will wait for you to connect to it using gdb:</p>

<pre> $ gdb
 (gdb) symbol-file /path/to/vmlinux
 (gdb) target remote tcp::1234
 (gdb) cont
</pre>
<p>You can then debug the appliance kernel, which is useful to debug boot failures (especially ones where there are no debug messages printed - tip: look in the kernel &quot;log_buf&quot;).</p>
<p>On Fedora, install &quot;kernel-debuginfo&quot; for the &quot;vmlinux&quot; file (containing symbols). Make sure the symbols precisely match the kernel being used.</p> <h3>ABI GUARANTEE</h3>
<p>We guarantee the libguestfs ABI (binary interface), for public, high-level actions as outlined in this section. Although we will deprecate some actions, for example if they get replaced by newer calls, we will keep the old actions forever. This allows you the developer to program in confidence against the libguestfs API.</p> <h3>BLOCK DEVICE NAMING</h3>
<p>Libguestfs defines <i>/dev/sd*</i> as the <i>standard naming scheme</i> for devices passed to API calls. So <i>/dev/sda</i> means &quot;the first device added by &quot;guestfs_add_drive_opts&quot;&quot;, and <i>/dev/sdb3</i> means &quot;the third partition on the second device&quot;.</p>
<p>Internally device names are sometimes translated, but this should not be visible at the API level.</p>
<p><i>DISK LABELS</i></p>
<p>In libguestfs ≥ 1.20, you can give a label to a disk when you add it, using the optional &quot;label&quot; parameter to &quot;guestfs_add_drive_opts&quot;. (Note that disk labels are different from and not related to filesystem labels).</p>
<p>Not all versions of libguestfs support setting a disk label, and when it is supported, it is limited to 20 ASCII characters &quot;[a-zA-Z]&quot;.</p>
<p>When you add a disk with a label, it can either be addressed using <i>/dev/sd*</i>, or using <i>/dev/disk/guestfs/label</i>. Partitions on the disk can be addressed using <i>/dev/disk/guestfs/labelpartnum</i>.</p>
<p>Listing devices (&quot;guestfs_list_devices&quot;) and partitions (&quot;guestfs_list_partitions&quot;) returns the block device names. However you can use &quot;guestfs_list_disk_labels&quot; to map disk labels to block device and partition names.</p> <h3>NULL DISKS</h3>
<p>When adding a disk using, eg., &quot;guestfs_add_drive&quot;, you can set the filename to &quot;/dev/null&quot;. This string is treated specially by libguestfs, causing it to add a &quot;null disk&quot;.</p>
<p>A null disk has the following properties:</p>
<ul> <li>A null disk will appear as a normal device, eg. in calls to &quot;guestfs_list_devices&quot;.</li> <li>You may add &quot;/dev/null&quot; multiple times.</li> <li>You should not try to access a null disk in any way. For example, you shouldn't try to read it or mount it.</li>
</ul>
<p>Null disks are used for three main purposes:</p>
<dl> 
<dt>1.</dt> 
<dd>Performance testing of libguestfs (see <b><a href="/docs/linux/man/1-guestfs-performance/">guestfs-performance</a></b>(1)).</dd> 
<dt>2.</dt> 
<dd>The internal test suite.</dd> 
<dt>3.</dt> 
<dd>If you want to use libguestfs APIs that don’t refer to disks, since libguestfs requires that at least one disk is added, you should add a null disk. <p>For example, to test if a feature is available, use code like this:</p>  <pre> guestfs_h *g;
 char **groups = [ &quot;btrfs&quot;, NULL ];
 
 g = guestfs_create ();
 guestfs_add_drive (g, &quot;/dev/null&quot;);
 guestfs_launch (g);
 if (guestfs_available (g, groups) == 0) {
   // group(s) are available
 } else {
   // group(s) are not available
 }
 guestfs_close (g);
    </pre> </dd>
</dl> <h3>DISK IMAGE FORMATS</h3>
<p>Virtual disks come in a variety of formats. Some common formats are listed below.</p>
<p>Note that libguestfs itself is not responsible for handling the disk format: this is done using <b><a href="/docs/linux/man/1-qemu/">qemu</a></b>(1). If support for a particular format is missing or broken, this has to be fixed in qemu.</p>
<p><i>COMMON VIRTUAL DISK IMAGE FORMATS</i></p>
<dl> 
<dt><i>raw</i></dt> 
<dd>Raw format is simply a dump of the sequential bytes of the virtual hard disk. There is no header, container, compression or processing of any sort. <p>Since raw format requires no translation to read or write, it is both fast and very well supported by qemu and all other hypervisors. You can consider it to be a universal format that any hypervisor can access.</p> <p>Raw format files are not compressed and so take up the full space of the original disk image even when they are empty. A variation (on Linux/Unix at least) is to not store ranges of all-zero bytes by storing the file as a sparse file. This &quot;variant format&quot; is sometimes called <i>raw sparse</i>. Many utilities, including <b><a href="/docs/linux/man/1-virt-sparsify/">virt-sparsify</a></b>(1), can make raw disk images sparse.</p> </dd> 
<dt><i>qcow2</i></dt> 
<dd>Qcow2 is the native disk image format used by qemu. Internally it uses a two-level directory structure so that only blocks containing data are stored in the file. It also has many other features such as compression, snapshots and backing files. <p>There are at least two distinct variants of this format, although qemu (and hence libguestfs) handles both transparently to the user.</p> </dd> 
<dt><i>vmdk</i></dt> 
<dd>VMDK is VMware’s native disk image format. There are many variations. Modern qemu (hence libguestfs) supports most variations, but you should be aware that older versions of qemu had some very bad data-corrupting bugs in this area. <p>Note that VMware ESX exposes files with the name <i>guest-flat.vmdk</i>. These are not VMDK. They are raw format files which happen to have a &quot;.vmdk&quot; extension.</p> </dd> 
<dt><i>vdi</i></dt> 
<dd>VDI is VirtualBox’s native disk image format. Qemu (hence libguestfs) has generally good support for this.</dd> 
<dt><i>vpc</i></dt> 
 
<dt><i>vhd</i></dt> 
<dd>VPC (old) and VHD (modern) are the native disk image format of Microsoft (and previously, Connectix) Virtual PC and Hyper-V.</dd> 
<dt>Obsolete formats</dt> 
<dd>The following formats are obsolete and should not be used: <i>qcow</i> (aka <i>qcow1</i>), <i>cow</i>, <i>bochs</i>.</dd>
</dl>
<p><i>DETECTING THE FORMAT OF A DISK IMAGE</i></p>
<p>Firstly note there is a security issue with auto-detecting the format of a disk image. It may or may not apply in your use case. Read &quot;CVE-2010-3851&quot; below.</p>
<p>Libguestfs offers an API to get the format of a disk image (&quot;guestfs_disk_format&quot;), and it is safest to use this.</p>
<p><i>Don’t</i> be tempted to try parsing the text / human-readable output of &quot;qemu-img&quot; since it cannot be parsed reliably and securely. Also do not use the &quot;file&quot; command since the output of that changes over time.</p> <h2>CONNECTION MANAGEMENT</h2> <h3>guestfs_h *</h3>
<p>&quot;guestfs_h&quot; is the opaque type representing a connection handle. Create a handle by calling &quot;guestfs_create&quot; or &quot;guestfs_create_flags&quot;. Call &quot;guestfs_close&quot; to free the handle and release all resources used.</p>
<p>For information on using multiple handles and threads, see the section &quot;MULTIPLE HANDLES AND MULTIPLE THREADS&quot; above.</p> <h3>guestfs_create</h3>
<pre> guestfs_h *guestfs_create (void);
</pre>
<p>Create a connection handle.</p>
<p>On success this returns a non-NULL pointer to a handle. On error it returns NULL.</p>
<p>You have to &quot;configure&quot; the handle after creating it. This includes calling &quot;guestfs_add_drive_opts&quot; (or one of the equivalent calls) on the handle at least once.</p>
<p>After configuring the handle, you have to call &quot;guestfs_launch&quot;.</p>
<p>You may also want to configure error handling for the handle. See the &quot;ERROR HANDLING&quot; section below.</p> <h3>guestfs_create_flags</h3>
<pre> guestfs_h *guestfs_create_flags (unsigned flags [, ...]);
</pre>
<p>Create a connection handle, supplying extra flags and extra arguments to control how the handle is created.</p>
<p>On success this returns a non-NULL pointer to a handle. On error it returns NULL.</p>
<p>&quot;guestfs_create&quot; is equivalent to calling guestfs_create_flags(0).</p>
<p>The following flags may be logically ORed together. (Currently no extra arguments are used).</p>
<dl> 
<dt>&quot;GUESTFS_CREATE_NO_ENVIRONMENT&quot;</dt> 
<dd>Don’t parse any environment variables (such as &quot;LIBGUESTFS_DEBUG&quot; etc). <p>You can call &quot;guestfs_parse_environment&quot; or &quot;guestfs_parse_environment_list&quot; afterwards to parse environment variables. Alternately, <i>don't</i> call these functions if you want the handle to be unaffected by environment variables. See the example below.</p> <p>The default (if this flag is not given) is to implicitly call &quot;guestfs_parse_environment&quot;.</p> </dd> 
<dt>&quot;GUESTFS_CREATE_NO_CLOSE_ON_EXIT&quot;</dt> 
<dd>Don’t try to close the handle in an <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3) handler if the program exits without explicitly closing the handle. <p>The default (if this flag is not given) is to install such an atexit handler.</p> </dd>
</dl>
<p><i>USING </i><i>&quot;GUESTFS_CREATE_NO_ENVIRONMENT&quot;</i></p>
<p>You might use &quot;GUESTFS_CREATE_NO_ENVIRONMENT&quot; and an explicit call to &quot;guestfs_parse_environment&quot; like this:</p>

<pre> guestfs_h *g;
 int r;
 
 g = guestfs_create_flags (GUESTFS_CREATE_NO_ENVIRONMENT);
 if (!g) {
   perror (&quot;guestfs_create_flags&quot;);
   exit (EXIT_FAILURE);
 }
 r = guestfs_parse_environment (g);
 if (r == -1)
   exit (EXIT_FAILURE);
</pre>
<p>Or to create a handle which is unaffected by environment variables, omit the call to &quot;guestfs_parse_environment&quot; from the above code.</p>
<p>The above code has another advantage which is that any errors from parsing the environment are passed through the error handler, whereas &quot;guestfs_create&quot; prints errors on stderr and ignores them.</p> <h3>guestfs_close</h3>
<pre> void guestfs_close (guestfs_h *g);
</pre>
<p>This closes the connection handle and frees up all resources used. If a close callback was set on the handle, then it is called.</p>
<p>The correct way to close the handle is:</p>

<pre> if (guestfs_shutdown (g) == -1) {
   /* handle write errors here */
 }
 guestfs_close (g);
</pre>
<p>&quot;guestfs_shutdown&quot; is only needed if <b>all</b> of the following are true:</p>
<dl> 
<dt>1.</dt> 
<dd>one or more disks were added in read-write mode, <i>and</i></dd> 
<dt>2.</dt> 
<dd>guestfs_launch was called, <i>and</i></dd> 
<dt>3.</dt> 
<dd>you made some changes, <i>and</i></dd> 
<dt>4.</dt> 
<dd>you have a way to handle write errors (eg. by exiting with an error code or reporting something to the user).</dd>
</dl> <h2>ERROR HANDLING</h2>
<p>API functions can return errors. For example, almost all functions that return &quot;int&quot; will return -1 to indicate an error.</p>
<p>Additional information is available for errors: an error message string and optionally an error number (errno) if the thing that failed was a system call.</p>
<p>You can get at the additional information about the last error on the handle by calling &quot;guestfs_last_error&quot;, &quot;guestfs_last_errno&quot;, and/or by setting up an error handler with &quot;guestfs_set_error_handler&quot;.</p>
<p>When the handle is created, a default error handler is installed which prints the error message string to &quot;stderr&quot;. For small short-running command line programs it is sufficient to do:</p>

<pre> if (guestfs_launch (g) == -1)
   exit (EXIT_FAILURE);
</pre>
<p>since the default error handler will ensure that an error message has been printed to &quot;stderr&quot; before the program exits.</p>
<p>For other programs the caller will almost certainly want to install an alternate error handler or do error handling in-line as in the example below. The non-C language bindings all install NULL error handlers and turn errors into exceptions using code similar to this:</p>

<pre> const char *msg;
 int errnum;
 
 /* This disables the default behaviour of printing errors
    on stderr. */
 guestfs_set_error_handler (g, NULL, NULL);
 
 if (guestfs_launch (g) == -1) {
   /* Examine the error message and print it, throw it,
      etc. */
   msg = guestfs_last_error (g);
   errnum = guestfs_last_errno (g);
 
   fprintf (stderr, &quot;%s&quot;, msg);
   if (errnum != 0)
     fprintf (stderr, &quot;: %s&quot;, strerror (errnum));
   fprintf (stderr, &quot;\n&quot;);
 
   /* ... */
 }
</pre>
<p>&quot;guestfs_create&quot; returns &quot;NULL&quot; if the handle cannot be created, and because there is no handle if this happens there is no way to get additional error information. Since libguestfs ≥ 1.20, you can use &quot;guestfs_create_flags&quot; to properly deal with errors during handle creation, although the vast majority of programs can continue to use &quot;guestfs_create&quot; and not worry about this situation.</p>
<p>Out of memory errors are handled differently. The default action is to call <b><a href="/docs/linux/man/3-abort/">abort</a></b>(3). If this is undesirable, then you can set a handler using &quot;guestfs_set_out_of_memory_handler&quot;.</p> <h3>guestfs_last_error</h3>
<pre> const char *guestfs_last_error (guestfs_h *g);
</pre>
<p>This returns the last error message that happened on &quot;g&quot;. If there has not been an error since the handle was created, then this returns &quot;NULL&quot;.</p>
<p>Note the returned string does <i>not</i> have a newline character at the end. Most error messages are single lines. Some are split over multiple lines and contain &quot;\n&quot; characters within the string but not at the end.</p>
<p>The lifetime of the returned string is until the next error occurs on the same handle, or &quot;guestfs_close&quot; is called. If you need to keep it longer, copy it.</p> <h3>guestfs_last_errno</h3>
<pre> int guestfs_last_errno (guestfs_h *g);
</pre>
<p>This returns the last error number (errno) that happened on &quot;g&quot;.</p>
<p>If successful, an errno integer not equal to zero is returned.</p>
<p>In many cases the special errno &quot;ENOTSUP&quot; is returned if you tried to call a function or use a feature which is not supported.</p>
<p>If no error number is available, this returns 0. This call can return 0 in three situations:</p>
<dl> 
<dt>1.</dt> 
<dd>There has not been any error on the handle.</dd> 
<dt>2.</dt> 
<dd>There has been an error but the errno was meaningless. This corresponds to the case where the error did not come from a failed system call, but for some other reason.</dd> 
<dt>3.</dt> 
<dd>There was an error from a failed system call, but for some reason the errno was not captured and returned. This usually indicates a bug in libguestfs.</dd>
</dl>
<p>Libguestfs tries to convert the errno from inside the appliance into a corresponding errno for the caller (not entirely trivial: the appliance might be running a completely different operating system from the library and error numbers are not standardized across Un*xen). If this could not be done, then the error is translated to &quot;EINVAL&quot;. In practice this should only happen in very rare circumstances.</p> <h3>guestfs_set_error_handler</h3>
<pre> typedef void (*guestfs_error_handler_cb) (guestfs_h *g,
                                           void *opaque,
                                           const char *msg);
 void guestfs_set_error_handler (guestfs_h *g,
                                 guestfs_error_handler_cb cb,
                                 void *opaque);
</pre>
<p>The callback &quot;cb&quot; will be called if there is an error. The parameters passed to the callback are an opaque data pointer and the error message string.</p>
<p>&quot;errno&quot; is not passed to the callback. To get that the callback must call &quot;guestfs_last_errno&quot;.</p>
<p>Note that the message string &quot;msg&quot; is freed as soon as the callback function returns, so if you want to stash it somewhere you must make your own copy.</p>
<p>The default handler prints messages on &quot;stderr&quot;.</p>
<p>If you set &quot;cb&quot; to &quot;NULL&quot; then <i>no</i> handler is called.</p> <h3>guestfs_get_error_handler</h3>
<pre> guestfs_error_handler_cb guestfs_get_error_handler (guestfs_h *g,
                                                     void **opaque_rtn);
</pre>
<p>Returns the current error handler callback.</p> <h3>guestfs_push_error_handler</h3>
<pre> void guestfs_push_error_handler (guestfs_h *g,
                                  guestfs_error_handler_cb cb,
                                  void *opaque);
</pre>
<p>This is the same as &quot;guestfs_set_error_handler&quot;, except that the old error handler is stashed away in a stack inside the handle. You can restore the previous error handler by calling &quot;guestfs_pop_error_handler&quot;.</p>
<p>Use the following code to temporarily disable errors around a function:</p>

<pre> guestfs_push_error_handler (g, NULL, NULL);
 guestfs_mkdir (g, &quot;/foo&quot;); /* We don't care if this fails. */
 guestfs_pop_error_handler (g);
</pre> <h3>guestfs_pop_error_handler</h3>
<pre> void guestfs_pop_error_handler (guestfs_h *g);
</pre>
<p>Restore the previous error handler (see &quot;guestfs_push_error_handler&quot;).</p>
<p>If you pop the stack too many times, then the default error handler is restored.</p> <h3>guestfs_set_out_of_memory_handler</h3>
<pre> typedef void (*guestfs_abort_cb) (void);
 void guestfs_set_out_of_memory_handler (guestfs_h *g,
                                         guestfs_abort_cb);
</pre>
<p>The callback &quot;cb&quot; will be called if there is an out of memory situation. <i>Note this callback must not return</i>.</p>
<p>The default is to call <b><a href="/docs/linux/man/3-abort/">abort</a></b>(3).</p>
<p>You cannot set &quot;cb&quot; to &quot;NULL&quot;. You can’t ignore out of memory situations.</p> <h3>guestfs_get_out_of_memory_handler</h3>
<pre> guestfs_abort_fn guestfs_get_out_of_memory_handler (guestfs_h *g);
</pre>
<p>This returns the current out of memory handler.</p> <h2>API CALLS</h2> <h3>guestfs_acl_delete_def_file</h3>
<pre> int
 guestfs_acl_delete_def_file (guestfs_h *g,
                              const char *dir);
</pre>
<p>This function deletes the default POSIX Access Control List (ACL) attached to directory &quot;dir&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;acl&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.63)</p> <h3>guestfs_acl_get_file</h3>
<pre> char *
 guestfs_acl_get_file (guestfs_h *g,
                       const char *path,
                       const char *acltype);
</pre>
<p>This function returns the POSIX Access Control List (ACL) attached to &quot;path&quot;. The ACL is returned in &quot;long text form&quot; (see <b><a href="/docs/linux/man/5-acl/">acl</a></b>(5)).</p>
<p>The &quot;acltype&quot; parameter may be:</p>
<dl> 
<dt>&quot;access&quot;</dt> 
<dd>Return the ordinary (access) ACL for any file, directory or other filesystem object.</dd> 
<dt>&quot;default&quot;</dt> 
<dd>Return the default ACL. Normally this only makes sense if &quot;path&quot; is a directory.</dd>
</dl>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>This function depends on the feature &quot;acl&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.63)</p> <h3>guestfs_acl_set_file</h3>
<pre> int
 guestfs_acl_set_file (guestfs_h *g,
                       const char *path,
                       const char *acltype,
                       const char *acl);
</pre>
<p>This function sets the POSIX Access Control List (ACL) attached to &quot;path&quot;.</p>
<p>The &quot;acltype&quot; parameter may be:</p>
<dl> 
<dt>&quot;access&quot;</dt> 
<dd>Set the ordinary (access) ACL for any file, directory or other filesystem object.</dd> 
<dt>&quot;default&quot;</dt> 
<dd>Set the default ACL. Normally this only makes sense if &quot;path&quot; is a directory.</dd>
</dl>
<p>The &quot;acl&quot; parameter is the new ACL in either &quot;long text form&quot; or &quot;short text form&quot; (see <b><a href="/docs/linux/man/5-acl/">acl</a></b>(5)). The new ACL completely replaces any previous ACL on the file. The ACL must contain the full Unix permissions (eg. &quot;u::rwx,g::rx,o::rx&quot;).</p>
<p>If you are specifying individual users or groups, then the mask field is also required (eg. &quot;m::rwx&quot;), followed by the &quot;u:<i>ID</i>:...&quot; and/or &quot;g:<i>ID</i>:...&quot; field(s). A full ACL string might therefore look like this:</p>

<pre> u::rwx,g::rwx,o::rwx,m::rwx,u:500:rwx,g:500:rwx
 \ Unix permissions / \mask/ \      ACL        /
</pre>
<p>You should use numeric UIDs and GIDs. To map usernames and groupnames to the correct numeric ID in the context of the guest, use the Augeas functions (see &quot;guestfs_aug_init&quot;).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;acl&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.63)</p> <h3>guestfs_add_cdrom</h3>
<pre> int
 guestfs_add_cdrom (guestfs_h *g,
                    const char *filename);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_add_drive_ro&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This function adds a virtual CD-ROM disk image to the guest.</p>
<p>The image is added as read-only drive, so this function is equivalent of &quot;guestfs_add_drive_ro&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.3)</p> <h3>guestfs_add_domain</h3>
<pre> int
 guestfs_add_domain (guestfs_h *g,
                     const char *dom,
                     ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_ADD_DOMAIN_LIBVIRTURI, const char *libvirturi,
 GUESTFS_ADD_DOMAIN_READONLY, int readonly,
 GUESTFS_ADD_DOMAIN_IFACE, const char *iface,
 GUESTFS_ADD_DOMAIN_LIVE, int live,
 GUESTFS_ADD_DOMAIN_ALLOWUUID, int allowuuid,
 GUESTFS_ADD_DOMAIN_READONLYDISK, const char *readonlydisk,
 GUESTFS_ADD_DOMAIN_CACHEMODE, const char *cachemode,
 GUESTFS_ADD_DOMAIN_DISCARD, const char *discard,
 GUESTFS_ADD_DOMAIN_COPYONREAD, int copyonread,
</pre>
<p>This function adds the disk(s) attached to the named libvirt domain &quot;dom&quot;. It works by connecting to libvirt, requesting the domain and domain XML from libvirt, parsing it for disks, and calling &quot;guestfs_add_drive_opts&quot; on each one.</p>
<p>The number of disks added is returned. This operation is atomic: if an error is returned, then no disks are added.</p>
<p>This function does some minimal checks to make sure the libvirt domain is not running (unless &quot;readonly&quot; is true). In a future version we will try to acquire the libvirt lock on each disk.</p>
<p>Disks must be accessible locally. This often means that adding disks from a remote libvirt connection (see https://libvirt.org/remote.html) will fail unless those disks are accessible via the same device path locally too.</p>
<p>The optional &quot;libvirturi&quot; parameter sets the libvirt URI (see https://libvirt.org/uri.html). If this is not set then we connect to the default libvirt URI (or one set through an environment variable, see the libvirt documentation for full details).</p>
<p>The optional &quot;live&quot; flag is ignored in libguestfs ≥ 1.48.</p>
<p>If the &quot;allowuuid&quot; flag is true (default is false) then a UUID <i>may</i> be passed instead of the domain name. The &quot;dom&quot; string is treated as a UUID first and looked up, and if that lookup fails then we treat &quot;dom&quot; as a name as usual.</p>
<p>The optional &quot;readonlydisk&quot; parameter controls what we do for disks which are marked &lt;readonly/&gt; in the libvirt XML. Possible values are:</p>
<dl> 
<dt>readonlydisk = &quot;error&quot;</dt> 
<dd>If &quot;readonly&quot; is false: <p>The whole call is aborted with an error if any disk with the &lt;readonly/&gt; flag is found.</p> <p>If &quot;readonly&quot; is true:</p> <p>Disks with the &lt;readonly/&gt; flag are added read-only.</p> </dd> 
<dt>readonlydisk = &quot;read&quot;</dt> 
<dd>If &quot;readonly&quot; is false: <p>Disks with the &lt;readonly/&gt; flag are added read-only. Other disks are added read/write.</p> <p>If &quot;readonly&quot; is true:</p> <p>Disks with the &lt;readonly/&gt; flag are added read-only.</p> </dd> 
<dt>readonlydisk = &quot;write&quot; (default)</dt> 
<dd>If &quot;readonly&quot; is false: <p>Disks with the &lt;readonly/&gt; flag are added read/write.</p> <p>If &quot;readonly&quot; is true:</p> <p>Disks with the &lt;readonly/&gt; flag are added read-only.</p> </dd> 
<dt>readonlydisk = &quot;ignore&quot;</dt> 
<dd>If &quot;readonly&quot; is true or false: <p>Disks with the &lt;readonly/&gt; flag are skipped.</p> </dd>
</dl>
<p>If present, the value of &quot;logical_block_size&quot; attribute of &lt;blockio/&gt; tag in libvirt XML will be passed as &quot;blocksize&quot; parameter to &quot;guestfs_add_drive_opts&quot;.</p>
<p>The other optional parameters are passed directly through to &quot;guestfs_add_drive_opts&quot;.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.7.4)</p> <h3>guestfs_add_domain_va</h3>
<pre> int
 guestfs_add_domain_va (guestfs_h *g,
                        const char *dom,
                        va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_add_domain&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_add_domain_argv</h3>
<pre> int
 guestfs_add_domain_argv (guestfs_h *g,
                          const char *dom,
                          const struct guestfs_add_domain_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_add_domain&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_add_drive</h3>
<pre> int
 guestfs_add_drive (guestfs_h *g,
                    const char *filename);
</pre>
<p>This function is provided for backwards compatibility with earlier versions of libguestfs. It simply calls &quot;guestfs_add_drive_opts&quot; with no optional arguments.</p>
<p>(Added in 0.3)</p> <h3>guestfs_add_drive_opts</h3>
<pre> int
 guestfs_add_drive_opts (guestfs_h *g,
                         const char *filename,
                         ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_ADD_DRIVE_OPTS_READONLY, int readonly,
 GUESTFS_ADD_DRIVE_OPTS_FORMAT, const char *format,
 GUESTFS_ADD_DRIVE_OPTS_IFACE, const char *iface,
 GUESTFS_ADD_DRIVE_OPTS_NAME, const char *name,
 GUESTFS_ADD_DRIVE_OPTS_LABEL, const char *label,
 GUESTFS_ADD_DRIVE_OPTS_PROTOCOL, const char *protocol,
 GUESTFS_ADD_DRIVE_OPTS_SERVER, char *const *server,
 GUESTFS_ADD_DRIVE_OPTS_USERNAME, const char *username,
 GUESTFS_ADD_DRIVE_OPTS_SECRET, const char *secret,
 GUESTFS_ADD_DRIVE_OPTS_CACHEMODE, const char *cachemode,
 GUESTFS_ADD_DRIVE_OPTS_DISCARD, const char *discard,
 GUESTFS_ADD_DRIVE_OPTS_COPYONREAD, int copyonread,
 GUESTFS_ADD_DRIVE_OPTS_BLOCKSIZE, int blocksize,
</pre>
<p>This function adds a disk image called <i>filename</i> to the handle. <i>filename</i> may be a regular host file or a host device.</p>
<p>When this function is called before &quot;guestfs_launch&quot; (the usual case) then the first time you call this function, the disk appears in the API as <i>/dev/sda</i>, the second time as <i>/dev/sdb</i>, and so on.</p>
<p>You don't necessarily need to be root when using libguestfs. However you obviously do need sufficient permissions to access the filename for whatever operations you want to perform (ie. read access if you just want to read the image or write access if you want to modify the image).</p>
<p>This call checks that <i>filename</i> exists.</p>
<p><i>filename</i> may be the special string &quot;/dev/null&quot;. See &quot;NULL DISKS&quot;.</p>
<p>The optional arguments are:</p>
<dl> 
<dt>&quot;readonly&quot;</dt> 
<dd>If true then the image is treated as read-only. Writes are still allowed, but they are stored in a temporary snapshot overlay which is discarded at the end. The disk that you add is not modified.</dd> 
<dt>&quot;format&quot;</dt> 
<dd>This forces the image format. If you omit this (or use &quot;guestfs_add_drive&quot; or &quot;guestfs_add_drive_ro&quot;) then the format is automatically detected. Possible formats include &quot;raw&quot; and &quot;qcow2&quot;. <p>Automatic detection of the format opens you up to a potential security hole when dealing with untrusted raw-format images. See CVE-2010-3851 and RHBZ#642934. Specifying the format closes this security hole.</p> </dd> 
<dt>&quot;iface&quot;</dt> 
<dd>This rarely-used option lets you emulate the behaviour of the deprecated &quot;guestfs_add_drive_with_if&quot; call (q.v.)</dd> 
<dt>&quot;name&quot;</dt> 
<dd>This field used to be passed as a hint for guest inspection, but it is no longer used.</dd> 
<dt>&quot;label&quot;</dt> 
<dd>Give the disk a label. The label should be a unique, short string using <i>only</i> ASCII characters &quot;[a-zA-Z]&quot;. As well as its usual name in the API (such as <i>/dev/sda</i>), the drive will also be named <i>/dev/disk/guestfs/label</i>. <p>See &quot;DISK LABELS&quot;.</p> </dd> 
<dt>&quot;protocol&quot;</dt> 
<dd>The optional protocol argument can be used to select an alternate source protocol. <p>See also: &quot;REMOTE STORAGE&quot;.</p> </dd>
</dl> <dl> 
<dt>&quot;protocol = &quot;file&quot;&quot;</dt> 
<dd><i>filename</i> is interpreted as a local file or device. This is the default if the optional protocol parameter is omitted.</dd> 
<dt>&quot;protocol = &quot;ftp&quot;|&quot;ftps&quot;|&quot;http&quot;|&quot;https&quot;&quot;</dt> 
<dd>Connect to a remote FTP or HTTP server. The &quot;server&quot; parameter must also be supplied - see below. <p>See also: &quot;FTP AND HTTP&quot;</p> </dd> 
<dt>&quot;protocol = &quot;iscsi&quot;&quot;</dt> 
<dd>Connect to the iSCSI server. The &quot;server&quot; parameter must also be supplied - see below. The &quot;username&quot; parameter may be supplied. See below. The &quot;secret&quot; parameter may be supplied. See below. <p>See also: &quot;ISCSI&quot;.</p> </dd> 
<dt>&quot;protocol = &quot;nbd&quot;&quot;</dt> 
<dd>Connect to the Network Block Device server. The &quot;server&quot; parameter must also be supplied - see below. <p>See also: &quot;NETWORK BLOCK DEVICE&quot;.</p> </dd> 
<dt>&quot;protocol = &quot;rbd&quot;&quot;</dt> 
<dd>Connect to the Ceph (librbd/RBD) server. The &quot;server&quot; parameter must also be supplied - see below. The &quot;username&quot; parameter may be supplied. See below. The &quot;secret&quot; parameter may be supplied. See below. <p>See also: &quot;CEPH&quot;.</p> </dd> 
<dt>&quot;protocol = &quot;ssh&quot;&quot;</dt> 
<dd>Connect to the Secure Shell (ssh) server. <p>The &quot;server&quot; parameter must be supplied. The &quot;username&quot; parameter may be supplied. See below.</p> <p>See also: &quot;SSH&quot;.</p> </dd>
</dl> 
<dl> 
<dt>&quot;server&quot;</dt> 
<dd>For protocols which require access to a remote server, this is a list of server(s).  <pre> Protocol       Number of servers required
 --------       --------------------------
 file           List must be empty or param not used at all
 ftp|ftps|http|https  Exactly one
 iscsi          Exactly one
 nbd            Exactly one
 rbd            Zero or more
 ssh            Exactly one
    </pre> <p>Each list element is a string specifying a server. The string must be in one of the following formats:</p>  <pre> hostname
 hostname:port
 tcp:hostname
 tcp:hostname:port
 unix:/path/to/socket
    </pre> <p>If the port number is omitted, then the standard port number for the protocol is used (see <i>/etc/services</i>).</p> </dd> 
<dt>&quot;username&quot;</dt> 
<dd>For the &quot;ftp&quot;, &quot;ftps&quot;, &quot;http&quot;, &quot;https&quot;, &quot;iscsi&quot;, &quot;rbd&quot; and &quot;ssh&quot; protocols, this specifies the remote username. <p>If not given, then the local username is used for &quot;ssh&quot;, and no authentication is attempted for ceph. But note this sometimes may give unexpected results, for example if using the libvirt backend and if the libvirt backend is configured to start the qemu appliance as a special user such as &quot;qemu.qemu&quot;. If in doubt, specify the remote username you want.</p> </dd> 
<dt>&quot;secret&quot;</dt> 
<dd>For the &quot;rbd&quot; protocol only, this specifies the ‘secret’ to use when connecting to the remote device. It must be base64 encoded. <p>If not given, then a secret matching the given username will be looked up in the default keychain locations, or if no username is given, then no authentication will be used.</p> </dd> 
<dt>&quot;cachemode&quot;</dt> 
<dd>Choose whether or not libguestfs will obey sync operations (safe but slow) or not (unsafe but fast). The possible values for this string are:</dd>
</dl> <dl> 
<dt>&quot;cachemode = &quot;writeback&quot;&quot;</dt> 
<dd>This is the default. <p>Write operations in the API do not return until a <b><a href="/docs/linux/man/2-write/">write</a></b>(2) call has completed in the host [but note this does not imply that anything gets written to disk].</p> <p>Sync operations in the API, including implicit syncs caused by filesystem journalling, will not return until an <b><a href="/docs/linux/man/2-fdatasync/">fdatasync</a></b>(2) call has completed in the host, indicating that data has been committed to disk.</p> </dd> 
<dt>&quot;cachemode = &quot;unsafe&quot;&quot;</dt> 
<dd>In this mode, there are no guarantees. Libguestfs may cache anything and ignore sync requests. This is suitable only for scratch or temporary disks.</dd>
</dl> 
<dl> 
<dt>&quot;discard&quot;</dt> 
<dd>Enable or disable discard (a.k.a. trim or unmap) support on this drive. If enabled, operations such as &quot;guestfs_fstrim&quot; will be able to discard / make thin / punch holes in the underlying host file or device. <p>Possible discard settings are:</p> </dd>
</dl> <dl> 
<dt>&quot;discard = &quot;disable&quot;&quot;</dt> 
<dd>Disable discard support. This is the default.</dd> 
<dt>&quot;discard = &quot;enable&quot;&quot;</dt> 
<dd>Enable discard support. Fail if discard is not possible.</dd> 
<dt>&quot;discard = &quot;besteffort&quot;&quot;</dt> 
<dd>Enable discard support if possible, but don't fail if it is not supported. <p>Since not all backends and not all underlying systems support discard, this is a good choice if you want to use discard if possible, but don't mind if it doesn't work.</p> </dd>
</dl> 
<dl> 
<dt>&quot;copyonread&quot;</dt> 
<dd>The boolean parameter &quot;copyonread&quot; enables copy-on-read support. This only affects disk formats which have backing files, and causes reads to be stored in the overlay layer, speeding up multiple reads of the same area of disk. <p>The default is false.</p> </dd> 
<dt>&quot;blocksize&quot;</dt> 
<dd>This parameter sets the sector size of the disk. Possible values are 512 (the default if the parameter is omitted) or 4096. Use 4096 when handling an &quot;Advanced Format&quot; disk that uses 4K sector size (https://en.wikipedia.org/wiki/Advanced_Format). <p>Only a subset of the backends support this parameter (currently only the libvirt and direct backends do).</p> </dd>
</dl>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.3)</p> <h3>guestfs_add_drive_opts_va</h3>
<pre> int
 guestfs_add_drive_opts_va (guestfs_h *g,
                            const char *filename,
                            va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_add_drive_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_add_drive_opts_argv</h3>
<pre> int
 guestfs_add_drive_opts_argv (guestfs_h *g,
                              const char *filename,
                              const struct guestfs_add_drive_opts_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_add_drive_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_add_drive_ro</h3>
<pre> int
 guestfs_add_drive_ro (guestfs_h *g,
                       const char *filename);
</pre>
<p>This function is the equivalent of calling &quot;guestfs_add_drive_opts&quot; with the optional parameter &quot;GUESTFS_ADD_DRIVE_OPTS_READONLY&quot; set to 1, so the disk is added read-only, with the format being detected automatically.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.38)</p> <h3>guestfs_add_drive_ro_with_if</h3>
<pre> int
 guestfs_add_drive_ro_with_if (guestfs_h *g,
                               const char *filename,
                               const char *iface);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_add_drive&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This is the same as &quot;guestfs_add_drive_ro&quot; but it allows you to specify the QEMU interface emulation to use at run time. Both the direct and the libvirt backends ignore &quot;iface&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.84)</p> <h3>guestfs_add_drive_scratch</h3>
<pre> int
 guestfs_add_drive_scratch (guestfs_h *g,
                            int64_t size,
                            ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_ADD_DRIVE_SCRATCH_NAME, const char *name,
 GUESTFS_ADD_DRIVE_SCRATCH_LABEL, const char *label,
 GUESTFS_ADD_DRIVE_SCRATCH_BLOCKSIZE, int blocksize,
</pre>
<p>This command adds a temporary scratch drive to the handle. The &quot;size&quot; parameter is the virtual size (in bytes). The scratch drive is blank initially (all reads return zeroes until you start writing to it). The drive is deleted when the handle is closed.</p>
<p>The optional arguments &quot;name&quot;, &quot;label&quot; and &quot;blocksize&quot; are passed through to &quot;guestfs_add_drive_opts&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.23.10)</p> <h3>guestfs_add_drive_scratch_va</h3>
<pre> int
 guestfs_add_drive_scratch_va (guestfs_h *g,
                               int64_t size,
                               va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_add_drive_scratch&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_add_drive_scratch_argv</h3>
<pre> int
 guestfs_add_drive_scratch_argv (guestfs_h *g,
                                 int64_t size,
                                 const struct guestfs_add_drive_scratch_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_add_drive_scratch&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_add_drive_with_if</h3>
<pre> int
 guestfs_add_drive_with_if (guestfs_h *g,
                            const char *filename,
                            const char *iface);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_add_drive&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This is the same as &quot;guestfs_add_drive&quot; but it allows you to specify the QEMU interface emulation to use at run time. Both the direct and the libvirt backends ignore &quot;iface&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.84)</p> <h3>guestfs_add_libvirt_dom</h3>
<pre> int
 guestfs_add_libvirt_dom (guestfs_h *g,
                          void * /* really virDomainPtr */ dom,
                          ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_ADD_LIBVIRT_DOM_READONLY, int readonly,
 GUESTFS_ADD_LIBVIRT_DOM_IFACE, const char *iface,
 GUESTFS_ADD_LIBVIRT_DOM_LIVE, int live,
 GUESTFS_ADD_LIBVIRT_DOM_READONLYDISK, const char *readonlydisk,
 GUESTFS_ADD_LIBVIRT_DOM_CACHEMODE, const char *cachemode,
 GUESTFS_ADD_LIBVIRT_DOM_DISCARD, const char *discard,
 GUESTFS_ADD_LIBVIRT_DOM_COPYONREAD, int copyonread,
</pre>
<p>This function adds the disk(s) attached to the libvirt domain &quot;dom&quot;. It works by requesting the domain XML from libvirt, parsing it for disks, and calling &quot;guestfs_add_drive_opts&quot; on each one.</p>
<p>In the C API we declare &quot;void *dom&quot;, but really it has type &quot;virDomainPtr dom&quot;. This is so we don't need &lt;libvirt.h&gt;.</p>
<p>The number of disks added is returned. This operation is atomic: if an error is returned, then no disks are added.</p>
<p>This function does some minimal checks to make sure the libvirt domain is not running (unless &quot;readonly&quot; is true). In a future version we will try to acquire the libvirt lock on each disk.</p>
<p>Disks must be accessible locally. This often means that adding disks from a remote libvirt connection (see https://libvirt.org/remote.html) will fail unless those disks are accessible via the same device path locally too.</p>
<p>The optional &quot;live&quot; flag is ignored in libguestfs ≥ 1.48.</p>
<p>The optional &quot;readonlydisk&quot; parameter controls what we do for disks which are marked &lt;readonly/&gt; in the libvirt XML. See &quot;guestfs_add_domain&quot; for possible values.</p>
<p>If present, the value of &quot;logical_block_size&quot; attribute of &lt;blockio/&gt; tag in libvirt XML will be passed as &quot;blocksize&quot; parameter to &quot;guestfs_add_drive_opts&quot;.</p>
<p>The other optional parameters are passed directly through to &quot;guestfs_add_drive_opts&quot;.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.29.14)</p> <h3>guestfs_add_libvirt_dom_va</h3>
<pre> int
 guestfs_add_libvirt_dom_va (guestfs_h *g,
                             void * /* really virDomainPtr */ dom,
                             va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_add_libvirt_dom&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_add_libvirt_dom_argv</h3>
<pre> int
 guestfs_add_libvirt_dom_argv (guestfs_h *g,
                               void * /* really virDomainPtr */ dom,
                               const struct guestfs_add_libvirt_dom_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_add_libvirt_dom&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_aug_clear</h3>
<pre> int
 guestfs_aug_clear (guestfs_h *g,
                    const char *augpath);
</pre>
<p>Set the value associated with &quot;path&quot; to &quot;NULL&quot;. This is the same as the <b><a href="/docs/linux/man/1-augtool/">augtool</a></b>(1) &quot;clear&quot; command.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.3.4)</p> <h3>guestfs_aug_close</h3>
<pre> int
 guestfs_aug_close (guestfs_h *g);
</pre>
<p>Close the current Augeas handle and free up any resources used by it. After calling this, you have to call &quot;guestfs_aug_init&quot; again before you can use any other Augeas functions.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.7)</p> <h3>guestfs_aug_defnode</h3>
<pre> struct guestfs_int_bool *
 guestfs_aug_defnode (guestfs_h *g,
                      const char *name,
                      const char *expr,
                      const char *val);
</pre>
<p>Defines a variable &quot;name&quot; whose value is the result of evaluating &quot;expr&quot;.</p>
<p>If &quot;expr&quot; evaluates to an empty nodeset, a node is created, equivalent to calling &quot;guestfs_aug_set&quot; &quot;expr&quot;, &quot;val&quot;. &quot;name&quot; will be the nodeset containing that single node.</p>
<p>On success this returns a pair containing the number of nodes in the nodeset, and a boolean flag if a node was created.</p>
<p>This function returns a &quot;struct guestfs_int_bool *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_int_bool&quot;</i><i> after use</i>.</p>
<p>(Added in 0.7)</p> <h3>guestfs_aug_defvar</h3>
<pre> int
 guestfs_aug_defvar (guestfs_h *g,
                     const char *name,
                     const char *expr);
</pre>
<p>Defines an Augeas variable &quot;name&quot; whose value is the result of evaluating &quot;expr&quot;. If &quot;expr&quot; is NULL, then &quot;name&quot; is undefined.</p>
<p>On success this returns the number of nodes in &quot;expr&quot;, or 0 if &quot;expr&quot; evaluates to something which is not a nodeset.</p>
<p>On error this function returns -1.</p>
<p>(Added in 0.7)</p> <h3>guestfs_aug_get</h3>
<pre> char *
 guestfs_aug_get (guestfs_h *g,
                  const char *augpath);
</pre>
<p>Look up the value associated with &quot;path&quot;. If &quot;path&quot; matches exactly one node, the &quot;value&quot; is returned.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 0.7)</p> <h3>guestfs_aug_init</h3>
<pre> int
 guestfs_aug_init (guestfs_h *g,
                   const char *root,
                   int flags);
</pre>
<p>Create a new Augeas handle for editing configuration files. If there was any previous Augeas handle associated with this guestfs session, then it is closed.</p>
<p>You must call this before using any other &quot;guestfs_aug_*&quot; commands.</p>
<p>&quot;root&quot; is the filesystem root. &quot;root&quot; must not be NULL, use <i>/</i> instead.</p>
<p>The flags are the same as the flags defined in &lt;augeas.h&gt;, the logical <i>or</i> of the following integers:</p>
<dl> 
<dt>&quot;AUG_SAVE_BACKUP&quot; = 1</dt> 
<dd>Keep the original file with a &quot;.augsave&quot; extension.</dd> 
<dt>&quot;AUG_SAVE_NEWFILE&quot; = 2</dt> 
<dd>Save changes into a file with extension &quot;.augnew&quot;, and do not overwrite original. Overrides &quot;AUG_SAVE_BACKUP&quot;.</dd> 
<dt>&quot;AUG_TYPE_CHECK&quot; = 4</dt> 
<dd>Typecheck lenses. <p>This option is only useful when debugging Augeas lenses. Use of this option may require additional memory for the libguestfs appliance. You may need to set the &quot;LIBGUESTFS_MEMSIZE&quot; environment variable or call &quot;guestfs_set_memsize&quot;.</p> </dd> 
<dt>&quot;AUG_NO_STDINC&quot; = 8</dt> 
<dd>Do not use standard load path for modules.</dd> 
<dt>&quot;AUG_SAVE_NOOP&quot; = 16</dt> 
<dd>Make save a no-op, just record what would have been changed.</dd> 
<dt>&quot;AUG_NO_LOAD&quot; = 32</dt> 
<dd>Do not load the tree in &quot;guestfs_aug_init&quot;.</dd>
</dl>
<p>To close the handle, you can call &quot;guestfs_aug_close&quot;.</p>
<p>To find out more about Augeas, see http://augeas.net/.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.7)</p> <h3>guestfs_aug_insert</h3>
<pre> int
 guestfs_aug_insert (guestfs_h *g,
                     const char *augpath,
                     const char *label,
                     int before);
</pre>
<p>Create a new sibling &quot;label&quot; for &quot;path&quot;, inserting it into the tree before or after &quot;path&quot; (depending on the boolean flag &quot;before&quot;).</p>
<p>&quot;path&quot; must match exactly one existing node in the tree, and &quot;label&quot; must be a label, ie. not contain <i>/</i>, &quot;*&quot; or end with a bracketed index &quot;[N]&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.7)</p> <h3>guestfs_aug_label</h3>
<pre> char *
 guestfs_aug_label (guestfs_h *g,
                    const char *augpath);
</pre>
<p>The label (name of the last element) of the Augeas path expression &quot;augpath&quot; is returned. &quot;augpath&quot; must match exactly one node, else this function returns an error.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.23.14)</p> <h3>guestfs_aug_load</h3>
<pre> int
 guestfs_aug_load (guestfs_h *g);
</pre>
<p>Load files into the tree.</p>
<p>See &quot;aug_load&quot; in the Augeas documentation for the full gory details.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.7)</p> <h3>guestfs_aug_ls</h3>
<pre> char **
 guestfs_aug_ls (guestfs_h *g,
                 const char *augpath);
</pre>
<p>This is just a shortcut for listing &quot;guestfs_aug_match&quot; &quot;path/*&quot; and sorting the resulting nodes into alphabetical order.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 0.8)</p> <h3>guestfs_aug_match</h3>
<pre> char **
 guestfs_aug_match (guestfs_h *g,
                    const char *augpath);
</pre>
<p>Returns a list of paths which match the path expression &quot;path&quot;. The returned paths are sufficiently qualified so that they match exactly one node in the current tree.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 0.7)</p> <h3>guestfs_aug_mv</h3>
<pre> int
 guestfs_aug_mv (guestfs_h *g,
                 const char *src,
                 const char *dest);
</pre>
<p>Move the node &quot;src&quot; to &quot;dest&quot;. &quot;src&quot; must match exactly one node. &quot;dest&quot; is overwritten if it exists.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.7)</p> <h3>guestfs_aug_rm</h3>
<pre> int
 guestfs_aug_rm (guestfs_h *g,
                 const char *augpath);
</pre>
<p>Remove &quot;path&quot; and all of its children.</p>
<p>On success this returns the number of entries which were removed.</p>
<p>On error this function returns -1.</p>
<p>(Added in 0.7)</p> <h3>guestfs_aug_save</h3>
<pre> int
 guestfs_aug_save (guestfs_h *g);
</pre>
<p>This writes all pending changes to disk.</p>
<p>The flags which were passed to &quot;guestfs_aug_init&quot; affect exactly how files are saved.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.7)</p> <h3>guestfs_aug_set</h3>
<pre> int
 guestfs_aug_set (guestfs_h *g,
                  const char *augpath,
                  const char *val);
</pre>
<p>Set the value associated with &quot;augpath&quot; to &quot;val&quot;.</p>
<p>In the Augeas API, it is possible to clear a node by setting the value to NULL. Due to an oversight in the libguestfs API you cannot do that with this call. Instead you must use the &quot;guestfs_aug_clear&quot; call.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.7)</p> <h3>guestfs_aug_setm</h3>
<pre> int
 guestfs_aug_setm (guestfs_h *g,
                   const char *base,
                   const char *sub,
                   const char *val);
</pre>
<p>Change multiple Augeas nodes in a single operation. &quot;base&quot; is an expression matching multiple nodes. &quot;sub&quot; is a path expression relative to &quot;base&quot;. All nodes matching &quot;base&quot; are found, and then for each node, &quot;sub&quot; is changed to &quot;val&quot;. &quot;sub&quot; may also be &quot;NULL&quot; in which case the &quot;base&quot; nodes are modified.</p>
<p>This returns the number of nodes modified.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.23.14)</p> <h3>guestfs_aug_transform</h3>
<pre> int
 guestfs_aug_transform (guestfs_h *g,
                        const char *lens,
                        const char *file,
                        ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_AUG_TRANSFORM_REMOVE, int remove,
</pre>
<p>Add an Augeas transformation for the specified &quot;lens&quot; so it can handle &quot;file&quot;.</p>
<p>If &quot;remove&quot; is true (&quot;false&quot; by default), then the transformation is removed.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.35.2)</p> <h3>guestfs_aug_transform_va</h3>
<pre> int
 guestfs_aug_transform_va (guestfs_h *g,
                           const char *lens,
                           const char *file,
                           va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_aug_transform&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_aug_transform_argv</h3>
<pre> int
 guestfs_aug_transform_argv (guestfs_h *g,
                             const char *lens,
                             const char *file,
                             const struct guestfs_aug_transform_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_aug_transform&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_available</h3>
<pre> int
 guestfs_available (guestfs_h *g,
                    char *const *groups);
</pre>
<p>This command is used to check the availability of some groups of functionality in the appliance, which not all builds of the libguestfs appliance will be able to provide.</p>
<p>The libguestfs groups, and the functions that those groups correspond to, are listed in &quot;AVAILABILITY&quot;. You can also fetch this list at runtime by calling &quot;guestfs_available_all_groups&quot;.</p>
<p>The argument &quot;groups&quot; is a list of group names, eg: &quot;[&quot;inotify&quot;, &quot;augeas&quot;]&quot; would check for the availability of the Linux inotify functions and Augeas (configuration file editing) functions.</p>
<p>The command returns no error if <i>all</i> requested groups are available.</p>
<p>It fails with an error if one or more of the requested groups is unavailable in the appliance.</p>
<p>If an unknown group name is included in the list of groups then an error is always returned.</p>
<p><i>Notes:</i></p>
<ul> <li>&quot;guestfs_feature_available&quot; is the same as this call, but with a slightly simpler to use API: that call returns a boolean true/false instead of throwing an error.</li> <li>You must call &quot;guestfs_launch&quot; before calling this function. <p>The reason is because we don't know what groups are supported by the appliance/daemon until it is running and can be queried.</p> </li> <li>If a group of functions is available, this does not necessarily mean that they will work. You still have to check for errors when calling individual API functions even if they are available.</li> <li>It is usually the job of distro packagers to build complete functionality into the libguestfs appliance. Upstream libguestfs, if built from source with all requirements satisfied, will support everything.</li> <li>This call was added in version 1.0.80. In previous versions of libguestfs all you could do would be to speculatively execute a command to find out if the daemon implemented it. See also &quot;guestfs_version&quot;.</li>
</ul>
<p>See also &quot;guestfs_filesystem_available&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.80)</p> <h3>guestfs_available_all_groups</h3>
<pre> char **
 guestfs_available_all_groups (guestfs_h *g);
</pre>
<p>This command returns a list of all optional groups that this daemon knows about. Note this returns both supported and unsupported groups. To find out which ones the daemon can actually support you have to call &quot;guestfs_available&quot; / &quot;guestfs_feature_available&quot; on each member of the returned list.</p>
<p>See also &quot;guestfs_available&quot;, &quot;guestfs_feature_available&quot; and &quot;AVAILABILITY&quot;.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.3.15)</p> <h3>guestfs_base64_in</h3>
<pre> int
 guestfs_base64_in (guestfs_h *g,
                    const char *base64file,
                    const char *filename);
</pre>
<p>This command uploads base64-encoded data from &quot;base64file&quot; to <i>filename</i>.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.3.5)</p> <h3>guestfs_base64_out</h3>
<pre> int
 guestfs_base64_out (guestfs_h *g,
                     const char *filename,
                     const char *base64file);
</pre>
<p>This command downloads the contents of <i>filename</i>, writing it out to local file &quot;base64file&quot; encoded as base64.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.3.5)</p> <h3>guestfs_blkdiscard</h3>
<pre> int
 guestfs_blkdiscard (guestfs_h *g,
                     const char *device);
</pre>
<p>This discards all blocks on the block device &quot;device&quot;, giving the free space back to the host.</p>
<p>This operation requires support in libguestfs, the host filesystem, qemu and the host kernel. If this support isn't present it may give an error or even appear to run but do nothing. You must also set the &quot;discard&quot; attribute on the underlying drive (see &quot;guestfs_add_drive_opts&quot;).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;blkdiscard&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.25.44)</p> <h3>guestfs_blkdiscardzeroes</h3>
<pre> int
 guestfs_blkdiscardzeroes (guestfs_h *g,
                           const char *device);
</pre>
<p>This call returns true if blocks on &quot;device&quot; that have been discarded by a call to &quot;guestfs_blkdiscard&quot; are returned as blocks of zero bytes when read the next time.</p>
<p>If it returns false, then it may be that discarded blocks are read as stale or random data.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>This function depends on the feature &quot;blkdiscardzeroes&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.25.44)</p> <h3>guestfs_blkid</h3>
<pre> char **
 guestfs_blkid (guestfs_h *g,
                const char *device);
</pre>
<p>This command returns block device attributes for &quot;device&quot;. The following fields are usually present in the returned hash. Other fields may also be present.</p>
<dl> 
<dt>&quot;UUID&quot;</dt> 
<dd>The uuid of this device.</dd> 
<dt>&quot;LABEL&quot;</dt> 
<dd>The label of this device.</dd> 
<dt>&quot;VERSION&quot;</dt> 
<dd>The version of blkid command.</dd> 
<dt>&quot;TYPE&quot;</dt> 
<dd>The filesystem type or RAID of this device.</dd> 
<dt>&quot;USAGE&quot;</dt> 
<dd>The usage of this device, for example &quot;filesystem&quot; or &quot;raid&quot;.</dd>
</dl>
<p>This function returns a NULL-terminated array of strings, or NULL if there was an error. The array of strings will always have length &quot;2n+1&quot;, where &quot;n&quot; keys and values alternate, followed by the trailing NULL entry. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.15.9)</p> <h3>guestfs_blockdev_flushbufs</h3>
<pre> int
 guestfs_blockdev_flushbufs (guestfs_h *g,
                             const char *device);
</pre>
<p>This tells the kernel to flush internal buffers associated with &quot;device&quot;.</p>
<p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.9.3)</p> <h3>guestfs_blockdev_getbsz</h3>
<pre> int
 guestfs_blockdev_getbsz (guestfs_h *g,
                          const char *device);
</pre>
<p>This returns the block size of a device.</p>
<p>Note: this is different from both <i>size in blocks</i> and <i>filesystem block size</i>. Also this setting is not really used by anything. You should probably not use it for anything. Filesystems have their own idea about what block size to choose.</p>
<p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.9.3)</p> <h3>guestfs_blockdev_getro</h3>
<pre> int
 guestfs_blockdev_getro (guestfs_h *g,
                         const char *device);
</pre>
<p>Returns a boolean indicating if the block device is read-only (true if read-only, false if not).</p>
<p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.9.3)</p> <h3>guestfs_blockdev_getsize64</h3>
<pre> int64_t
 guestfs_blockdev_getsize64 (guestfs_h *g,
                             const char *device);
</pre>
<p>This returns the size of the device in bytes.</p>
<p>See also &quot;guestfs_blockdev_getsz&quot;.</p>
<p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.9.3)</p> <h3>guestfs_blockdev_getss</h3>
<pre> int
 guestfs_blockdev_getss (guestfs_h *g,
                         const char *device);
</pre>
<p>This returns the size of sectors on a block device. Usually 512, but can be larger for modern devices.</p>
<p>(Note, this is not the size in sectors, use &quot;guestfs_blockdev_getsz&quot; for that).</p>
<p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.9.3)</p> <h3>guestfs_blockdev_getsz</h3>
<pre> int64_t
 guestfs_blockdev_getsz (guestfs_h *g,
                         const char *device);
</pre>
<p>This returns the size of the device in units of 512-byte sectors (even if the sectorsize isn't 512 bytes ... weird).</p>
<p>See also &quot;guestfs_blockdev_getss&quot; for the real sector size of the device, and &quot;guestfs_blockdev_getsize64&quot; for the more useful <i>size in bytes</i>.</p>
<p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.9.3)</p> <h3>guestfs_blockdev_rereadpt</h3>
<pre> int
 guestfs_blockdev_rereadpt (guestfs_h *g,
                            const char *device);
</pre>
<p>Reread the partition table on &quot;device&quot;.</p>
<p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.9.3)</p> <h3>guestfs_blockdev_setbsz</h3>
<pre> int
 guestfs_blockdev_setbsz (guestfs_h *g,
                          const char *device,
                          int blocksize);
</pre>
<p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This call does nothing and has never done anything because of a bug in blockdev. <b>Do not use it.</b></p>
<p>If you need to set the filesystem block size, use the &quot;blocksize&quot; option of &quot;guestfs_mkfs&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.9.3)</p> <h3>guestfs_blockdev_setra</h3>
<pre> int
 guestfs_blockdev_setra (guestfs_h *g,
                         const char *device,
                         int sectors);
</pre>
<p>Set readahead (in 512-byte sectors) for the device.</p>
<p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.29.10)</p> <h3>guestfs_blockdev_setro</h3>
<pre> int
 guestfs_blockdev_setro (guestfs_h *g,
                         const char *device);
</pre>
<p>Sets the block device named &quot;device&quot; to read-only.</p>
<p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.9.3)</p> <h3>guestfs_blockdev_setrw</h3>
<pre> int
 guestfs_blockdev_setrw (guestfs_h *g,
                         const char *device);
</pre>
<p>Sets the block device named &quot;device&quot; to read-write.</p>
<p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.9.3)</p> <h3>guestfs_btrfs_balance_cancel</h3>
<pre> int
 guestfs_btrfs_balance_cancel (guestfs_h *g,
                               const char *path);
</pre>
<p>Cancel a running balance on a btrfs filesystem.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.22)</p> <h3>guestfs_btrfs_balance_pause</h3>
<pre> int
 guestfs_btrfs_balance_pause (guestfs_h *g,
                              const char *path);
</pre>
<p>Pause a running balance on a btrfs filesystem.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.22)</p> <h3>guestfs_btrfs_balance_resume</h3>
<pre> int
 guestfs_btrfs_balance_resume (guestfs_h *g,
                               const char *path);
</pre>
<p>Resume a paused balance on a btrfs filesystem.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.22)</p> <h3>guestfs_btrfs_balance_status</h3>
<pre> struct guestfs_btrfsbalance *
 guestfs_btrfs_balance_status (guestfs_h *g,
                               const char *path);
</pre>
<p>Show the status of a running or paused balance on a btrfs filesystem.</p>
<p>This function returns a &quot;struct guestfs_btrfsbalance *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_btrfsbalance&quot;</i><i> after use</i>.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.26)</p> <h3>guestfs_btrfs_device_add</h3>
<pre> int
 guestfs_btrfs_device_add (guestfs_h *g,
                           char *const *devices,
                           const char *fs);
</pre>
<p>Add the list of device(s) in &quot;devices&quot; to the btrfs filesystem mounted at &quot;fs&quot;. If &quot;devices&quot; is an empty list, this does nothing.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.17.35)</p> <h3>guestfs_btrfs_device_delete</h3>
<pre> int
 guestfs_btrfs_device_delete (guestfs_h *g,
                              char *const *devices,
                              const char *fs);
</pre>
<p>Remove the &quot;devices&quot; from the btrfs filesystem mounted at &quot;fs&quot;. If &quot;devices&quot; is an empty list, this does nothing.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.17.35)</p> <h3>guestfs_btrfs_filesystem_balance</h3>
<pre> int
 guestfs_btrfs_filesystem_balance (guestfs_h *g,
                                   const char *fs);
</pre>
<p>Balance the chunks in the btrfs filesystem mounted at &quot;fs&quot; across the underlying devices.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.17.35)</p> <h3>guestfs_btrfs_filesystem_defragment</h3>
<pre> int
 guestfs_btrfs_filesystem_defragment (guestfs_h *g,
                                      const char *path,
                                      ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_BTRFS_FILESYSTEM_DEFRAGMENT_FLUSH, int flush,
 GUESTFS_BTRFS_FILESYSTEM_DEFRAGMENT_COMPRESS, const char *compress,
</pre>
<p>Defragment a file or directory on a btrfs filesystem. compress is one of zlib or lzo.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.22)</p> <h3>guestfs_btrfs_filesystem_defragment_va</h3>
<pre> int
 guestfs_btrfs_filesystem_defragment_va (guestfs_h *g,
                                         const char *path,
                                         va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_btrfs_filesystem_defragment&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_btrfs_filesystem_defragment_argv</h3>
<pre> int
 guestfs_btrfs_filesystem_defragment_argv (guestfs_h *g,
                                           const char *path,
                                           const struct guestfs_btrfs_filesystem_defragment_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_btrfs_filesystem_defragment&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_btrfs_filesystem_resize</h3>
<pre> int
 guestfs_btrfs_filesystem_resize (guestfs_h *g,
                                  const char *mountpoint,
                                  ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_BTRFS_FILESYSTEM_RESIZE_SIZE, int64_t size,
</pre>
<p>This command resizes a btrfs filesystem.</p>
<p>Note that unlike other resize calls, the filesystem has to be mounted and the parameter is the mountpoint not the device (this is a requirement of btrfs itself).</p>
<p>The optional parameters are:</p>
<dl> 
<dt>&quot;size&quot;</dt> 
<dd>The new size (in bytes) of the filesystem. If omitted, the filesystem is resized to the maximum size.</dd>
</dl>
<p>See also <b><a href="/docs/linux/man/8-btrfs/">btrfs</a></b>(8).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.11.17)</p> <h3>guestfs_btrfs_filesystem_resize_va</h3>
<pre> int
 guestfs_btrfs_filesystem_resize_va (guestfs_h *g,
                                     const char *mountpoint,
                                     va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_btrfs_filesystem_resize&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_btrfs_filesystem_resize_argv</h3>
<pre> int
 guestfs_btrfs_filesystem_resize_argv (guestfs_h *g,
                                       const char *mountpoint,
                                       const struct guestfs_btrfs_filesystem_resize_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_btrfs_filesystem_resize&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_btrfs_filesystem_show</h3>
<pre> char **
 guestfs_btrfs_filesystem_show (guestfs_h *g,
                                const char *device);
</pre>
<p>Show all the devices where the filesystems in &quot;device&quot; is spanned over.</p>
<p>If not all the devices for the filesystems are present, then this function fails and the &quot;errno&quot; is set to &quot;ENODEV&quot;.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.33.29)</p> <h3>guestfs_btrfs_filesystem_sync</h3>
<pre> int
 guestfs_btrfs_filesystem_sync (guestfs_h *g,
                                const char *fs);
</pre>
<p>Force sync on the btrfs filesystem mounted at &quot;fs&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.17.35)</p> <h3>guestfs_btrfs_fsck</h3>
<pre> int
 guestfs_btrfs_fsck (guestfs_h *g,
                     const char *device,
                     ...);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_btrfs_scrub_full&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_BTRFS_FSCK_SUPERBLOCK, int64_t superblock,
 GUESTFS_BTRFS_FSCK_REPAIR, int repair,
</pre>
<p>Used to check a btrfs filesystem, &quot;device&quot; is the device file where the filesystem is stored.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.17.43)</p> <h3>guestfs_btrfs_fsck_va</h3>
<pre> int
 guestfs_btrfs_fsck_va (guestfs_h *g,
                        const char *device,
                        va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_btrfs_fsck&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_btrfs_fsck_argv</h3>
<pre> int
 guestfs_btrfs_fsck_argv (guestfs_h *g,
                          const char *device,
                          const struct guestfs_btrfs_fsck_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_btrfs_fsck&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_btrfs_image</h3>
<pre> int
 guestfs_btrfs_image (guestfs_h *g,
                      char *const *source,
                      const char *image,
                      ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_BTRFS_IMAGE_COMPRESSLEVEL, int compresslevel,
</pre>
<p>This is used to create an image of a btrfs filesystem. All data will be zeroed, but metadata and the like is preserved.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.32)</p> <h3>guestfs_btrfs_image_va</h3>
<pre> int
 guestfs_btrfs_image_va (guestfs_h *g,
                         char *const *source,
                         const char *image,
                         va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_btrfs_image&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_btrfs_image_argv</h3>
<pre> int
 guestfs_btrfs_image_argv (guestfs_h *g,
                           char *const *source,
                           const char *image,
                           const struct guestfs_btrfs_image_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_btrfs_image&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_btrfs_qgroup_assign</h3>
<pre> int
 guestfs_btrfs_qgroup_assign (guestfs_h *g,
                              const char *src,
                              const char *dst,
                              const char *path);
</pre>
<p>Add qgroup &quot;src&quot; to parent qgroup &quot;dst&quot;. This command can group several qgroups into a parent qgroup to share common limit.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.17)</p> <h3>guestfs_btrfs_qgroup_create</h3>
<pre> int
 guestfs_btrfs_qgroup_create (guestfs_h *g,
                              const char *qgroupid,
                              const char *subvolume);
</pre>
<p>Create a quota group (qgroup) for subvolume at &quot;subvolume&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.17)</p> <h3>guestfs_btrfs_qgroup_destroy</h3>
<pre> int
 guestfs_btrfs_qgroup_destroy (guestfs_h *g,
                               const char *qgroupid,
                               const char *subvolume);
</pre>
<p>Destroy a quota group.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.17)</p> <h3>guestfs_btrfs_qgroup_limit</h3>
<pre> int
 guestfs_btrfs_qgroup_limit (guestfs_h *g,
                             const char *subvolume,
                             int64_t size);
</pre>
<p>Limit the size of the subvolume with path &quot;subvolume&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.17)</p> <h3>guestfs_btrfs_qgroup_remove</h3>
<pre> int
 guestfs_btrfs_qgroup_remove (guestfs_h *g,
                              const char *src,
                              const char *dst,
                              const char *path);
</pre>
<p>Remove qgroup &quot;src&quot; from the parent qgroup &quot;dst&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.17)</p> <h3>guestfs_btrfs_qgroup_show</h3>
<pre> struct guestfs_btrfsqgroup_list *
 guestfs_btrfs_qgroup_show (guestfs_h *g,
                            const char *path);
</pre>
<p>Show all subvolume quota groups in a btrfs filesystem, including their usages.</p>
<p>This function returns a &quot;struct guestfs_btrfsqgroup_list *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_btrfsqgroup_list&quot;</i><i> after use</i>.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.17)</p> <h3>guestfs_btrfs_quota_enable</h3>
<pre> int
 guestfs_btrfs_quota_enable (guestfs_h *g,
                             const char *fs,
                             int enable);
</pre>
<p>Enable or disable subvolume quota support for filesystem which contains &quot;path&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.17)</p> <h3>guestfs_btrfs_quota_rescan</h3>
<pre> int
 guestfs_btrfs_quota_rescan (guestfs_h *g,
                             const char *fs);
</pre>
<p>Trash all qgroup numbers and scan the metadata again with the current config.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.17)</p> <h3>guestfs_btrfs_replace</h3>
<pre> int
 guestfs_btrfs_replace (guestfs_h *g,
                        const char *srcdev,
                        const char *targetdev,
                        const char *mntpoint);
</pre>
<p>Replace device of a btrfs filesystem. On a live filesystem, duplicate the data to the target device which is currently stored on the source device. After completion of the operation, the source device is wiped out and removed from the filesystem.</p>
<p>The &quot;targetdev&quot; needs to be same size or larger than the &quot;srcdev&quot;. Devices which are currently mounted are never allowed to be used as the &quot;targetdev&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.48)</p> <h3>guestfs_btrfs_rescue_chunk_recover</h3>
<pre> int
 guestfs_btrfs_rescue_chunk_recover (guestfs_h *g,
                                     const char *device);
</pre>
<p>Recover the chunk tree of btrfs filesystem by scanning the devices one by one.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.22)</p> <h3>guestfs_btrfs_rescue_super_recover</h3>
<pre> int
 guestfs_btrfs_rescue_super_recover (guestfs_h *g,
                                     const char *device);
</pre>
<p>Recover bad superblocks from good copies.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.22)</p> <h3>guestfs_btrfs_scrub_cancel</h3>
<pre> int
 guestfs_btrfs_scrub_cancel (guestfs_h *g,
                             const char *path);
</pre>
<p>Cancel a running scrub on a btrfs filesystem.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.22)</p> <h3>guestfs_btrfs_scrub_full</h3>
<pre> int
 guestfs_btrfs_scrub_full (guestfs_h *g,
                           const char *path,
                           ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_BTRFS_SCRUB_FULL_READONLY, int readonly,
</pre>
<p>Run a full scrub on a btrfs filesystem and wait for it to finish. If the filesystem has errors this will return an error.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.55.12)</p> <h3>guestfs_btrfs_scrub_full_va</h3>
<pre> int
 guestfs_btrfs_scrub_full_va (guestfs_h *g,
                              const char *path,
                              va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_btrfs_scrub_full&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_btrfs_scrub_full_argv</h3>
<pre> int
 guestfs_btrfs_scrub_full_argv (guestfs_h *g,
                                const char *path,
                                const struct guestfs_btrfs_scrub_full_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_btrfs_scrub_full&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_btrfs_scrub_resume</h3>
<pre> int
 guestfs_btrfs_scrub_resume (guestfs_h *g,
                             const char *path);
</pre>
<p>Resume a previously canceled or interrupted scrub on a btrfs filesystem.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.22)</p> <h3>guestfs_btrfs_scrub_start</h3>
<pre> int
 guestfs_btrfs_scrub_start (guestfs_h *g,
                            const char *path);
</pre>
<p>Reads all the data and metadata on the filesystem, and uses checksums and the duplicate copies from RAID storage to identify and repair any corrupt data.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.22)</p> <h3>guestfs_btrfs_scrub_status</h3>
<pre> struct guestfs_btrfsscrub *
 guestfs_btrfs_scrub_status (guestfs_h *g,
                             const char *path);
</pre>
<p>Show status of running or finished scrub on a btrfs filesystem.</p>
<p>This function returns a &quot;struct guestfs_btrfsscrub *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_btrfsscrub&quot;</i><i> after use</i>.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.26)</p> <h3>guestfs_btrfs_set_seeding</h3>
<pre> int
 guestfs_btrfs_set_seeding (guestfs_h *g,
                            const char *device,
                            int seeding);
</pre>
<p>Enable or disable the seeding feature of a device that contains a btrfs filesystem.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.17.43)</p> <h3>guestfs_btrfs_subvolume_create</h3>
<pre> int
 guestfs_btrfs_subvolume_create (guestfs_h *g,
                                 const char *dest);
</pre>
<p>This function is provided for backwards compatibility with earlier versions of libguestfs. It simply calls &quot;guestfs_btrfs_subvolume_create_opts&quot; with no optional arguments.</p>
<p>(Added in 1.17.35)</p> <h3>guestfs_btrfs_subvolume_create_opts</h3>
<pre> int
 guestfs_btrfs_subvolume_create_opts (guestfs_h *g,
                                      const char *dest,
                                      ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_BTRFS_SUBVOLUME_CREATE_OPTS_QGROUPID, const char *qgroupid,
</pre>
<p>Create a btrfs subvolume. The &quot;dest&quot; argument is the destination directory and the name of the subvolume, in the form <i>/path/to/dest/name</i>. The optional parameter &quot;qgroupid&quot; represents the qgroup which the newly created subvolume will be added to.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.17.35)</p> <h3>guestfs_btrfs_subvolume_create_opts_va</h3>
<pre> int
 guestfs_btrfs_subvolume_create_opts_va (guestfs_h *g,
                                         const char *dest,
                                         va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_btrfs_subvolume_create_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_btrfs_subvolume_create_opts_argv</h3>
<pre> int
 guestfs_btrfs_subvolume_create_opts_argv (guestfs_h *g,
                                           const char *dest,
                                           const struct guestfs_btrfs_subvolume_create_opts_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_btrfs_subvolume_create_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_btrfs_subvolume_delete</h3>
<pre> int
 guestfs_btrfs_subvolume_delete (guestfs_h *g,
                                 const char *subvolume);
</pre>
<p>Delete the named btrfs subvolume or snapshot.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.17.35)</p> <h3>guestfs_btrfs_subvolume_get_default</h3>
<pre> int64_t
 guestfs_btrfs_subvolume_get_default (guestfs_h *g,
                                      const char *fs);
</pre>
<p>Get the default subvolume or snapshot of a filesystem mounted at &quot;mountpoint&quot;.</p>
<p>On error this function returns -1.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.17)</p> <h3>guestfs_btrfs_subvolume_list</h3>
<pre> struct guestfs_btrfssubvolume_list *
 guestfs_btrfs_subvolume_list (guestfs_h *g,
                               const char *fs);
</pre>
<p>List the btrfs snapshots and subvolumes of the btrfs filesystem which is mounted at &quot;fs&quot;.</p>
<p>This function returns a &quot;struct guestfs_btrfssubvolume_list *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_btrfssubvolume_list&quot;</i><i> after use</i>.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.17.35)</p> <h3>guestfs_btrfs_subvolume_set_default</h3>
<pre> int
 guestfs_btrfs_subvolume_set_default (guestfs_h *g,
                                      int64_t id,
                                      const char *fs);
</pre>
<p>Set the subvolume of the btrfs filesystem &quot;fs&quot; which will be mounted by default. See &quot;guestfs_btrfs_subvolume_list&quot; to get a list of subvolumes.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.17.35)</p> <h3>guestfs_btrfs_subvolume_show</h3>
<pre> char **
 guestfs_btrfs_subvolume_show (guestfs_h *g,
                               const char *subvolume);
</pre>
<p>Return detailed information of the subvolume.</p>
<p>This function returns a NULL-terminated array of strings, or NULL if there was an error. The array of strings will always have length &quot;2n+1&quot;, where &quot;n&quot; keys and values alternate, followed by the trailing NULL entry. <i>The caller must free the strings and the array after use</i>.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.17)</p> <h3>guestfs_btrfs_subvolume_snapshot</h3>
<pre> int
 guestfs_btrfs_subvolume_snapshot (guestfs_h *g,
                                   const char *source,
                                   const char *dest);
</pre>
<p>This function is provided for backwards compatibility with earlier versions of libguestfs. It simply calls &quot;guestfs_btrfs_subvolume_snapshot_opts&quot; with no optional arguments.</p>
<p>(Added in 1.17.35)</p> <h3>guestfs_btrfs_subvolume_snapshot_opts</h3>
<pre> int
 guestfs_btrfs_subvolume_snapshot_opts (guestfs_h *g,
                                        const char *source,
                                        const char *dest,
                                        ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_BTRFS_SUBVOLUME_SNAPSHOT_OPTS_RO, int ro,
 GUESTFS_BTRFS_SUBVOLUME_SNAPSHOT_OPTS_QGROUPID, const char *qgroupid,
</pre>
<p>Create a snapshot of the btrfs subvolume &quot;source&quot;. The &quot;dest&quot; argument is the destination directory and the name of the snapshot, in the form <i>/path/to/dest/name</i>. By default the newly created snapshot is writable, if the value of optional parameter &quot;ro&quot; is true, then a readonly snapshot is created. The optional parameter &quot;qgroupid&quot; represents the qgroup which the newly created snapshot will be added to.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.17.35)</p> <h3>guestfs_btrfs_subvolume_snapshot_opts_va</h3>
<pre> int
 guestfs_btrfs_subvolume_snapshot_opts_va (guestfs_h *g,
                                           const char *source,
                                           const char *dest,
                                           va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_btrfs_subvolume_snapshot_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_btrfs_subvolume_snapshot_opts_argv</h3>
<pre> int
 guestfs_btrfs_subvolume_snapshot_opts_argv (guestfs_h *g,
                                             const char *source,
                                             const char *dest,
                                             const struct guestfs_btrfs_subvolume_snapshot_opts_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_btrfs_subvolume_snapshot_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_btrfstune_enable_extended_inode_refs</h3>
<pre> int
 guestfs_btrfstune_enable_extended_inode_refs (guestfs_h *g,
                                               const char *device);
</pre>
<p>This will Enable extended inode refs.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.29)</p> <h3>guestfs_btrfstune_enable_skinny_metadata_extent_refs</h3>
<pre> int
 guestfs_btrfstune_enable_skinny_metadata_extent_refs (guestfs_h *g,
                                                       const char *device);
</pre>
<p>This enable skinny metadata extent refs.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.29)</p> <h3>guestfs_btrfstune_seeding</h3>
<pre> int
 guestfs_btrfstune_seeding (guestfs_h *g,
                            const char *device,
                            int seeding);
</pre>
<p>Enable seeding of a btrfs device, this will force a fs readonly so that you can use it to build other filesystems.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.29.29)</p> <h3>guestfs_c_pointer</h3>
<pre> int64_t
 guestfs_c_pointer (guestfs_h *g);
</pre>
<p>In non-C language bindings, this allows you to retrieve the underlying C pointer to the handle (ie. &quot;guestfs_h *&quot;). The purpose of this is to allow other libraries to interwork with libguestfs.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.29.17)</p> <h3>guestfs_canonical_device_name</h3>
<pre> char *
 guestfs_canonical_device_name (guestfs_h *g,
                                const char *device);
</pre>
<p>This utility function is useful when displaying device names to the user. It takes a number of irregular device names and returns them in a consistent format:</p>
<dl> 
<dt><i>/dev/hdX</i></dt> 
 
<dt><i>/dev/vdX</i></dt> 
<dd>These are returned as <i>/dev/sdX</i>. Note this works for device names and partition names. This is approximately the reverse of the algorithm described in &quot;BLOCK DEVICE NAMING&quot;.</dd> 
<dt><i>/dev/mapper/VG-LV</i></dt> 
 
<dt><i>/dev/dm-N</i></dt> 
<dd>Converted to <i>/dev/VG/LV</i> form using &quot;guestfs_lvm_canonical_lv_name&quot;.</dd>
</dl>
<p>Other strings are returned unmodified.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.19.7)</p> <h3>guestfs_cap_get_file</h3>
<pre> char *
 guestfs_cap_get_file (guestfs_h *g,
                       const char *path);
</pre>
<p>This function returns the Linux capabilities attached to &quot;path&quot;. The capabilities set is returned in text form (see <b><a href="/docs/linux/man/3-cap_to_text/">cap_to_text</a></b>(3)).</p>
<p>If no capabilities are attached to a file, an empty string is returned.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>This function depends on the feature &quot;linuxcaps&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.63)</p> <h3>guestfs_cap_set_file</h3>
<pre> int
 guestfs_cap_set_file (guestfs_h *g,
                       const char *path,
                       const char *cap);
</pre>
<p>This function sets the Linux capabilities attached to &quot;path&quot;. The capabilities set &quot;cap&quot; should be passed in text form (see <b><a href="/docs/linux/man/3-cap_from_text/">cap_from_text</a></b>(3)).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;linuxcaps&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.63)</p> <h3>guestfs_case_sensitive_path</h3>
<pre> char *
 guestfs_case_sensitive_path (guestfs_h *g,
                              const char *path);
</pre>
<p>This can be used to resolve case insensitive paths on a filesystem which is case sensitive. The use case is to resolve paths which you have read from Windows configuration files or the Windows Registry, to the true path.</p>
<p>The command handles a peculiarity of the Linux ntfs-3g filesystem driver (and probably others), which is that although the underlying filesystem is case-insensitive, the driver exports the filesystem to Linux as case-sensitive.</p>
<p>One consequence of this is that special directories such as <i>C:\windows</i> may appear as <i>/WINDOWS</i> or <i>/windows</i> (or other things) depending on the precise details of how they were created. In Windows itself this would not be a problem.</p>
<p>Bug or feature? You decide. See the relevant entry in the ntfs-3g FAQ: https://github.com/tuxera/ntfs-3g/wiki/NTFS-3G-FAQ</p>
<p>&quot;guestfs_case_sensitive_path&quot; attempts to resolve the true case of each element in the path. It will return a resolved path if either the full path or its parent directory exists. If the parent directory exists but the full path does not, the case of the parent directory will be correctly resolved, and the remainder appended unmodified. For example, if the file &quot;/Windows/System32/netkvm.sys&quot; exists:</p>
<dl> 
<dt>&quot;guestfs_case_sensitive_path&quot; (&quot;/windows/system32/netkvm.sys&quot;)</dt> 
<dd>&quot;Windows/System32/netkvm.sys&quot;</dd> 
<dt>&quot;guestfs_case_sensitive_path&quot; (&quot;/windows/system32/NoSuchFile&quot;)</dt> 
<dd>&quot;Windows/System32/NoSuchFile&quot;</dd> 
<dt>&quot;guestfs_case_sensitive_path&quot; (&quot;/windows/system33/netkvm.sys&quot;)</dt> 
<dd><i>ERROR</i></dd>
</dl>
<p><i>Note</i>: Because of the above behaviour, &quot;guestfs_case_sensitive_path&quot; cannot be used to check for the existence of a file.</p>
<p><i>Note</i>: This function does not handle drive names, backslashes etc.</p>
<p>See also &quot;guestfs_realpath&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.0.75)</p> <h3>guestfs_cat</h3>
<pre> char *
 guestfs_cat (guestfs_h *g,
              const char *path);
</pre>
<p>Return the contents of the file named &quot;path&quot;.</p>
<p>Because, in C, this function returns a &quot;char *&quot;, there is no way to differentiate between a &quot;\0&quot; character in a file and end of string. To handle binary files, use the &quot;guestfs_read_file&quot; or &quot;guestfs_download&quot; functions.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 0.4)</p> <h3>guestfs_checksum</h3>
<pre> char *
 guestfs_checksum (guestfs_h *g,
                   const char *csumtype,
                   const char *path);
</pre>
<p>This call computes the MD5, SHAx or CRC checksum of the file named &quot;path&quot;.</p>
<p>The type of checksum to compute is given by the &quot;csumtype&quot; parameter which must have one of the following values:</p>
<dl> 
<dt>&quot;crc&quot;</dt> 
<dd>Compute the cyclic redundancy check (CRC) specified by POSIX for the &quot;cksum&quot; command.</dd> 
<dt>&quot;gost&quot;</dt> 
 
<dt>&quot;gost12&quot;</dt> 
<dd>Compute the checksum using GOST R34.11-94 or GOST R34.11-2012 message digest.</dd> 
<dt>&quot;md5&quot;</dt> 
<dd>Compute the MD5 hash (using the <b><a href="/docs/linux/man/1-md5sum/">md5sum</a></b>(1) program).</dd> 
<dt>&quot;sha1&quot;</dt> 
<dd>Compute the SHA1 hash (using the <b><a href="/docs/linux/man/1-sha1sum/">sha1sum</a></b>(1) program).</dd> 
<dt>&quot;sha224&quot;</dt> 
<dd>Compute the SHA224 hash (using the <b><a href="/docs/linux/man/1-sha224sum/">sha224sum</a></b>(1) program).</dd> 
<dt>&quot;sha256&quot;</dt> 
<dd>Compute the SHA256 hash (using the <b><a href="/docs/linux/man/1-sha256sum/">sha256sum</a></b>(1) program).</dd> 
<dt>&quot;sha384&quot;</dt> 
<dd>Compute the SHA384 hash (using the <b><a href="/docs/linux/man/1-sha384sum/">sha384sum</a></b>(1) program).</dd> 
<dt>&quot;sha512&quot;</dt> 
<dd>Compute the SHA512 hash (using the <b><a href="/docs/linux/man/1-sha512sum/">sha512sum</a></b>(1) program).</dd>
</dl>
<p>The checksum is returned as a printable string.</p>
<p>To get the checksum for a device, use &quot;guestfs_checksum_device&quot;.</p>
<p>To get the checksums for many files, use &quot;guestfs_checksums_out&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.0.2)</p> <h3>guestfs_checksum_device</h3>
<pre> char *
 guestfs_checksum_device (guestfs_h *g,
                          const char *csumtype,
                          const char *device);
</pre>
<p>This call computes the MD5, SHAx or CRC checksum of the contents of the device named &quot;device&quot;. For the types of checksums supported see the &quot;guestfs_checksum&quot; command.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.3.2)</p> <h3>guestfs_checksums_out</h3>
<pre> int
 guestfs_checksums_out (guestfs_h *g,
                        const char *csumtype,
                        const char *directory,
                        const char *sumsfile);
</pre>
<p>This command computes the checksums of all regular files in <i>directory</i> and then emits a list of those checksums to the local output file &quot;sumsfile&quot;.</p>
<p>This can be used for verifying the integrity of a virtual machine. However to be properly secure you should pay attention to the output of the checksum command (it uses the ones from GNU coreutils). In particular when the filename is not printable, coreutils uses a special backslash syntax. For more information, see the GNU coreutils info file.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.3.7)</p> <h3>guestfs_chmod</h3>
<pre> int
 guestfs_chmod (guestfs_h *g,
                int mode,
                const char *path);
</pre>
<p>Change the mode (permissions) of &quot;path&quot; to &quot;mode&quot;. Only numeric modes are supported.</p>
<p><i>Note</i>: When using this command from guestfish, &quot;mode&quot; by default would be decimal, unless you prefix it with 0 to get octal, ie. use 0700 not 700.</p>
<p>The mode actually set is affected by the umask.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.8)</p> <h3>guestfs_chown</h3>
<pre> int
 guestfs_chown (guestfs_h *g,
                int owner,
                int group,
                const char *path);
</pre>
<p>Change the file owner to &quot;owner&quot; and group to &quot;group&quot;.</p>
<p>Only numeric uid and gid are supported. If you want to use names, you will need to locate and parse the password file yourself (Augeas support makes this relatively easy).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.8)</p> <h3>guestfs_clear_backend_setting</h3>
<pre> int
 guestfs_clear_backend_setting (guestfs_h *g,
                                const char *name);
</pre>
<p>If there is a backend setting string matching &quot;name&quot; or beginning with &quot;name=&quot;, then that string is removed from the backend settings.</p>
<p>This call returns the number of strings which were removed (which may be 0, 1 or greater than 1).</p>
<p>See &quot;BACKEND&quot;, &quot;BACKEND SETTINGS&quot;.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.27.2)</p> <h3>guestfs_clevis_luks_unlock</h3>
<pre> int
 guestfs_clevis_luks_unlock (guestfs_h *g,
                             const char *device,
                             const char *mapname);
</pre>
<p>This command opens a block device that has been encrypted according to the Linux Unified Key Setup (LUKS) standard, using network-bound disk encryption (NBDE).</p>
<p>&quot;device&quot; is the encrypted block device.</p>
<p>The appliance will connect to the Tang servers noted in the tree of Clevis pins that is bound to a keyslot of the LUKS header. The Clevis pin tree may comprise &quot;sss&quot; (redundancy) pins as internal nodes (optionally), and &quot;tang&quot; pins as leaves. &quot;tpm2&quot; pins are not supported. The appliance unlocks the encrypted block device by combining responses from the Tang servers with metadata from the LUKS header; there is no &quot;key&quot; parameter.</p>
<p>This command will fail if networking has not been enabled for the appliance. Refer to &quot;guestfs_set_network&quot;.</p>
<p>The command creates a new block device called <i>/dev/mapper/mapname</i>. Reads and writes to this block device are decrypted from and encrypted to the underlying &quot;device&quot; respectively. Close the decrypted block device with &quot;guestfs_cryptsetup_close&quot;.</p>
<p>&quot;mapname&quot; cannot be &quot;control&quot; because that name is reserved by device-mapper.</p>
<p>If this block device contains LVM volume groups, then calling &quot;guestfs_lvm_scan&quot; with the &quot;activate&quot; parameter &quot;true&quot; will make them visible.</p>
<p>Use &quot;guestfs_list_dm_devices&quot; to list all device mapper devices.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;clevisluks&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.49.3)</p> <h3>guestfs_command</h3>
<pre> char *
 guestfs_command (guestfs_h *g,
                  char *const *arguments);
</pre>
<p>This call runs a command from the guest filesystem. The filesystem must be mounted, and must contain a compatible operating system (ie. something Linux, with the same or compatible processor architecture).</p>
<p>The single parameter is an argv-style list of arguments. The first element is the name of the program to run. Subsequent elements are parameters. The list must be non-empty (ie. must contain a program name). Note that the command runs directly, and is <i>not</i> invoked via the shell (see &quot;guestfs_sh&quot;).</p>
<p>The return value is anything printed to <i>stdout</i> by the command.</p>
<p>If the command returns a non-zero exit status, then this function returns an error message. The error message string is the content of <i>stderr</i> from the command.</p>
<p>The $PATH environment variable will contain at least <i>/usr/bin</i> and <i>/bin</i>. If you require a program from another location, you should provide the full path in the first parameter.</p>
<p>Shared libraries and data files required by the program must be available on filesystems which are mounted in the correct places. It is the caller’s responsibility to ensure all filesystems that are needed are mounted at the right locations.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.9.1)</p> <h3>guestfs_command_lines</h3>
<pre> char **
 guestfs_command_lines (guestfs_h *g,
                        char *const *arguments);
</pre>
<p>This is the same as &quot;guestfs_command&quot;, but splits the result into a list of lines.</p>
<p>See also: &quot;guestfs_sh_lines&quot;</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.9.1)</p> <h3>guestfs_command_out</h3>
<pre> int
 guestfs_command_out (guestfs_h *g,
                      char *const *arguments,
                      const char *output);
</pre>
<p>This is the same as &quot;guestfs_command&quot;, but streams the output back, handling the case where the output from the command is larger than the protocol limit.</p>
<p>See also: &quot;guestfs_sh_out&quot;</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>(Added in 1.55.6)</p> <h3>guestfs_compress_device_out</h3>
<pre> int
 guestfs_compress_device_out (guestfs_h *g,
                              const char *ctype,
                              const char *device,
                              const char *zdevice,
                              ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_COMPRESS_DEVICE_OUT_LEVEL, int level,
</pre>
<p>This command compresses &quot;device&quot; and writes it out to the local file &quot;zdevice&quot;.</p>
<p>The &quot;ctype&quot; and optional &quot;level&quot; parameters have the same meaning as in &quot;guestfs_compress_out&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.13.15)</p> <h3>guestfs_compress_device_out_va</h3>
<pre> int
 guestfs_compress_device_out_va (guestfs_h *g,
                                 const char *ctype,
                                 const char *device,
                                 const char *zdevice,
                                 va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_compress_device_out&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_compress_device_out_argv</h3>
<pre> int
 guestfs_compress_device_out_argv (guestfs_h *g,
                                   const char *ctype,
                                   const char *device,
                                   const char *zdevice,
                                   const struct guestfs_compress_device_out_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_compress_device_out&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_compress_out</h3>
<pre> int
 guestfs_compress_out (guestfs_h *g,
                       const char *ctype,
                       const char *file,
                       const char *zfile,
                       ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_COMPRESS_OUT_LEVEL, int level,
</pre>
<p>This command compresses <i>file</i> and writes it out to the local file <i>zfile</i>.</p>
<p>The compression program used is controlled by the &quot;ctype&quot; parameter. Currently this includes: &quot;compress&quot;, &quot;gzip&quot;, &quot;bzip2&quot;, &quot;xz&quot; or &quot;lzop&quot;. Some compression types may not be supported by particular builds of libguestfs, in which case you will get an error containing the substring &quot;not supported&quot;.</p>
<p>The optional &quot;level&quot; parameter controls compression level. The meaning and default for this parameter depends on the compression program being used.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.13.15)</p> <h3>guestfs_compress_out_va</h3>
<pre> int
 guestfs_compress_out_va (guestfs_h *g,
                          const char *ctype,
                          const char *file,
                          const char *zfile,
                          va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_compress_out&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_compress_out_argv</h3>
<pre> int
 guestfs_compress_out_argv (guestfs_h *g,
                            const char *ctype,
                            const char *file,
                            const char *zfile,
                            const struct guestfs_compress_out_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_compress_out&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_config</h3>
<pre> int
 guestfs_config (guestfs_h *g,
                 const char *hvparam,
                 const char *hvvalue);
</pre>
<p>This can be used to add arbitrary hypervisor parameters of the form <i>-param value</i>. Actually it’s not quite arbitrary - we prevent you from setting some parameters which would interfere with parameters that we use.</p>
<p>The first character of &quot;hvparam&quot; string must be a &quot;-&quot; (dash).</p>
<p>&quot;hvvalue&quot; can be NULL.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.3)</p> <h3>guestfs_copy_attributes</h3>
<pre> int
 guestfs_copy_attributes (guestfs_h *g,
                          const char *src,
                          const char *dest,
                          ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_COPY_ATTRIBUTES_ALL, int all,
 GUESTFS_COPY_ATTRIBUTES_MODE, int mode,
 GUESTFS_COPY_ATTRIBUTES_XATTRIBUTES, int xattributes,
 GUESTFS_COPY_ATTRIBUTES_OWNERSHIP, int ownership,
</pre>
<p>Copy the attributes of a path (which can be a file or a directory) to another path.</p>
<p>By default <b>no</b> attribute is copied, so make sure to specify any (or &quot;all&quot; to copy everything).</p>
<p>The optional arguments specify which attributes can be copied:</p>
<dl> 
<dt>&quot;mode&quot;</dt> 
<dd>Copy part of the file mode from &quot;source&quot; to &quot;destination&quot;. Only the UNIX permissions and the sticky/setuid/setgid bits can be copied.</dd> 
<dt>&quot;xattributes&quot;</dt> 
<dd>Copy the Linux extended attributes (xattrs) from &quot;source&quot; to &quot;destination&quot;. This flag does nothing if the <i>linuxxattrs</i> feature is not available (see &quot;guestfs_feature_available&quot;).</dd> 
<dt>&quot;ownership&quot;</dt> 
<dd>Copy the owner uid and the group gid of &quot;source&quot; to &quot;destination&quot;.</dd> 
<dt>&quot;all&quot;</dt> 
<dd>Copy <b>all</b> the attributes from &quot;source&quot; to &quot;destination&quot;. Enabling it enables all the other flags, if they are not specified already.</dd>
</dl>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.25.21)</p> <h3>guestfs_copy_attributes_va</h3>
<pre> int
 guestfs_copy_attributes_va (guestfs_h *g,
                             const char *src,
                             const char *dest,
                             va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_copy_attributes&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_copy_attributes_argv</h3>
<pre> int
 guestfs_copy_attributes_argv (guestfs_h *g,
                               const char *src,
                               const char *dest,
                               const struct guestfs_copy_attributes_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_copy_attributes&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_copy_device_to_device</h3>
<pre> int
 guestfs_copy_device_to_device (guestfs_h *g,
                                const char *src,
                                const char *dest,
                                ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_COPY_DEVICE_TO_DEVICE_SRCOFFSET, int64_t srcoffset,
 GUESTFS_COPY_DEVICE_TO_DEVICE_DESTOFFSET, int64_t destoffset,
 GUESTFS_COPY_DEVICE_TO_DEVICE_SIZE, int64_t size,
 GUESTFS_COPY_DEVICE_TO_DEVICE_SPARSE, int sparse,
 GUESTFS_COPY_DEVICE_TO_DEVICE_APPEND, int append,
</pre>
<p>The four calls &quot;guestfs_copy_device_to_device&quot;, &quot;guestfs_copy_device_to_file&quot;, &quot;guestfs_copy_file_to_device&quot;, and &quot;guestfs_copy_file_to_file&quot; let you copy from a source (device|file) to a destination (device|file).</p>
<p>Partial copies can be made since you can specify optionally the source offset, destination offset and size to copy. These values are all specified in bytes. If not given, the offsets both default to zero, and the size defaults to copying as much as possible until we hit the end of the source.</p>
<p>The source and destination may be the same object. However overlapping regions may not be copied correctly.</p>
<p>If the destination is a file, it is created if required. If the destination file is not large enough, it is extended.</p>
<p>If the destination is a file and the &quot;append&quot; flag is not set, then the destination file is truncated. If the &quot;append&quot; flag is set, then the copy appends to the destination file. The &quot;append&quot; flag currently cannot be set for devices.</p>
<p>If the &quot;sparse&quot; flag is true then the call avoids writing blocks that contain only zeroes, which can help in some situations where the backing disk is thin-provisioned. Note that unless the target is already zeroed, using this option will result in incorrect copying.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>(Added in 1.13.25)</p> <h3>guestfs_copy_device_to_device_va</h3>
<pre> int
 guestfs_copy_device_to_device_va (guestfs_h *g,
                                   const char *src,
                                   const char *dest,
                                   va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_copy_device_to_device&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_copy_device_to_device_argv</h3>
<pre> int
 guestfs_copy_device_to_device_argv (guestfs_h *g,
                                     const char *src,
                                     const char *dest,
                                     const struct guestfs_copy_device_to_device_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_copy_device_to_device&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_copy_device_to_file</h3>
<pre> int
 guestfs_copy_device_to_file (guestfs_h *g,
                              const char *src,
                              const char *dest,
                              ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_COPY_DEVICE_TO_FILE_SRCOFFSET, int64_t srcoffset,
 GUESTFS_COPY_DEVICE_TO_FILE_DESTOFFSET, int64_t destoffset,
 GUESTFS_COPY_DEVICE_TO_FILE_SIZE, int64_t size,
 GUESTFS_COPY_DEVICE_TO_FILE_SPARSE, int sparse,
 GUESTFS_COPY_DEVICE_TO_FILE_APPEND, int append,
</pre>
<p>See &quot;guestfs_copy_device_to_device&quot; for a general overview of this call.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>(Added in 1.13.25)</p> <h3>guestfs_copy_device_to_file_va</h3>
<pre> int
 guestfs_copy_device_to_file_va (guestfs_h *g,
                                 const char *src,
                                 const char *dest,
                                 va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_copy_device_to_file&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_copy_device_to_file_argv</h3>
<pre> int
 guestfs_copy_device_to_file_argv (guestfs_h *g,
                                   const char *src,
                                   const char *dest,
                                   const struct guestfs_copy_device_to_file_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_copy_device_to_file&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_copy_file_to_device</h3>
<pre> int
 guestfs_copy_file_to_device (guestfs_h *g,
                              const char *src,
                              const char *dest,
                              ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_COPY_FILE_TO_DEVICE_SRCOFFSET, int64_t srcoffset,
 GUESTFS_COPY_FILE_TO_DEVICE_DESTOFFSET, int64_t destoffset,
 GUESTFS_COPY_FILE_TO_DEVICE_SIZE, int64_t size,
 GUESTFS_COPY_FILE_TO_DEVICE_SPARSE, int sparse,
 GUESTFS_COPY_FILE_TO_DEVICE_APPEND, int append,
</pre>
<p>See &quot;guestfs_copy_device_to_device&quot; for a general overview of this call.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>(Added in 1.13.25)</p> <h3>guestfs_copy_file_to_device_va</h3>
<pre> int
 guestfs_copy_file_to_device_va (guestfs_h *g,
                                 const char *src,
                                 const char *dest,
                                 va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_copy_file_to_device&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_copy_file_to_device_argv</h3>
<pre> int
 guestfs_copy_file_to_device_argv (guestfs_h *g,
                                   const char *src,
                                   const char *dest,
                                   const struct guestfs_copy_file_to_device_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_copy_file_to_device&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_copy_file_to_file</h3>
<pre> int
 guestfs_copy_file_to_file (guestfs_h *g,
                            const char *src,
                            const char *dest,
                            ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_COPY_FILE_TO_FILE_SRCOFFSET, int64_t srcoffset,
 GUESTFS_COPY_FILE_TO_FILE_DESTOFFSET, int64_t destoffset,
 GUESTFS_COPY_FILE_TO_FILE_SIZE, int64_t size,
 GUESTFS_COPY_FILE_TO_FILE_SPARSE, int sparse,
 GUESTFS_COPY_FILE_TO_FILE_APPEND, int append,
</pre>
<p>See &quot;guestfs_copy_device_to_device&quot; for a general overview of this call.</p>
<p>This is <b>not</b> the function you want for copying files. This is for copying blocks within existing files. See &quot;guestfs_cp&quot;, &quot;guestfs_cp_a&quot; and &quot;guestfs_mv&quot; for general file copying and moving functions.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>(Added in 1.13.25)</p> <h3>guestfs_copy_file_to_file_va</h3>
<pre> int
 guestfs_copy_file_to_file_va (guestfs_h *g,
                               const char *src,
                               const char *dest,
                               va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_copy_file_to_file&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_copy_file_to_file_argv</h3>
<pre> int
 guestfs_copy_file_to_file_argv (guestfs_h *g,
                                 const char *src,
                                 const char *dest,
                                 const struct guestfs_copy_file_to_file_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_copy_file_to_file&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_copy_in</h3>
<pre> int
 guestfs_copy_in (guestfs_h *g,
                  const char *localpath,
                  const char *remotedir);
</pre>
<p>&quot;guestfs_copy_in&quot; copies local files or directories recursively into the disk image, placing them in the directory called &quot;remotedir&quot; (which must exist).</p>
<p>Wildcards cannot be used.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.29.24)</p> <h3>guestfs_copy_out</h3>
<pre> int
 guestfs_copy_out (guestfs_h *g,
                   const char *remotepath,
                   const char *localdir);
</pre>
<p>&quot;guestfs_copy_out&quot; copies remote files or directories recursively out of the disk image, placing them on the host disk in a local directory called &quot;localdir&quot; (which must exist).</p>
<p>To download to the current directory, use &quot;.&quot; as in:</p>
<p>&quot;guestfs_copy_out&quot; /home .</p>
<p>Wildcards cannot be used.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.29.24)</p> <h3>guestfs_copy_size</h3>
<pre> int
 guestfs_copy_size (guestfs_h *g,
                    const char *src,
                    const char *dest,
                    int64_t size);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_copy_device_to_device&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command copies exactly &quot;size&quot; bytes from one source device or file &quot;src&quot; to another destination device or file &quot;dest&quot;.</p>
<p>Note this will fail if the source is too short or if the destination is not large enough.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>(Added in 1.0.87)</p> <h3>guestfs_cp</h3>
<pre> int
 guestfs_cp (guestfs_h *g,
             const char *src,
             const char *dest);
</pre>
<p>This copies a file from &quot;src&quot; to &quot;dest&quot; where &quot;dest&quot; is either a destination filename or destination directory.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.18)</p> <h3>guestfs_cp_a</h3>
<pre> int
 guestfs_cp_a (guestfs_h *g,
               const char *src,
               const char *dest);
</pre>
<p>This copies a file or directory from &quot;src&quot; to &quot;dest&quot; recursively using the &quot;cp -a&quot; command.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.18)</p> <h3>guestfs_cp_r</h3>
<pre> int
 guestfs_cp_r (guestfs_h *g,
               const char *src,
               const char *dest);
</pre>
<p>This copies a file or directory from &quot;src&quot; to &quot;dest&quot; recursively using the &quot;cp -rP&quot; command.</p>
<p>Most users should use &quot;guestfs_cp_a&quot; instead. This command is useful when you don't want to preserve permissions, because the target filesystem does not support it (primarily when writing to DOS FAT filesystems).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.21.38)</p> <h3>guestfs_cpio_out</h3>
<pre> int
 guestfs_cpio_out (guestfs_h *g,
                   const char *directory,
                   const char *cpiofile,
                   ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_CPIO_OUT_FORMAT, const char *format,
</pre>
<p>This command packs the contents of <i>directory</i> and downloads it to local file &quot;cpiofile&quot;.</p>
<p>The optional &quot;format&quot; parameter can be used to select the format. Only the following formats are currently permitted:</p>
<dl> 
<dt>&quot;newc&quot;</dt> 
<dd>New (SVR4) portable format. This format happens to be compatible with the cpio-like format used by the Linux kernel for initramfs. <p>This is the default format.</p> </dd> 
<dt>&quot;crc&quot;</dt> 
<dd>New (SVR4) portable format with a checksum.</dd>
</dl>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.27.9)</p> <h3>guestfs_cpio_out_va</h3>
<pre> int
 guestfs_cpio_out_va (guestfs_h *g,
                      const char *directory,
                      const char *cpiofile,
                      va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_cpio_out&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_cpio_out_argv</h3>
<pre> int
 guestfs_cpio_out_argv (guestfs_h *g,
                        const char *directory,
                        const char *cpiofile,
                        const struct guestfs_cpio_out_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_cpio_out&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_cryptsetup_close</h3>
<pre> int
 guestfs_cryptsetup_close (guestfs_h *g,
                           const char *device);
</pre>
<p>This closes an encrypted device that was created earlier by &quot;guestfs_cryptsetup_open&quot;. The &quot;device&quot; parameter must be the name of the mapping device (ie. <i>/dev/mapper/mapname</i>) and <i>not</i> the name of the underlying block device.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;luks&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.43.2)</p> <h3>guestfs_cryptsetup_open</h3>
<pre> int
 guestfs_cryptsetup_open (guestfs_h *g,
                          const char *device,
                          const char *key,
                          const char *mapname,
                          ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_CRYPTSETUP_OPEN_READONLY, int readonly,
 GUESTFS_CRYPTSETUP_OPEN_CRYPTTYPE, const char *crypttype,
 GUESTFS_CRYPTSETUP_OPEN_CIPHER, const char *cipher,
</pre>
<p>This command opens a block device which has been encrypted according to the Linux Unified Key Setup (LUKS) standard, Windows BitLocker, or some other types.</p>
<p>&quot;device&quot; is the encrypted block device or partition.</p>
<p>The caller must supply one of the keys associated with the encrypted block device, in the &quot;key&quot; parameter.</p>
<p>This creates a new block device called <i>/dev/mapper/mapname</i>. Reads and writes to this block device are decrypted from and encrypted to the underlying &quot;device&quot; respectively.</p>
<p>&quot;mapname&quot; cannot be &quot;control&quot; because that name is reserved by device-mapper.</p>
<p>If the optional &quot;crypttype&quot; parameter is not present then libguestfs tries to guess the correct type (for example LUKS or BitLocker). However you can override this by specifying one of the following types:</p>
<dl> 
<dt>&quot;luks&quot;</dt> 
<dd>A Linux LUKS device.</dd> 
<dt>&quot;bitlk&quot;</dt> 
<dd>A Windows BitLocker device.</dd>
</dl>
<p>The optional &quot;readonly&quot; flag, if set to true, creates a read-only mapping.</p>
<p>The optional &quot;cipher&quot; parameter allows specifying which cipher to use.</p>
<p>If this block device contains LVM volume groups, then calling &quot;guestfs_lvm_scan&quot; with the &quot;activate&quot; parameter &quot;true&quot; will make them visible.</p>
<p>Use &quot;guestfs_list_dm_devices&quot; to list all device mapper devices.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function takes a key or passphrase parameter which could contain sensitive material. Read the section &quot;KEYS AND PASSPHRASES&quot; for more information.</p>
<p>This function depends on the feature &quot;luks&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.43.2)</p> <h3>guestfs_cryptsetup_open_va</h3>
<pre> int
 guestfs_cryptsetup_open_va (guestfs_h *g,
                             const char *device,
                             const char *key,
                             const char *mapname,
                             va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_cryptsetup_open&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_cryptsetup_open_argv</h3>
<pre> int
 guestfs_cryptsetup_open_argv (guestfs_h *g,
                               const char *device,
                               const char *key,
                               const char *mapname,
                               const struct guestfs_cryptsetup_open_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_cryptsetup_open&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_dd</h3>
<pre> int
 guestfs_dd (guestfs_h *g,
             const char *src,
             const char *dest);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_copy_device_to_device&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command copies from one source device or file &quot;src&quot; to another destination device or file &quot;dest&quot;. Normally you would use this to copy to or from a device or partition, for example to duplicate a filesystem.</p>
<p>If the destination is a device, it must be as large or larger than the source file or device, otherwise the copy will fail. This command cannot do partial copies (see &quot;guestfs_copy_device_to_device&quot;).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.80)</p> <h3>guestfs_device_index</h3>
<pre> int
 guestfs_device_index (guestfs_h *g,
                       const char *device);
</pre>
<p>This function takes a device name (eg. &quot;/dev/sdb&quot;) and returns the index of the device in the list of devices.</p>
<p>Index numbers start from 0. The named device must exist, for example as a string returned from &quot;guestfs_list_devices&quot;.</p>
<p>See also &quot;guestfs_list_devices&quot;, &quot;guestfs_part_to_dev&quot;, &quot;guestfs_device_name&quot;.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.19.7)</p> <h3>guestfs_device_name</h3>
<pre> char *
 guestfs_device_name (guestfs_h *g,
                      int index);
</pre>
<p>This function takes a device index and returns the device name. For example index 0 will return the string &quot;/dev/sda&quot;.</p>
<p>The drive index must have been added to the handle.</p>
<p>See also &quot;guestfs_list_devices&quot;, &quot;guestfs_part_to_dev&quot;, &quot;guestfs_device_index&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.49.1)</p> <h3>guestfs_df</h3>
<pre> char *
 guestfs_df (guestfs_h *g);
</pre>
<p>This command runs the <b><a href="/docs/linux/man/1-df/">df</a></b>(1) command to report disk space used.</p>
<p>This command is mostly useful for interactive sessions. It is <i>not</i> intended that you try to parse the output string. Use &quot;guestfs_statvfs&quot; from programs.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.0.54)</p> <h3>guestfs_df_h</h3>
<pre> char *
 guestfs_df_h (guestfs_h *g);
</pre>
<p>This command runs the &quot;df -h&quot; command to report disk space used in human-readable format.</p>
<p>This command is mostly useful for interactive sessions. It is <i>not</i> intended that you try to parse the output string. Use &quot;guestfs_statvfs&quot; from programs.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.0.54)</p> <h3>guestfs_disk_create</h3>
<pre> int
 guestfs_disk_create (guestfs_h *g,
                      const char *filename,
                      const char *format,
                      int64_t size,
                      ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_DISK_CREATE_BACKINGFILE, const char *backingfile,
 GUESTFS_DISK_CREATE_BACKINGFORMAT, const char *backingformat,
 GUESTFS_DISK_CREATE_PREALLOCATION, const char *preallocation,
 GUESTFS_DISK_CREATE_COMPAT, const char *compat,
 GUESTFS_DISK_CREATE_CLUSTERSIZE, int clustersize,
</pre>
<p>Create a blank disk image called <i>filename</i> (a host file) with format &quot;format&quot; (usually &quot;raw&quot; or &quot;qcow2&quot;). The size is &quot;size&quot; bytes.</p>
<p>If used with the optional &quot;backingfile&quot; parameter, then a snapshot is created on top of the backing file. In this case, &quot;size&quot; must be passed as -1. The size of the snapshot is the same as the size of the backing file, which is discovered automatically. You are encouraged to also pass &quot;backingformat&quot; to describe the format of &quot;backingfile&quot;.</p>
<p>If <i>filename</i> refers to a block device, then the device is formatted. The &quot;size&quot; is ignored since block devices have an intrinsic size.</p>
<p>The other optional parameters are:</p>
<dl> 
<dt>&quot;preallocation&quot;</dt> 
<dd>If format is &quot;raw&quot;, then this can be either &quot;off&quot; (or &quot;sparse&quot;) or &quot;full&quot; to create a sparse or fully allocated file respectively. The default is &quot;off&quot;. <p>If format is &quot;qcow2&quot;, then this can be &quot;off&quot; (or &quot;sparse&quot;), &quot;metadata&quot; or &quot;full&quot;. Preallocating metadata can be faster when doing lots of writes, but uses more space. The default is &quot;off&quot;.</p> </dd> 
<dt>&quot;compat&quot;</dt> 
<dd>&quot;qcow2&quot; only: Pass the string 1.1 to use the advanced qcow2 format supported by qemu ≥ 1.1.</dd> 
<dt>&quot;clustersize&quot;</dt> 
<dd>&quot;qcow2&quot; only: Change the qcow2 cluster size. The default is 65536 (bytes) and this setting may be any power of two between 512 and 2097152.</dd>
</dl>
<p>Note that this call does not add the new disk to the handle. You may need to call &quot;guestfs_add_drive_opts&quot; separately.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.25.31)</p> <h3>guestfs_disk_create_va</h3>
<pre> int
 guestfs_disk_create_va (guestfs_h *g,
                         const char *filename,
                         const char *format,
                         int64_t size,
                         va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_disk_create&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_disk_create_argv</h3>
<pre> int
 guestfs_disk_create_argv (guestfs_h *g,
                           const char *filename,
                           const char *format,
                           int64_t size,
                           const struct guestfs_disk_create_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_disk_create&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_disk_format</h3>
<pre> char *
 guestfs_disk_format (guestfs_h *g,
                      const char *filename);
</pre>
<p>Detect and return the format of the disk image called <i>filename</i>. <i>filename</i> can also be a host device, etc. If the format of the image could not be detected, then &quot;unknown&quot; is returned.</p>
<p>Note that detecting the disk format can be insecure under some circumstances. See &quot;CVE-2010-3851&quot;.</p>
<p>See also: &quot;DISK IMAGE FORMATS&quot;</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.19.38)</p> <h3>guestfs_disk_has_backing_file</h3>
<pre> int
 guestfs_disk_has_backing_file (guestfs_h *g,
                                const char *filename);
</pre>
<p>Detect and return whether the disk image <i>filename</i> has a backing file.</p>
<p>Note that detecting disk features can be insecure under some circumstances. See &quot;CVE-2010-3851&quot;.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.19.39)</p> <h3>guestfs_disk_virtual_size</h3>
<pre> int64_t
 guestfs_disk_virtual_size (guestfs_h *g,
                            const char *filename);
</pre>
<p>Detect and return the virtual size in bytes of the disk image called <i>filename</i>.</p>
<p>Note that detecting disk features can be insecure under some circumstances. See &quot;CVE-2010-3851&quot;.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.19.39)</p> <h3>guestfs_dmesg</h3>
<pre> char *
 guestfs_dmesg (guestfs_h *g);
</pre>
<p>This returns the kernel messages (<b><a href="/docs/linux/man/1-dmesg/">dmesg</a></b>(1) output) from the guest kernel. This is sometimes useful for extended debugging of problems.</p>
<p>Another way to get the same information is to enable verbose messages with &quot;guestfs_set_verbose&quot; or by setting the environment variable &quot;LIBGUESTFS_DEBUG=1&quot; before running the program.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.0.18)</p> <h3>guestfs_download</h3>
<pre> int
 guestfs_download (guestfs_h *g,
                   const char *remotefilename,
                   const char *filename);
</pre>
<p>Download file <i>remotefilename</i> and save it as <i>filename</i> on the local machine.</p>
<p><i>filename</i> can also be a named pipe.</p>
<p>See also &quot;guestfs_upload&quot;, &quot;guestfs_cat&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>(Added in 1.0.2)</p> <h3>guestfs_download_blocks</h3>
<pre> int
 guestfs_download_blocks (guestfs_h *g,
                          const char *device,
                          int64_t start,
                          int64_t stop,
                          const char *filename,
                          ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_DOWNLOAD_BLOCKS_UNALLOCATED, int unallocated,
</pre>
<p>Download the data units from <i>start</i> address to <i>stop</i> from the disk partition (eg. <i>/dev/sda1</i>) and save them as <i>filename</i> on the local machine.</p>
<p>The use of this API on sparse disk image formats such as QCOW, may result in large zero-filled files downloaded on the host.</p>
<p>The size of a data unit varies across filesystem implementations. On NTFS filesystems data units are referred as clusters while on ExtX ones they are referred as fragments.</p>
<p>If the optional &quot;unallocated&quot; flag is true (default is false), only the unallocated blocks will be extracted. This is useful to detect hidden data or to retrieve deleted files which data units have not been overwritten yet.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>This function depends on the feature &quot;sleuthkit&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.33.45)</p> <h3>guestfs_download_blocks_va</h3>
<pre> int
 guestfs_download_blocks_va (guestfs_h *g,
                             const char *device,
                             int64_t start,
                             int64_t stop,
                             const char *filename,
                             va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_download_blocks&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_download_blocks_argv</h3>
<pre> int
 guestfs_download_blocks_argv (guestfs_h *g,
                               const char *device,
                               int64_t start,
                               int64_t stop,
                               const char *filename,
                               const struct guestfs_download_blocks_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_download_blocks&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_download_inode</h3>
<pre> int
 guestfs_download_inode (guestfs_h *g,
                         const char *device,
                         int64_t inode,
                         const char *filename);
</pre>
<p>Download a file given its inode from the disk partition (eg. <i>/dev/sda1</i>) and save it as <i>filename</i> on the local machine.</p>
<p>It is not required to mount the disk to run this command.</p>
<p>The command is capable of downloading deleted or inaccessible files.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>This function depends on the feature &quot;sleuthkit&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.33.14)</p> <h3>guestfs_download_offset</h3>
<pre> int
 guestfs_download_offset (guestfs_h *g,
                          const char *remotefilename,
                          const char *filename,
                          int64_t offset,
                          int64_t size);
</pre>
<p>Download file <i>remotefilename</i> and save it as <i>filename</i> on the local machine.</p>
<p><i>remotefilename</i> is read for &quot;size&quot; bytes starting at &quot;offset&quot; (this region must be within the file or device).</p>
<p>Note that there is no limit on the amount of data that can be downloaded with this call, unlike with &quot;guestfs_pread&quot;, and this call always reads the full amount unless an error occurs.</p>
<p>See also &quot;guestfs_download&quot;, &quot;guestfs_pread&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>(Added in 1.5.17)</p> <h3>guestfs_drop_caches</h3>
<pre> int
 guestfs_drop_caches (guestfs_h *g,
                      int whattodrop);
</pre>
<p>This instructs the guest kernel to drop its page cache, and/or dentries and inode caches. The parameter &quot;whattodrop&quot; tells the kernel what precisely to drop, see https://linux-mm.org/Drop_Caches</p>
<p>Setting &quot;whattodrop&quot; to 3 should drop everything.</p>
<p>This automatically calls <b><a href="/docs/linux/man/2-sync/">sync</a></b>(2) before the operation, so that the maximum guest memory is freed.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.18)</p> <h3>guestfs_du</h3>
<pre> int64_t
 guestfs_du (guestfs_h *g,
             const char *path);
</pre>
<p>This command runs the &quot;du -s&quot; command to estimate file space usage for &quot;path&quot;.</p>
<p>&quot;path&quot; can be a file or a directory. If &quot;path&quot; is a directory then the estimate includes the contents of the directory and all subdirectories (recursively).</p>
<p>The result is the estimated size in <i>kilobytes</i> (ie. units of 1024 bytes).</p>
<p>On error this function returns -1.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>(Added in 1.0.54)</p> <h3>guestfs_e2fsck</h3>
<pre> int
 guestfs_e2fsck (guestfs_h *g,
                 const char *device,
                 ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_E2FSCK_CORRECT, int correct,
 GUESTFS_E2FSCK_FORCEALL, int forceall,
 GUESTFS_E2FSCK_FORCENO, int forceno,
</pre>
<p>This runs the ext2/ext3 filesystem checker on &quot;device&quot;. It can take the following optional arguments:</p>
<dl> 
<dt>&quot;correct&quot;</dt> 
<dd>Automatically repair the file system. This option will cause e2fsck to automatically fix any filesystem problems that can be safely fixed without human intervention. <p>This option may not be specified at the same time as the &quot;forceall&quot; or &quot;forceno&quot; options.</p> </dd> 
<dt>&quot;forceall&quot;</dt> 
<dd>Assume an answer of ‘yes’ to all questions; allows e2fsck to be used non-interactively. <p>This option may not be specified at the same time as the &quot;correct&quot; or &quot;forceno&quot; options.</p> </dd> 
<dt>&quot;forceno&quot;</dt> 
<dd>Open the filesystem readonly and assume an answer of ‘no’ to all questions; allows e2fsck to be used non-interactively. <p>This option may not be specified at the same time as the &quot;correct&quot; or &quot;forceall&quot; options.</p> </dd>
</dl>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.15.17)</p> <h3>guestfs_e2fsck_va</h3>
<pre> int
 guestfs_e2fsck_va (guestfs_h *g,
                    const char *device,
                    va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_e2fsck&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_e2fsck_argv</h3>
<pre> int
 guestfs_e2fsck_argv (guestfs_h *g,
                      const char *device,
                      const struct guestfs_e2fsck_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_e2fsck&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_e2fsck_f</h3>
<pre> int
 guestfs_e2fsck_f (guestfs_h *g,
                   const char *device);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_e2fsck&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This runs &quot;e2fsck -p -f device&quot;, ie. runs the ext2/ext3 filesystem checker on &quot;device&quot;, noninteractively (<i>-p</i>), even if the filesystem appears to be clean (<i>-f</i>).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.29)</p> <h3>guestfs_echo_daemon</h3>
<pre> char *
 guestfs_echo_daemon (guestfs_h *g,
                      char *const *words);
</pre>
<p>This command concatenates the list of &quot;words&quot; passed with single spaces between them and returns the resulting string.</p>
<p>You can use this command to test the connection through to the daemon.</p>
<p>See also &quot;guestfs_ping_daemon&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.0.69)</p> <h3>guestfs_egrep</h3>
<pre> char **
 guestfs_egrep (guestfs_h *g,
                const char *regex,
                const char *path);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_grep&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This calls the external <b><a href="/docs/linux/man/1-egrep/">egrep</a></b>(1) program and returns the matching lines.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_egrepi</h3>
<pre> char **
 guestfs_egrepi (guestfs_h *g,
                 const char *regex,
                 const char *path);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_grep&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This calls the external &quot;egrep -i&quot; program and returns the matching lines.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_equal</h3>
<pre> int
 guestfs_equal (guestfs_h *g,
                const char *file1,
                const char *file2);
</pre>
<p>This compares the two files <i>file1</i> and <i>file2</i> and returns true if their content is exactly equal, or false otherwise.</p>
<p>The external <b><a href="/docs/linux/man/1-cmp/">cmp</a></b>(1) program is used for the comparison.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.0.18)</p> <h3>guestfs_exists</h3>
<pre> int
 guestfs_exists (guestfs_h *g,
                 const char *path);
</pre>
<p>This returns &quot;true&quot; if and only if there is a file, directory (or anything) with the given &quot;path&quot; name.</p>
<p>See also &quot;guestfs_is_file&quot;, &quot;guestfs_is_dir&quot;, &quot;guestfs_stat&quot;.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 0.8)</p> <h3>guestfs_extlinux</h3>
<pre> int
 guestfs_extlinux (guestfs_h *g,
                   const char *directory);
</pre>
<p>Install the SYSLINUX bootloader on the device mounted at <i>directory</i>. Unlike &quot;guestfs_syslinux&quot; which requires a FAT filesystem, this can be used on an ext2/3/4 or btrfs filesystem.</p>
<p>The <i>directory</i> parameter can be either a mountpoint, or a directory within the mountpoint.</p>
<p>You also have to mark the partition as &quot;active&quot; (&quot;guestfs_part_set_bootable&quot;) and a Master Boot Record must be installed (eg. using &quot;guestfs_pwrite_device&quot;) on the first sector of the whole disk. The SYSLINUX package comes with some suitable Master Boot Records. See the <b><a href="/docs/linux/man/1-extlinux/">extlinux</a></b>(1) man page for further information.</p>
<p>Additional configuration can be supplied to SYSLINUX by placing a file called <i>extlinux.conf</i> on the filesystem under <i>directory</i>. For further information about the contents of this file, see <b><a href="/docs/linux/man/1-extlinux/">extlinux</a></b>(1).</p>
<p>See also &quot;guestfs_syslinux&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;extlinux&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.21.27)</p> <h3>guestfs_f2fs_expand</h3>
<pre> int
 guestfs_f2fs_expand (guestfs_h *g,
                      const char *device);
</pre>
<p>This expands a f2fs filesystem to match the size of the underlying device.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;f2fs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.39.3)</p> <h3>guestfs_fallocate</h3>
<pre> int
 guestfs_fallocate (guestfs_h *g,
                    const char *path,
                    int len);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_fallocate64&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command preallocates a file (containing zero bytes) named &quot;path&quot; of size &quot;len&quot; bytes. If the file exists already, it is overwritten.</p>
<p>Do not confuse this with the guestfish-specific &quot;alloc&quot; command which allocates a file in the host and attaches it as a device.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_fallocate64</h3>
<pre> int
 guestfs_fallocate64 (guestfs_h *g,
                      const char *path,
                      int64_t len);
</pre>
<p>This command preallocates a file (containing zero bytes) named &quot;path&quot; of size &quot;len&quot; bytes. If the file exists already, it is overwritten.</p>
<p>Note that this call allocates disk blocks for the file. To create a sparse file use &quot;guestfs_truncate_size&quot; instead.</p>
<p>The deprecated call &quot;guestfs_fallocate&quot; does the same, but owing to an oversight it only allowed 30 bit lengths to be specified, effectively limiting the maximum size of files created through that call to 1GB.</p>
<p>Do not confuse this with the guestfish-specific &quot;alloc&quot; and &quot;sparse&quot; commands which create a file in the host and attach it as a device.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.3.17)</p> <h3>guestfs_feature_available</h3>
<pre> int
 guestfs_feature_available (guestfs_h *g,
                            char *const *groups);
</pre>
<p>This is the same as &quot;guestfs_available&quot;, but unlike that call it returns a simple true/false boolean result, instead of throwing an exception if a feature is not found. For other documentation see &quot;guestfs_available&quot;.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.21.26)</p> <h3>guestfs_fgrep</h3>
<pre> char **
 guestfs_fgrep (guestfs_h *g,
                const char *pattern,
                const char *path);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_grep&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This calls the external <b><a href="/docs/linux/man/1-fgrep/">fgrep</a></b>(1) program and returns the matching lines.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_fgrepi</h3>
<pre> char **
 guestfs_fgrepi (guestfs_h *g,
                 const char *pattern,
                 const char *path);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_grep&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This calls the external &quot;fgrep -i&quot; program and returns the matching lines.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_file</h3>
<pre> char *
 guestfs_file (guestfs_h *g,
               const char *path);
</pre>
<p>This call uses the standard <b><a href="/docs/linux/man/1-file/">file</a></b>(1) command to determine the type or contents of the file.</p>
<p>This call will also transparently look inside various types of compressed file.</p>
<p>The filename is not prepended to the output (like the file command <i>-b</i> option).</p>
<p>The output depends on the output of the underlying <b><a href="/docs/linux/man/1-file/">file</a></b>(1) command and it can change in future in ways beyond our control. In other words, the output is not guaranteed by the ABI.</p>
<p>See also: <b><a href="/docs/linux/man/1-file/">file</a></b>(1), &quot;guestfs_vfs_type&quot;, &quot;guestfs_lstat&quot;, &quot;guestfs_is_file&quot;, &quot;guestfs_is_blockdev&quot; (etc), &quot;guestfs_is_zero&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.9.1)</p> <h3>guestfs_file_architecture</h3>
<pre> char *
 guestfs_file_architecture (guestfs_h *g,
                            const char *filename);
</pre>
<p>This detects the architecture of the binary <i>filename</i>, and returns it if known.</p>
<p>Currently defined architectures are:</p>
<dl> 
<dt>&quot;aarch64&quot;</dt> 
<dd>64 bit ARM.</dd> 
<dt>&quot;arm&quot;</dt> 
<dd>32 bit ARM.</dd> 
<dt>&quot;i386&quot;</dt> 
<dd>This string is returned for all 32 bit i386, i486, i586, i686 binaries irrespective of the precise processor requirements of the binary.</dd> 
<dt>&quot;ia64&quot;</dt> 
<dd>Intel Itanium.</dd> 
<dt>&quot;ppc&quot;</dt> 
<dd>32 bit Power PC.</dd> 
<dt>&quot;ppc64&quot;</dt> 
<dd>64 bit Power PC (big endian).</dd> 
<dt>&quot;ppc64le&quot;</dt> 
<dd>64 bit Power PC (little endian).</dd> 
<dt>&quot;loongarch64&quot;</dt> 
<dd>64 bit LoongArch64 (little endian).</dd> 
<dt>&quot;riscv32&quot;</dt> 
 
<dt>&quot;riscv64&quot;</dt> 
 
<dt>&quot;riscv128&quot;</dt> 
<dd>RISC-V 32-, 64- or 128-bit variants.</dd> 
<dt>&quot;s390&quot;</dt> 
<dd>31 bit IBM S/390.</dd> 
<dt>&quot;s390x&quot;</dt> 
<dd>64 bit IBM S/390.</dd> 
<dt>&quot;sparc&quot;</dt> 
<dd>32 bit SPARC.</dd> 
<dt>&quot;sparc64&quot;</dt> 
<dd>64 bit SPARC V9 and above.</dd> 
<dt>&quot;x86_64&quot;</dt> 
<dd>64 bit x86-64.</dd>
</dl>
<p>Libguestfs may return other architecture strings in future.</p>
<p>The function works on at least the following types of files:</p>
<ul> <li>many types of Un*x and Linux binary</li> <li>many types of Un*x and Linux shared library</li> <li>Windows Win32 and Win64 binaries</li> <li>Windows Win32 and Win64 DLLs <p>Win32 binaries and DLLs return &quot;i386&quot;.</p> <p>Win64 binaries and DLLs return &quot;x86_64&quot;.</p> </li> <li>Linux kernel modules</li> <li>Linux new-style initrd images</li> <li>some non-x86 Linux vmlinuz kernels</li>
</ul>
<p>What it can't do currently:</p>
<ul> <li>static libraries (libfoo.a)</li> <li>Linux old-style initrd as compressed ext2 filesystem (RHEL 3)</li> <li>x86 Linux vmlinuz kernels <p>x86 vmlinuz images (bzImage format) consist of a mix of 16-, 32- and compressed code, and are horribly hard to unpack. If you want to find the architecture of a kernel, use the architecture of the associated initrd or kernel module(s) instead.</p> </li>
</ul>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.5.3)</p> <h3>guestfs_filesize</h3>
<pre> int64_t
 guestfs_filesize (guestfs_h *g,
                   const char *file);
</pre>
<p>This command returns the size of <i>file</i> in bytes.</p>
<p>To get other stats about a file, use &quot;guestfs_stat&quot;, &quot;guestfs_lstat&quot;, &quot;guestfs_is_dir&quot;, &quot;guestfs_is_file&quot; etc. To get the size of block devices, use &quot;guestfs_blockdev_getsize64&quot;.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.0.82)</p> <h3>guestfs_filesystem_available</h3>
<pre> int
 guestfs_filesystem_available (guestfs_h *g,
                               const char *filesystem);
</pre>
<p>Check whether libguestfs supports the named filesystem. The argument &quot;filesystem&quot; is a filesystem name, such as &quot;ext3&quot;.</p>
<p>You must call &quot;guestfs_launch&quot; before using this command.</p>
<p>This is mainly useful as a negative test. If this returns true, it doesn't mean that a particular filesystem can be created or mounted, since filesystems can fail for other reasons such as it being a later version of the filesystem, or having incompatible features, or lacking the right mkfs.&lt;<i>fs</i>&gt; tool.</p>
<p>See also &quot;guestfs_available&quot;, &quot;guestfs_feature_available&quot;, &quot;AVAILABILITY&quot;.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.19.5)</p> <h3>guestfs_filesystem_walk</h3>
<pre> struct guestfs_tsk_dirent_list *
 guestfs_filesystem_walk (guestfs_h *g,
                          const char *device);
</pre>
<p>Walk through the internal structures of a disk partition (eg. <i>/dev/sda1</i>) in order to return a list of all the files and directories stored within.</p>
<p>It is not necessary to mount the disk partition to run this command.</p>
<p>All entries in the filesystem are returned. This function can list deleted or unaccessible files. The entries are <i>not</i> sorted.</p>
<p>The &quot;tsk_dirent&quot; structure contains the following fields.</p>
<dl> 
<dt>&quot;tsk_inode&quot;</dt> 
<dd>Filesystem reference number of the node. It might be 0 if the node has been deleted.</dd> 
<dt>&quot;tsk_type&quot;</dt> 
<dd>Basic file type information. See below for a detailed list of values.</dd> 
<dt>&quot;tsk_size&quot;</dt> 
<dd>File size in bytes. It might be -1 if the node has been deleted.</dd> 
<dt>&quot;tsk_name&quot;</dt> 
<dd>The file path relative to its directory.</dd> 
<dt>&quot;tsk_flags&quot;</dt> 
<dd>Bitfield containing extra information regarding the entry. It contains the logical OR of the following values:</dd>
</dl> <dl> 
<dt>0x0001</dt> 
<dd>If set to 1, the file is allocated and visible within the filesystem. Otherwise, the file has been deleted. Under certain circumstances, the function &quot;download_inode&quot; can be used to recover deleted files.</dd> 
<dt>0x0002</dt> 
<dd>Filesystem such as NTFS and Ext2 or greater, separate the file name from the metadata structure. The bit is set to 1 when the file name is in an unallocated state and the metadata structure is in an allocated one. This generally implies the metadata has been reallocated to a new file. Therefore, information such as file type, file size, timestamps, number of links and symlink target might not correspond with the ones of the original deleted entry.</dd> 
<dt>0x0004</dt> 
<dd>The bit is set to 1 when the file is compressed using filesystem native compression support (NTFS). The API is not able to detect application level compression.</dd>
</dl> 
<dl> 
<dt>&quot;tsk_atime_sec&quot;</dt> 
 
<dt>&quot;tsk_atime_nsec&quot;</dt> 
 
<dt>&quot;tsk_mtime_sec&quot;</dt> 
 
<dt>&quot;tsk_mtime_nsec&quot;</dt> 
 
<dt>&quot;tsk_ctime_sec&quot;</dt> 
 
<dt>&quot;tsk_ctime_nsec&quot;</dt> 
 
<dt>&quot;tsk_crtime_sec&quot;</dt> 
 
<dt>&quot;tsk_crtime_nsec&quot;</dt> 
<dd>Respectively, access, modification, last status change and creation time in Unix format in seconds and nanoseconds.</dd> 
<dt>&quot;tsk_nlink&quot;</dt> 
<dd>Number of file names pointing to this entry.</dd> 
<dt>&quot;tsk_link&quot;</dt> 
<dd>If the entry is a symbolic link, this field will contain the path to the target file.</dd>
</dl>
<p>The &quot;tsk_type&quot; field will contain one of the following characters:</p>
<dl> 
<dt>'b'</dt> 
<dd>Block special</dd> 
<dt>'c'</dt> 
<dd>Char special</dd> 
<dt>'d'</dt> 
<dd>Directory</dd> 
<dt>'f'</dt> 
<dd>FIFO (named pipe)</dd> 
<dt>'l'</dt> 
<dd>Symbolic link</dd> 
<dt>'r'</dt> 
<dd>Regular file</dd> 
<dt>'s'</dt> 
<dd>Socket</dd> 
<dt>'h'</dt> 
<dd>Shadow inode (Solaris)</dd> 
<dt>'w'</dt> 
<dd>Whiteout inode (BSD)</dd> 
<dt>'u'</dt> 
<dd>Unknown file type</dd>
</dl>
<p>This function returns a &quot;struct guestfs_tsk_dirent_list *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_tsk_dirent_list&quot;</i><i> after use</i>.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>This function depends on the feature &quot;libtsk&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.33.39)</p> <h3>guestfs_fill</h3>
<pre> int
 guestfs_fill (guestfs_h *g,
               int c,
               int len,
               const char *path);
</pre>
<p>This command creates a new file called &quot;path&quot;. The initial content of the file is &quot;len&quot; octets of &quot;c&quot;, where &quot;c&quot; must be a number in the range &quot;[0..255]&quot;.</p>
<p>To fill a file with zero bytes (sparsely), it is much more efficient to use &quot;guestfs_truncate_size&quot;. To create a file with a pattern of repeating bytes use &quot;guestfs_fill_pattern&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>(Added in 1.0.79)</p> <h3>guestfs_fill_dir</h3>
<pre> int
 guestfs_fill_dir (guestfs_h *g,
                   const char *dir,
                   int nr);
</pre>
<p>This function, useful for testing filesystems, creates &quot;nr&quot; empty files in the directory &quot;dir&quot; with names 00000000 through &quot;nr-1&quot; (ie. each file name is 8 digits long padded with zeroes).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.19.32)</p> <h3>guestfs_fill_pattern</h3>
<pre> int
 guestfs_fill_pattern (guestfs_h *g,
                       const char *pattern,
                       int len,
                       const char *path);
</pre>
<p>This function is like &quot;guestfs_fill&quot; except that it creates a new file of length &quot;len&quot; containing the repeating pattern of bytes in &quot;pattern&quot;. The pattern is truncated if necessary to ensure the length of the file is exactly &quot;len&quot; bytes.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>(Added in 1.3.12)</p> <h3>guestfs_find</h3>
<pre> char **
 guestfs_find (guestfs_h *g,
               const char *directory);
</pre>
<p>This command lists out all files and directories, recursively, starting at <i>directory</i>. It is essentially equivalent to running the shell command &quot;find directory -print&quot; but some post-processing happens on the output, described below.</p>
<p>This returns a list of strings <i>without any prefix</i>. Thus if the directory structure was:</p>

<pre> /tmp/a
 /tmp/b
 /tmp/c/d
</pre>
<p>then the returned list from &quot;guestfs_find&quot; <i>/tmp</i> would be 4 elements:</p>

<pre> a
 b
 c
 c/d
</pre>
<p>If <i>directory</i> is not a directory, then this command returns an error.</p>
<p>The returned list is sorted.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.0.27)</p> <h3>guestfs_find0</h3>
<pre> int
 guestfs_find0 (guestfs_h *g,
                const char *directory,
                const char *files);
</pre>
<p>This command lists out all files and directories, recursively, starting at <i>directory</i>, placing the resulting list in the external file called <i>files</i>.</p>
<p>This command works the same way as &quot;guestfs_find&quot; with the following exceptions:</p>
<ul> <li>The resulting list is written to an external file.</li> <li>Items (filenames) in the result are separated by &quot;\0&quot; characters. See <b><a href="/docs/linux/man/1-find/">find</a></b>(1) option <i>-print0</i>.</li> <li>The result list is not sorted.</li>
</ul>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.74)</p> <h3>guestfs_find_inode</h3>
<pre> struct guestfs_tsk_dirent_list *
 guestfs_find_inode (guestfs_h *g,
                     const char *device,
                     int64_t inode);
</pre>
<p>Searches all the entries associated with the given inode.</p>
<p>For each entry, a &quot;tsk_dirent&quot; structure is returned. See &quot;filesystem_walk&quot; for more information about &quot;tsk_dirent&quot; structures.</p>
<p>This function returns a &quot;struct guestfs_tsk_dirent_list *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_tsk_dirent_list&quot;</i><i> after use</i>.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>This function depends on the feature &quot;libtsk&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.35.6)</p> <h3>guestfs_findfs_label</h3>
<pre> char *
 guestfs_findfs_label (guestfs_h *g,
                       const char *label);
</pre>
<p>This command searches the filesystems and returns the one which has the given label. An error is returned if no such filesystem can be found.</p>
<p>To find the label of a filesystem, use &quot;guestfs_vfs_label&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.5.3)</p> <h3>guestfs_findfs_partlabel</h3>
<pre> char *
 guestfs_findfs_partlabel (guestfs_h *g,
                           const char *label);
</pre>
<p>This command searches the partitions and returns the one which has the given label. An error is returned if no such partition can be found.</p>
<p>To find the label of a partition, use &quot;guestfs_blkid&quot; (&quot;PART_ENTRY_NAME&quot;).</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.53.5)</p> <h3>guestfs_findfs_partuuid</h3>
<pre> char *
 guestfs_findfs_partuuid (guestfs_h *g,
                          const char *uuid);
</pre>
<p>This command searches the partitions and returns the one which has the given partition UUID. An error is returned if no such partition can be found.</p>
<p>To find the UUID of a partition, use &quot;guestfs_blkid&quot; (&quot;PART_ENTRY_UUID&quot;).</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.53.5)</p> <h3>guestfs_findfs_uuid</h3>
<pre> char *
 guestfs_findfs_uuid (guestfs_h *g,
                      const char *uuid);
</pre>
<p>This command searches the filesystems and returns the one which has the given UUID. An error is returned if no such filesystem can be found.</p>
<p>To find the UUID of a filesystem, use &quot;guestfs_vfs_uuid&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.5.3)</p> <h3>guestfs_fsck</h3>
<pre> int
 guestfs_fsck (guestfs_h *g,
               const char *fstype,
               const char *device);
</pre>
<p>This runs the filesystem checker (fsck) on &quot;device&quot; which should have filesystem type &quot;fstype&quot;.</p>
<p>The returned integer is the status. See <b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8) for the list of status codes from &quot;fsck&quot;.</p>
<p>Notes:</p>
<ul> <li>Multiple status codes can be summed together.</li> <li>A non-zero return code can mean &quot;success&quot;, for example if errors have been corrected on the filesystem.</li> <li>Checking or repairing NTFS volumes is not supported (by linux-ntfs).</li>
</ul>
<p>This command is entirely equivalent to running &quot;fsck -a -t fstype device&quot;.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.0.16)</p> <h3>guestfs_fstrim</h3>
<pre> int
 guestfs_fstrim (guestfs_h *g,
                 const char *mountpoint,
                 ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_FSTRIM_OFFSET, int64_t offset,
 GUESTFS_FSTRIM_LENGTH, int64_t length,
 GUESTFS_FSTRIM_MINIMUMFREEEXTENT, int64_t minimumfreeextent,
</pre>
<p>Trim the free space in the filesystem mounted on &quot;mountpoint&quot;. The filesystem must be mounted read-write.</p>
<p>The filesystem contents are not affected, but any free space in the filesystem is &quot;trimmed&quot;, that is, given back to the host device, thus making disk images more sparse, allowing unused space in qcow2 files to be reused, etc.</p>
<p>This operation requires support in libguestfs, the mounted filesystem, the host filesystem, qemu and the host kernel. If this support isn't present it may give an error or even appear to run but do nothing.</p>
<p>In the case where the kernel vfs driver does not support trimming, this call will fail with errno set to &quot;ENOTSUP&quot;. Currently this happens when trying to trim FAT filesystems.</p>
<p>See also &quot;guestfs_zero_free_space&quot;. That is a slightly different operation that turns free space in the filesystem into zeroes. It is valid to call &quot;guestfs_fstrim&quot; either instead of, or after calling &quot;guestfs_zero_free_space&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;fstrim&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.6)</p> <h3>guestfs_fstrim_va</h3>
<pre> int
 guestfs_fstrim_va (guestfs_h *g,
                    const char *mountpoint,
                    va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_fstrim&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_fstrim_argv</h3>
<pre> int
 guestfs_fstrim_argv (guestfs_h *g,
                      const char *mountpoint,
                      const struct guestfs_fstrim_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_fstrim&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_get_append</h3>
<pre> const char *
 guestfs_get_append (guestfs_h *g);
</pre>
<p>Return the additional kernel options which are added to the libguestfs appliance kernel command line.</p>
<p>If &quot;NULL&quot; then no options are added.</p>
<p>This function returns a string which may be NULL. There is no way to return an error from this function. The string is owned by the guest handle and must <i>not</i> be freed.</p>
<p>(Added in 1.0.26)</p> <h3>guestfs_get_attach_method</h3>
<pre> char *
 guestfs_get_attach_method (guestfs_h *g);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_get_backend&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>Return the current backend.</p>
<p>See &quot;guestfs_set_backend&quot; and &quot;BACKEND&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.9.8)</p> <h3>guestfs_get_autosync</h3>
<pre> int
 guestfs_get_autosync (guestfs_h *g);
</pre>
<p>Get the autosync flag.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 0.3)</p> <h3>guestfs_get_backend</h3>
<pre> char *
 guestfs_get_backend (guestfs_h *g);
</pre>
<p>Return the current backend.</p>
<p>This handle property was previously called the &quot;attach method&quot;.</p>
<p>See &quot;guestfs_set_backend&quot; and &quot;BACKEND&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.21.26)</p> <h3>guestfs_get_backend_setting</h3>
<pre> char *
 guestfs_get_backend_setting (guestfs_h *g,
                              const char *name);
</pre>
<p>Find a backend setting string which is either &quot;name&quot; or begins with &quot;name=&quot;. If &quot;name&quot;, this returns the string &quot;1&quot;. If &quot;name=&quot;, this returns the part after the equals sign (which may be an empty string).</p>
<p>If no such setting is found, this function throws an error. The errno (see &quot;guestfs_last_errno&quot;) will be &quot;ESRCH&quot; in this case.</p>
<p>See &quot;BACKEND&quot;, &quot;BACKEND SETTINGS&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.27.2)</p> <h3>guestfs_get_backend_settings</h3>
<pre> char **
 guestfs_get_backend_settings (guestfs_h *g);
</pre>
<p>Return the current backend settings.</p>
<p>This call returns all backend settings strings. If you want to find a single backend setting, see &quot;guestfs_get_backend_setting&quot;.</p>
<p>See &quot;BACKEND&quot;, &quot;BACKEND SETTINGS&quot;.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.25.24)</p> <h3>guestfs_get_cachedir</h3>
<pre> char *
 guestfs_get_cachedir (guestfs_h *g);
</pre>
<p>Get the directory used by the handle to store the appliance cache.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.19.58)</p> <h3>guestfs_get_direct</h3>
<pre> int
 guestfs_get_direct (guestfs_h *g);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_internal_get_console_socket&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>Return the direct appliance mode flag.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.0.72)</p> <h3>guestfs_get_e2attrs</h3>
<pre> char *
 guestfs_get_e2attrs (guestfs_h *g,
                      const char *file);
</pre>
<p>This returns the file attributes associated with <i>file</i>.</p>
<p>The attributes are a set of bits associated with each inode which affect the behaviour of the file. The attributes are returned as a string of letters (described below). The string may be empty, indicating that no file attributes are set for this file.</p>
<p>These attributes are only present when the file is located on an ext2/3/4 filesystem. Using this call on other filesystem types will result in an error.</p>
<p>The characters (file attributes) in the returned string are currently:</p>
<dl> 
<dt>'A'</dt> 
<dd>When the file is accessed, its atime is not modified.</dd> 
<dt>'a'</dt> 
<dd>The file is append-only.</dd> 
<dt>'c'</dt> 
<dd>The file is compressed on-disk.</dd> 
<dt>'D'</dt> 
<dd>(Directories only.) Changes to this directory are written synchronously to disk.</dd> 
<dt>'d'</dt> 
<dd>The file is not a candidate for backup (see <b><a href="/docs/linux/man/8-dump/">dump</a></b>(8)).</dd> 
<dt>'E'</dt> 
<dd>The file has compression errors.</dd> 
<dt>'e'</dt> 
<dd>The file is using extents.</dd> 
<dt>'h'</dt> 
<dd>The file is storing its blocks in units of the filesystem blocksize instead of sectors.</dd> 
<dt>'I'</dt> 
<dd>(Directories only.) The directory is using hashed trees.</dd> 
<dt>'i'</dt> 
<dd>The file is immutable. It cannot be modified, deleted or renamed. No link can be created to this file.</dd> 
<dt>'j'</dt> 
<dd>The file is data-journaled.</dd> 
<dt>'s'</dt> 
<dd>When the file is deleted, all its blocks will be zeroed.</dd> 
<dt>'S'</dt> 
<dd>Changes to this file are written synchronously to disk.</dd> 
<dt>'T'</dt> 
<dd>(Directories only.) This is a hint to the block allocator that subdirectories contained in this directory should be spread across blocks. If not present, the block allocator will try to group subdirectories together.</dd> 
<dt>'t'</dt> 
<dd>For a file, this disables tail-merging. (Not used by upstream implementations of ext2.)</dd> 
<dt>'u'</dt> 
<dd>When the file is deleted, its blocks will be saved, allowing the file to be undeleted.</dd> 
<dt>'X'</dt> 
<dd>The raw contents of the compressed file may be accessed.</dd> 
<dt>'Z'</dt> 
<dd>The compressed file is dirty.</dd>
</dl>
<p>More file attributes may be added to this list later. Not all file attributes may be set for all kinds of files. For detailed information, consult the <b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1) man page.</p>
<p>See also &quot;guestfs_set_e2attrs&quot;.</p>
<p>Don't confuse these attributes with extended attributes (see &quot;guestfs_getxattr&quot;).</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.17.31)</p> <h3>guestfs_get_e2generation</h3>
<pre> int64_t
 guestfs_get_e2generation (guestfs_h *g,
                           const char *file);
</pre>
<p>This returns the ext2 file generation of a file. The generation (which used to be called the &quot;version&quot;) is a number associated with an inode. This is most commonly used by NFS servers.</p>
<p>The generation is only present when the file is located on an ext2/3/4 filesystem. Using this call on other filesystem types will result in an error.</p>
<p>See &quot;guestfs_set_e2generation&quot;.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.17.31)</p> <h3>guestfs_get_e2label</h3>
<pre> char *
 guestfs_get_e2label (guestfs_h *g,
                      const char *device);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_vfs_label&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This returns the ext2/3/4 filesystem label of the filesystem on &quot;device&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.0.15)</p> <h3>guestfs_get_e2uuid</h3>
<pre> char *
 guestfs_get_e2uuid (guestfs_h *g,
                     const char *device);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_vfs_uuid&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This returns the ext2/3/4 filesystem UUID of the filesystem on &quot;device&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.0.15)</p> <h3>guestfs_get_hv</h3>
<pre> char *
 guestfs_get_hv (guestfs_h *g);
</pre>
<p>Return the current hypervisor binary.</p>
<p>If it wasn't set already, then this will return the default qemu binary name.</p>
<p>For some backends this may return an error if called before launch since it may not be possible to get the default hypervisor before the appliance is launched.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.23.17)</p> <h3>guestfs_get_identifier</h3>
<pre> const char *
 guestfs_get_identifier (guestfs_h *g);
</pre>
<p>Get the handle identifier. See &quot;guestfs_set_identifier&quot;.</p>
<p>This function returns a string, or NULL on error. The string is owned by the guest handle and must <i>not</i> be freed.</p>
<p>(Added in 1.31.14)</p> <h3>guestfs_get_libvirt_requested_credential_challenge</h3>
<pre> char *
 guestfs_get_libvirt_requested_credential_challenge (guestfs_h *g,
                                                     int index);
</pre>
<p>Get the challenge (provided by libvirt) for the &quot;index&quot;'th requested credential. If libvirt did not provide a challenge, this returns the empty string &quot;&quot;.</p>
<p>See &quot;LIBVIRT AUTHENTICATION&quot; for documentation and example code.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.19.52)</p> <h3>guestfs_get_libvirt_requested_credential_defresult</h3>
<pre> char *
 guestfs_get_libvirt_requested_credential_defresult (guestfs_h *g,
                                                     int index);
</pre>
<p>Get the default result (provided by libvirt) for the &quot;index&quot;'th requested credential. If libvirt did not provide a default result, this returns the empty string &quot;&quot;.</p>
<p>See &quot;LIBVIRT AUTHENTICATION&quot; for documentation and example code.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.19.52)</p> <h3>guestfs_get_libvirt_requested_credential_prompt</h3>
<pre> char *
 guestfs_get_libvirt_requested_credential_prompt (guestfs_h *g,
                                                  int index);
</pre>
<p>Get the prompt (provided by libvirt) for the &quot;index&quot;'th requested credential. If libvirt did not provide a prompt, this returns the empty string &quot;&quot;.</p>
<p>See &quot;LIBVIRT AUTHENTICATION&quot; for documentation and example code.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.19.52)</p> <h3>guestfs_get_libvirt_requested_credentials</h3>
<pre> char **
 guestfs_get_libvirt_requested_credentials (guestfs_h *g);
</pre>
<p>This should only be called during the event callback for events of type &quot;GUESTFS_EVENT_LIBVIRT_AUTH&quot;.</p>
<p>Return the list of credentials requested by libvirt. Possible values are a subset of the strings provided when you called &quot;guestfs_set_libvirt_supported_credentials&quot;.</p>
<p>See &quot;LIBVIRT AUTHENTICATION&quot; for documentation and example code.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.19.52)</p> <h3>guestfs_get_memsize</h3>
<pre> int
 guestfs_get_memsize (guestfs_h *g);
</pre>
<p>This gets the memory size in megabytes allocated to the hypervisor.</p>
<p>If &quot;guestfs_set_memsize&quot; was not called on this handle, and if &quot;LIBGUESTFS_MEMSIZE&quot; was not set, then this returns the compiled-in default value for memsize.</p>
<p>For more information on the architecture of libguestfs, see <b>guestfs</b>(3).</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.0.55)</p> <h3>guestfs_get_network</h3>
<pre> int
 guestfs_get_network (guestfs_h *g);
</pre>
<p>This returns the enable network flag.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.5.4)</p> <h3>guestfs_get_path</h3>
<pre> const char *
 guestfs_get_path (guestfs_h *g);
</pre>
<p>Return the current search path.</p>
<p>This is always non-NULL. If it wasn't set already, then this will return the default path.</p>
<p>This function returns a string, or NULL on error. The string is owned by the guest handle and must <i>not</i> be freed.</p>
<p>(Added in 0.3)</p> <h3>guestfs_get_pgroup</h3>
<pre> int
 guestfs_get_pgroup (guestfs_h *g);
</pre>
<p>This returns the process group flag.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.11.18)</p> <h3>guestfs_get_pid</h3>
<pre> int
 guestfs_get_pid (guestfs_h *g);
</pre>
<p>Return the process ID of the hypervisor. If there is no hypervisor running, then this will return an error.</p>
<p>This is an internal call used for debugging and testing.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.0.56)</p> <h3>guestfs_get_program</h3>
<pre> const char *
 guestfs_get_program (guestfs_h *g);
</pre>
<p>Get the program name. See &quot;guestfs_set_program&quot;.</p>
<p>This function returns a string, or NULL on error. The string is owned by the guest handle and must <i>not</i> be freed.</p>
<p>(Added in 1.21.29)</p> <h3>guestfs_get_qemu</h3>
<pre> const char *
 guestfs_get_qemu (guestfs_h *g);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_get_hv&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>Return the current hypervisor binary (usually qemu).</p>
<p>This is always non-NULL. If it wasn't set already, then this will return the default qemu binary name.</p>
<p>This function returns a string, or NULL on error. The string is owned by the guest handle and must <i>not</i> be freed.</p>
<p>(Added in 1.0.6)</p> <h3>guestfs_get_recovery_proc</h3>
<pre> int
 guestfs_get_recovery_proc (guestfs_h *g);
</pre>
<p>Return the recovery process enabled flag.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.0.77)</p> <h3>guestfs_get_selinux</h3>
<pre> int
 guestfs_get_selinux (guestfs_h *g);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_selinux_relabel&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This returns the current setting of the selinux flag which is passed to the appliance at boot time. See &quot;guestfs_set_selinux&quot;.</p>
<p>For more information on the architecture of libguestfs, see <b>guestfs</b>(3).</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.0.67)</p> <h3>guestfs_get_smp</h3>
<pre> int
 guestfs_get_smp (guestfs_h *g);
</pre>
<p>This returns the number of virtual CPUs assigned to the appliance.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.13.15)</p> <h3>guestfs_get_sockdir</h3>
<pre> char *
 guestfs_get_sockdir (guestfs_h *g);
</pre>
<p>Get the directory used by the handle to store temporary socket and PID files.</p>
<p>This is different from &quot;guestfs_get_tmpdir&quot;, as we need shorter paths for sockets (due to the limited buffers of filenames for UNIX sockets), and &quot;guestfs_get_tmpdir&quot; may be too long for them. Furthermore, sockets and PID files must be accessible to such background services started by libguestfs that may not have permission to access the temporary directory returned by &quot;guestfs_get_tmpdir&quot;.</p>
<p>The environment variable &quot;XDG_RUNTIME_DIR&quot; controls the default value: If &quot;XDG_RUNTIME_DIR&quot; is set, then that is the default. Else <i>/tmp</i> is the default.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.33.8)</p> <h3>guestfs_get_state</h3>
<pre> int
 guestfs_get_state (guestfs_h *g);
</pre>
<p>This returns the current state as an opaque integer. This is only useful for printing debug and internal error messages.</p>
<p>For more information on states, see <b>guestfs</b>(3).</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.0.2)</p> <h3>guestfs_get_tmpdir</h3>
<pre> char *
 guestfs_get_tmpdir (guestfs_h *g);
</pre>
<p>Get the directory used by the handle to store temporary files.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.19.58)</p> <h3>guestfs_get_trace</h3>
<pre> int
 guestfs_get_trace (guestfs_h *g);
</pre>
<p>Return the command trace flag.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.0.69)</p> <h3>guestfs_get_umask</h3>
<pre> int
 guestfs_get_umask (guestfs_h *g);
</pre>
<p>Return the current umask. By default the umask is 022 unless it has been set by calling &quot;guestfs_umask&quot;.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.3.4)</p> <h3>guestfs_get_verbose</h3>
<pre> int
 guestfs_get_verbose (guestfs_h *g);
</pre>
<p>This returns the verbose messages flag.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 0.3)</p> <h3>guestfs_getcon</h3>
<pre> char *
 guestfs_getcon (guestfs_h *g);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_selinux_relabel&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This gets the SELinux security context of the daemon.</p>
<p>See the documentation about SELINUX in <b>guestfs</b>(3), and &quot;guestfs_setcon&quot;</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>This function depends on the feature &quot;selinux&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.67)</p> <h3>guestfs_getxattr</h3>
<pre> char *
 guestfs_getxattr (guestfs_h *g,
                   const char *path,
                   const char *name,
                   size_t *size_r);
</pre>
<p>Get a single extended attribute from file &quot;path&quot; named &quot;name&quot;. This call follows symlinks. If you want to lookup an extended attribute for the symlink itself, use &quot;guestfs_lgetxattr&quot;.</p>
<p>Normally it is better to get all extended attributes from a file in one go by calling &quot;guestfs_getxattrs&quot;. However some Linux filesystem implementations are buggy and do not provide a way to list out attributes. For these filesystems (notably ntfs-3g) you have to know the names of the extended attributes you want in advance and call this function.</p>
<p>Extended attribute values are blobs of binary data. If there is no extended attribute named &quot;name&quot;, this returns an error.</p>
<p>See also: &quot;guestfs_getxattrs&quot;, &quot;guestfs_lgetxattr&quot;, <b><a href="/docs/linux/man/5-attr/">attr</a></b>(5).</p>
<p>This function returns a buffer, or NULL on error. The size of the returned buffer is written to *size_r. <i>The caller must free the returned buffer after use</i>.</p>
<p>This function depends on the feature &quot;linuxxattrs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.7.24)</p> <h3>guestfs_getxattrs</h3>
<pre> struct guestfs_xattr_list *
 guestfs_getxattrs (guestfs_h *g,
                    const char *path);
</pre>
<p>This call lists the extended attributes of the file or directory &quot;path&quot;.</p>
<p>At the system call level, this is a combination of the <b><a href="/docs/linux/man/2-listxattr/">listxattr</a></b>(2) and <b><a href="/docs/linux/man/2-getxattr/">getxattr</a></b>(2) calls.</p>
<p>See also: &quot;guestfs_lgetxattrs&quot;, <b><a href="/docs/linux/man/5-attr/">attr</a></b>(5).</p>
<p>This function returns a &quot;struct guestfs_xattr_list *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_xattr_list&quot;</i><i> after use</i>.</p>
<p>This function depends on the feature &quot;linuxxattrs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.59)</p> <h3>guestfs_glob_expand</h3>
<pre> char **
 guestfs_glob_expand (guestfs_h *g,
                      const char *pattern);
</pre>
<p>This function is provided for backwards compatibility with earlier versions of libguestfs. It simply calls &quot;guestfs_glob_expand_opts&quot; with no optional arguments.</p>
<p>(Added in 1.0.50)</p> <h3>guestfs_glob_expand_opts</h3>
<pre> char **
 guestfs_glob_expand_opts (guestfs_h *g,
                           const char *pattern,
                           ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_GLOB_EXPAND_OPTS_DIRECTORYSLASH, int directoryslash,
</pre>
<p>This command searches for all the pathnames matching &quot;pattern&quot; according to the wildcard expansion rules used by the shell.</p>
<p>If no paths match, then this returns an empty list (note: not an error).</p>
<p>It is just a wrapper around the C <b><a href="/docs/linux/man/3-glob/">glob</a></b>(3) function with flags &quot;GLOB_MARK|GLOB_BRACE&quot;. See that manual page for more details.</p>
<p>&quot;directoryslash&quot; controls whether use the &quot;GLOB_MARK&quot; flag for <b><a href="/docs/linux/man/3-glob/">glob</a></b>(3), and it defaults to true. It can be explicitly set as off to return no trailing slashes in filenames of directories.</p>
<p>Notice that there is no equivalent command for expanding a device name (eg. <i>/dev/sd*</i>). Use &quot;guestfs_list_devices&quot;, &quot;guestfs_list_partitions&quot; etc functions instead.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.0.50)</p> <h3>guestfs_glob_expand_opts_va</h3>
<pre> char **
 guestfs_glob_expand_opts_va (guestfs_h *g,
                              const char *pattern,
                              va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_glob_expand_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_glob_expand_opts_argv</h3>
<pre> char **
 guestfs_glob_expand_opts_argv (guestfs_h *g,
                                const char *pattern,
                                const struct guestfs_glob_expand_opts_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_glob_expand_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_grep</h3>
<pre> char **
 guestfs_grep (guestfs_h *g,
               const char *regex,
               const char *path);
</pre>
<p>This function is provided for backwards compatibility with earlier versions of libguestfs. It simply calls &quot;guestfs_grep_opts&quot; with no optional arguments.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_grep_opts</h3>
<pre> char **
 guestfs_grep_opts (guestfs_h *g,
                    const char *regex,
                    const char *path,
                    ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_GREP_OPTS_EXTENDED, int extended,
 GUESTFS_GREP_OPTS_FIXED, int fixed,
 GUESTFS_GREP_OPTS_INSENSITIVE, int insensitive,
 GUESTFS_GREP_OPTS_COMPRESSED, int compressed,
</pre>
<p>This calls the external <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1) program and returns the matching lines.</p>
<p>The optional flags are:</p>
<dl> 
<dt>&quot;extended&quot;</dt> 
<dd>Use extended regular expressions. This is the same as using the <i>-E</i> flag.</dd> 
<dt>&quot;fixed&quot;</dt> 
<dd>Match fixed (don't use regular expressions). This is the same as using the <i>-F</i> flag.</dd> 
<dt>&quot;insensitive&quot;</dt> 
<dd>Match case-insensitive. This is the same as using the <i>-i</i> flag.</dd> 
<dt>&quot;compressed&quot;</dt> 
<dd>Use <b><a href="/docs/linux/man/1-zgrep/">zgrep</a></b>(1) instead of <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1). This allows the input to be compress- or gzip-compressed.</dd>
</dl>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_grep_opts_va</h3>
<pre> char **
 guestfs_grep_opts_va (guestfs_h *g,
                       const char *regex,
                       const char *path,
                       va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_grep_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_grep_opts_argv</h3>
<pre> char **
 guestfs_grep_opts_argv (guestfs_h *g,
                         const char *regex,
                         const char *path,
                         const struct guestfs_grep_opts_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_grep_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_grepi</h3>
<pre> char **
 guestfs_grepi (guestfs_h *g,
                const char *regex,
                const char *path);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_grep&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This calls the external &quot;grep -i&quot; program and returns the matching lines.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_grub_install</h3>
<pre> int
 guestfs_grub_install (guestfs_h *g,
                       const char *root,
                       const char *device);
</pre>
<p>This command installs GRUB 1 (the Grand Unified Bootloader) on &quot;device&quot;, with the root directory being &quot;root&quot;.</p>
<p>Notes:</p>
<ul> <li>There is currently no way in the API to install grub2, which is used by most modern Linux guests. It is possible to run the grub2 command from the guest, although see the caveats in &quot;RUNNING COMMANDS&quot;.</li> <li>This uses <b><a href="/docs/linux/man/8-grub-install/">grub-install</a></b>(8) from the host. Unfortunately grub is not always compatible with itself, so this only works in rather narrow circumstances. Careful testing with each guest version is advisable.</li> <li>If grub-install reports the error &quot;No suitable drive was found in the generated device map.&quot; it may be that you need to create a <i>/boot/grub/device.map</i> file first that contains the mapping between grub device names and Linux device names. It is usually sufficient to create a file containing:  <pre> (hd0) /dev/vda
    </pre> <p>replacing <i>/dev/vda</i> with the name of the installation device.</p> </li>
</ul>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;grub&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.17)</p> <h3>guestfs_head</h3>
<pre> char **
 guestfs_head (guestfs_h *g,
               const char *path);
</pre>
<p>This command returns up to the first 10 lines of a file as a list of strings.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.0.54)</p> <h3>guestfs_head_n</h3>
<pre> char **
 guestfs_head_n (guestfs_h *g,
                 int nrlines,
                 const char *path);
</pre>
<p>If the parameter &quot;nrlines&quot; is a positive number, this returns the first &quot;nrlines&quot; lines of the file &quot;path&quot;.</p>
<p>If the parameter &quot;nrlines&quot; is a negative number, this returns lines from the file &quot;path&quot;, excluding the last &quot;nrlines&quot; lines.</p>
<p>If the parameter &quot;nrlines&quot; is zero, this returns an empty list.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.0.54)</p> <h3>guestfs_hexdump</h3>
<pre> char *
 guestfs_hexdump (guestfs_h *g,
                  const char *path);
</pre>
<p>This runs &quot;hexdump -C&quot; on the given &quot;path&quot;. The result is the human-readable, canonical hex dump of the file.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.0.22)</p> <h3>guestfs_hivex_close</h3>
<pre> int
 guestfs_hivex_close (guestfs_h *g);
</pre>
<p>Close the current hivex handle.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;hivex&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.35)</p> <h3>guestfs_hivex_commit</h3>
<pre> int
 guestfs_hivex_commit (guestfs_h *g,
                       const char *filename);
</pre>
<p>Commit (write) changes to the hive.</p>
<p>If the optional <i>filename</i> parameter is null, then the changes are written back to the same hive that was opened. If this is not null then they are written to the alternate filename given and the original hive is left untouched.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;hivex&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.35)</p> <h3>guestfs_hivex_node_add_child</h3>
<pre> int64_t
 guestfs_hivex_node_add_child (guestfs_h *g,
                               int64_t parent,
                               const char *name);
</pre>
<p>Add a child node to &quot;parent&quot; named &quot;name&quot;.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>On error this function returns -1.</p>
<p>This function depends on the feature &quot;hivex&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.35)</p> <h3>guestfs_hivex_node_children</h3>
<pre> struct guestfs_hivex_node_list *
 guestfs_hivex_node_children (guestfs_h *g,
                              int64_t nodeh);
</pre>
<p>Return the list of nodes which are subkeys of &quot;nodeh&quot;.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This function returns a &quot;struct guestfs_hivex_node_list *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_hivex_node_list&quot;</i><i> after use</i>.</p>
<p>This function depends on the feature &quot;hivex&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.35)</p> <h3>guestfs_hivex_node_delete_child</h3>
<pre> int
 guestfs_hivex_node_delete_child (guestfs_h *g,
                                  int64_t nodeh);
</pre>
<p>Delete &quot;nodeh&quot;, recursively if necessary.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;hivex&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.35)</p> <h3>guestfs_hivex_node_get_child</h3>
<pre> int64_t
 guestfs_hivex_node_get_child (guestfs_h *g,
                               int64_t nodeh,
                               const char *name);
</pre>
<p>Return the child of &quot;nodeh&quot; with the name &quot;name&quot;, if it exists. This can return 0 meaning the name was not found.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>On error this function returns -1.</p>
<p>This function depends on the feature &quot;hivex&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.35)</p> <h3>guestfs_hivex_node_get_value</h3>
<pre> int64_t
 guestfs_hivex_node_get_value (guestfs_h *g,
                               int64_t nodeh,
                               const char *key);
</pre>
<p>Return the value attached to &quot;nodeh&quot; which has the name &quot;key&quot;, if it exists. This can return 0 meaning the key was not found.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>On error this function returns -1.</p>
<p>This function depends on the feature &quot;hivex&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.35)</p> <h3>guestfs_hivex_node_name</h3>
<pre> char *
 guestfs_hivex_node_name (guestfs_h *g,
                          int64_t nodeh);
</pre>
<p>Return the name of &quot;nodeh&quot;.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>This function depends on the feature &quot;hivex&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.35)</p> <h3>guestfs_hivex_node_parent</h3>
<pre> int64_t
 guestfs_hivex_node_parent (guestfs_h *g,
                            int64_t nodeh);
</pre>
<p>Return the parent node of &quot;nodeh&quot;.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>On error this function returns -1.</p>
<p>This function depends on the feature &quot;hivex&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.35)</p> <h3>guestfs_hivex_node_set_value</h3>
<pre> int
 guestfs_hivex_node_set_value (guestfs_h *g,
                               int64_t nodeh,
                               const char *key,
                               int64_t t,
                               const char *val,
                               size_t val_size);
</pre>
<p>Set or replace a single value under the node &quot;nodeh&quot;. The &quot;key&quot; is the name, &quot;t&quot; is the type, and &quot;val&quot; is the data.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;hivex&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.35)</p> <h3>guestfs_hivex_node_values</h3>
<pre> struct guestfs_hivex_value_list *
 guestfs_hivex_node_values (guestfs_h *g,
                            int64_t nodeh);
</pre>
<p>Return the array of (key, datatype, data) tuples attached to &quot;nodeh&quot;.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This function returns a &quot;struct guestfs_hivex_value_list *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_hivex_value_list&quot;</i><i> after use</i>.</p>
<p>This function depends on the feature &quot;hivex&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.35)</p> <h3>guestfs_hivex_open</h3>
<pre> int
 guestfs_hivex_open (guestfs_h *g,
                     const char *filename,
                     ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_HIVEX_OPEN_VERBOSE, int verbose,
 GUESTFS_HIVEX_OPEN_DEBUG, int debug,
 GUESTFS_HIVEX_OPEN_WRITE, int write,
 GUESTFS_HIVEX_OPEN_UNSAFE, int unsafe,
</pre>
<p>Open the Windows Registry hive file named <i>filename</i>. If there was any previous hivex handle associated with this guestfs session, then it is closed.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;hivex&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.35)</p> <h3>guestfs_hivex_open_va</h3>
<pre> int
 guestfs_hivex_open_va (guestfs_h *g,
                        const char *filename,
                        va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_hivex_open&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_hivex_open_argv</h3>
<pre> int
 guestfs_hivex_open_argv (guestfs_h *g,
                          const char *filename,
                          const struct guestfs_hivex_open_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_hivex_open&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_hivex_root</h3>
<pre> int64_t
 guestfs_hivex_root (guestfs_h *g);
</pre>
<p>Return the root node of the hive.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>On error this function returns -1.</p>
<p>This function depends on the feature &quot;hivex&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.35)</p> <h3>guestfs_hivex_value_key</h3>
<pre> char *
 guestfs_hivex_value_key (guestfs_h *g,
                          int64_t valueh);
</pre>
<p>Return the key (name) field of a (key, datatype, data) tuple.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>This function depends on the feature &quot;hivex&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.35)</p> <h3>guestfs_hivex_value_string</h3>
<pre> char *
 guestfs_hivex_value_string (guestfs_h *g,
                             int64_t valueh);
</pre>
<p>This calls &quot;guestfs_hivex_value_value&quot; (which returns the data field from a hivex value tuple). It then assumes that the field is a UTF-16LE string and converts the result to UTF-8 (or if this is not possible, it returns an error).</p>
<p>This is useful for reading strings out of the Windows registry. However it is not foolproof because the registry is not strongly-typed and fields can contain arbitrary or unexpected data.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>This function depends on the feature &quot;hivex&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.37.22)</p> <h3>guestfs_hivex_value_type</h3>
<pre> int64_t
 guestfs_hivex_value_type (guestfs_h *g,
                           int64_t valueh);
</pre>
<p>Return the data type field from a (key, datatype, data) tuple.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>On error this function returns -1.</p>
<p>This function depends on the feature &quot;hivex&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.35)</p> <h3>guestfs_hivex_value_utf8</h3>
<pre> char *
 guestfs_hivex_value_utf8 (guestfs_h *g,
                           int64_t valueh);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_hivex_value_string&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This calls &quot;guestfs_hivex_value_value&quot; (which returns the data field from a hivex value tuple). It then assumes that the field is a UTF-16LE string and converts the result to UTF-8 (or if this is not possible, it returns an error).</p>
<p>This is useful for reading strings out of the Windows registry. However it is not foolproof because the registry is not strongly-typed and fields can contain arbitrary or unexpected data.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>This function depends on the feature &quot;hivex&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.35)</p> <h3>guestfs_hivex_value_value</h3>
<pre> char *
 guestfs_hivex_value_value (guestfs_h *g,
                            int64_t valueh,
                            size_t *size_r);
</pre>
<p>Return the data field of a (key, datatype, data) tuple.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>See also: &quot;guestfs_hivex_value_utf8&quot;.</p>
<p>This function returns a buffer, or NULL on error. The size of the returned buffer is written to *size_r. <i>The caller must free the returned buffer after use</i>.</p>
<p>This function depends on the feature &quot;hivex&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.35)</p> <h3>guestfs_initrd_cat</h3>
<pre> char *
 guestfs_initrd_cat (guestfs_h *g,
                     const char *initrdpath,
                     const char *filename,
                     size_t *size_r);
</pre>
<p>This command unpacks the file <i>filename</i> from the initrd file called <i>initrdpath</i>. The filename must be given <i>without</i> the initial <i>/</i> character.</p>
<p>For example, in guestfish you could use the following command to examine the boot script (usually called <i>/init</i>) contained in a Linux initrd or initramfs image:</p>

<pre> initrd-cat /boot/initrd-&lt;version&gt;.img init
</pre>
<p>See also &quot;guestfs_initrd_list&quot;.</p>
<p>This function returns a buffer, or NULL on error. The size of the returned buffer is written to *size_r. <i>The caller must free the returned buffer after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.0.84)</p> <h3>guestfs_initrd_list</h3>
<pre> char **
 guestfs_initrd_list (guestfs_h *g,
                      const char *path);
</pre>
<p>This command lists out files contained in an initrd.</p>
<p>The files are listed without any initial <i>/</i> character. The files are listed in the order they appear (not necessarily alphabetical). Directory names are listed as separate items.</p>
<p>Old Linux kernels (2.4 and earlier) used a compressed ext2 filesystem as initrd. We <i>only</i> support the newer initramfs format (compressed cpio files).</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.0.54)</p> <h3>guestfs_inotify_add_watch</h3>
<pre> int64_t
 guestfs_inotify_add_watch (guestfs_h *g,
                            const char *path,
                            int mask);
</pre>
<p>Watch &quot;path&quot; for the events listed in &quot;mask&quot;.</p>
<p>Note that if &quot;path&quot; is a directory then events within that directory are watched, but this does <i>not</i> happen recursively (in subdirectories).</p>
<p>Note for non-C or non-Linux callers: the inotify events are defined by the Linux kernel ABI and are listed in <i>/usr/include/sys/inotify.h</i>.</p>
<p>On error this function returns -1.</p>
<p>This function depends on the feature &quot;inotify&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_inotify_close</h3>
<pre> int
 guestfs_inotify_close (guestfs_h *g);
</pre>
<p>This closes the inotify handle which was previously opened by inotify_init. It removes all watches, throws away any pending events, and deallocates all resources.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;inotify&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_inotify_files</h3>
<pre> char **
 guestfs_inotify_files (guestfs_h *g);
</pre>
<p>This function is a helpful wrapper around &quot;guestfs_inotify_read&quot; which just returns a list of pathnames of objects that were touched. The returned pathnames are sorted and deduplicated.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>This function depends on the feature &quot;inotify&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_inotify_init</h3>
<pre> int
 guestfs_inotify_init (guestfs_h *g,
                       int maxevents);
</pre>
<p>This command creates a new inotify handle. The inotify subsystem can be used to notify events which happen to objects in the guest filesystem.</p>
<p>&quot;maxevents&quot; is the maximum number of events which will be queued up between calls to &quot;guestfs_inotify_read&quot; or &quot;guestfs_inotify_files&quot;. If this is passed as 0, then the kernel (or previously set) default is used. For Linux 2.6.29 the default was 16384 events. Beyond this limit, the kernel throws away events, but records the fact that it threw them away by setting a flag &quot;IN_Q_OVERFLOW&quot; in the returned structure list (see &quot;guestfs_inotify_read&quot;).</p>
<p>Before any events are generated, you have to add some watches to the internal watch list. See: &quot;guestfs_inotify_add_watch&quot; and &quot;guestfs_inotify_rm_watch&quot;.</p>
<p>Queued up events should be read periodically by calling &quot;guestfs_inotify_read&quot; (or &quot;guestfs_inotify_files&quot; which is just a helpful wrapper around &quot;guestfs_inotify_read&quot;). If you don't read the events out often enough then you risk the internal queue overflowing.</p>
<p>The handle should be closed after use by calling &quot;guestfs_inotify_close&quot;. This also removes any watches automatically.</p>
<p>See also <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7) for an overview of the inotify interface as exposed by the Linux kernel, which is roughly what we expose via libguestfs. Note that there is one global inotify handle per libguestfs instance.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;inotify&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_inotify_read</h3>
<pre> struct guestfs_inotify_event_list *
 guestfs_inotify_read (guestfs_h *g);
</pre>
<p>Return the complete queue of events that have happened since the previous read call.</p>
<p>If no events have happened, this returns an empty list.</p>
<p><i>Note</i>: In order to make sure that all events have been read, you must call this function repeatedly until it returns an empty list. The reason is that the call will read events up to the maximum appliance-to-host message size and leave remaining events in the queue.</p>
<p>This function returns a &quot;struct guestfs_inotify_event_list *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_inotify_event_list&quot;</i><i> after use</i>.</p>
<p>This function depends on the feature &quot;inotify&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_inotify_rm_watch</h3>
<pre> int
 guestfs_inotify_rm_watch (guestfs_h *g,
                           int wd);
</pre>
<p>Remove a previously defined inotify watch. See &quot;guestfs_inotify_add_watch&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;inotify&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_inspect_get_arch</h3>
<pre> char *
 guestfs_inspect_get_arch (guestfs_h *g,
                           const char *root);
</pre>
<p>This returns the architecture of the inspected operating system. The possible return values are listed under &quot;guestfs_file_architecture&quot;.</p>
<p>If the architecture could not be determined, then the string &quot;unknown&quot; is returned.</p>
<p>Please read &quot;INSPECTION&quot; for more details.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.5.3)</p> <h3>guestfs_inspect_get_build_id</h3>
<pre> char *
 guestfs_inspect_get_build_id (guestfs_h *g,
                               const char *root);
</pre>
<p>This returns the build ID of the system, or the string &quot;unknown&quot; if the system does not have a build ID.</p>
<p>For Windows, this gets the build number. Although it is returned as a string, it is (so far) always a number. See https://en.wikipedia.org/wiki/List_of_Microsoft_Windows_versions for some possible values.</p>
<p>For Linux, this returns the &quot;BUILD_ID&quot; string from <i>/etc/os-release</i>, although this is not often used.</p>
<p>Please read &quot;INSPECTION&quot; for more details.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.49.8)</p> <h3>guestfs_inspect_get_distro</h3>
<pre> char *
 guestfs_inspect_get_distro (guestfs_h *g,
                             const char *root);
</pre>
<p>This returns the distro (distribution) of the inspected operating system.</p>
<p>Currently defined distros are:</p>
<dl> 
<dt>&quot;alpinelinux&quot;</dt> 
<dd>Alpine Linux.</dd> 
<dt>&quot;altlinux&quot;</dt> 
<dd>ALT Linux.</dd> 
<dt>&quot;archlinux&quot;</dt> 
<dd>Arch Linux.</dd> 
<dt>&quot;buildroot&quot;</dt> 
<dd>Buildroot-derived distro, but not one we specifically recognize.</dd> 
<dt>&quot;centos&quot;</dt> 
<dd>CentOS.</dd> 
<dt>&quot;circle&quot;</dt> 
<dd>Circle Linux.</dd> 
<dt>&quot;cirros&quot;</dt> 
<dd>Cirros.</dd> 
<dt>&quot;coreos&quot;</dt> 
<dd>CoreOS.</dd> 
<dt>&quot;debian&quot;</dt> 
<dd>Debian.</dd> 
<dt>&quot;fedora&quot;</dt> 
<dd>Fedora.</dd> 
<dt>&quot;freebsd&quot;</dt> 
<dd>FreeBSD.</dd> 
<dt>&quot;freedos&quot;</dt> 
<dd>FreeDOS.</dd> 
<dt>&quot;frugalware&quot;</dt> 
<dd>Frugalware.</dd> 
<dt>&quot;gentoo&quot;</dt> 
<dd>Gentoo.</dd> 
<dt>&quot;kalilinux&quot;</dt> 
<dd>Kali Linux.</dd> 
<dt>&quot;kylin&quot;</dt> 
<dd>Kylin.</dd> 
<dt>&quot;linuxmint&quot;</dt> 
<dd>Linux Mint.</dd> 
<dt>&quot;mageia&quot;</dt> 
<dd>Mageia.</dd> 
<dt>&quot;mandriva&quot;</dt> 
<dd>Mandriva.</dd> 
<dt>&quot;meego&quot;</dt> 
<dd>MeeGo.</dd> 
<dt>&quot;msdos&quot;</dt> 
<dd>Microsoft DOS.</dd> 
<dt>&quot;neokylin&quot;</dt> 
<dd>NeoKylin.</dd> 
<dt>&quot;netbsd&quot;</dt> 
<dd>NetBSD.</dd> 
<dt>&quot;openbsd&quot;</dt> 
<dd>OpenBSD.</dd> 
<dt>&quot;openeuler&quot;</dt> 
<dd>openEuler.</dd> 
<dt>&quot;openmandriva&quot;</dt> 
<dd>OpenMandriva Lx.</dd> 
<dt>&quot;opensuse&quot;</dt> 
<dd>OpenSUSE.</dd> 
<dt>&quot;oraclelinux&quot;</dt> 
<dd>Oracle Linux.</dd> 
<dt>&quot;pardus&quot;</dt> 
<dd>Pardus.</dd> 
<dt>&quot;pldlinux&quot;</dt> 
<dd>PLD Linux.</dd> 
<dt>&quot;redhat-based&quot;</dt> 
<dd>Some Red Hat-derived distro.</dd> 
<dt>&quot;rhel&quot;</dt> 
<dd>Red Hat Enterprise Linux.</dd> 
<dt>&quot;rocky&quot;</dt> 
<dd>Rocky Linux.</dd> 
<dt>&quot;scientificlinux&quot;</dt> 
<dd>Scientific Linux.</dd> 
<dt>&quot;slackware&quot;</dt> 
<dd>Slackware.</dd> 
<dt>&quot;sles&quot;</dt> 
<dd>SuSE Linux Enterprise Server or Desktop.</dd> 
<dt>&quot;suse-based&quot;</dt> 
<dd>Some openSuSE-derived distro.</dd> 
<dt>&quot;ttylinux&quot;</dt> 
<dd>ttylinux.</dd> 
<dt>&quot;ubuntu&quot;</dt> 
<dd>Ubuntu.</dd> 
<dt>&quot;unknown&quot;</dt> 
<dd>The distro could not be determined.</dd> 
<dt>&quot;voidlinux&quot;</dt> 
<dd>Void Linux.</dd> 
<dt>&quot;windows&quot;</dt> 
<dd>Windows does not have distributions. This string is returned if the OS type is Windows.</dd>
</dl>
<p>Future versions of libguestfs may return other strings here. The caller should be prepared to handle any string.</p>
<p>Please read &quot;INSPECTION&quot; for more details.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.5.3)</p> <h3>guestfs_inspect_get_drive_mappings</h3>
<pre> char **
 guestfs_inspect_get_drive_mappings (guestfs_h *g,
                                     const char *root);
</pre>
<p>This call is useful for Windows which uses a primitive system of assigning drive letters (like <i>C:\</i>) to partitions. This inspection API examines the Windows Registry to find out how disks/partitions are mapped to drive letters, and returns a hash table as in the example below:</p>

<pre> C      =&gt;     /dev/vda2
 E      =&gt;     /dev/vdb1
 F      =&gt;     /dev/vdc1
</pre>
<p>Note that keys are drive letters. For Windows, the key is case insensitive and just contains the drive letter, without the customary colon separator character.</p>
<p>In future we may support other operating systems that also used drive letters, but the keys for those might not be case insensitive and might be longer than 1 character. For example in OS-9, hard drives were named &quot;h0&quot;, &quot;h1&quot; etc.</p>
<p>For Windows guests, currently only hard drive mappings are returned. Removable disks (eg. DVD-ROMs) are ignored.</p>
<p>For guests that do not use drive mappings, or if the drive mappings could not be determined, this returns an empty hash table.</p>
<p>Please read &quot;INSPECTION&quot; for more details. See also &quot;guestfs_inspect_get_mountpoints&quot;, &quot;guestfs_inspect_get_filesystems&quot;.</p>
<p>This function returns a NULL-terminated array of strings, or NULL if there was an error. The array of strings will always have length &quot;2n+1&quot;, where &quot;n&quot; keys and values alternate, followed by the trailing NULL entry. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.9.17)</p> <h3>guestfs_inspect_get_filesystems</h3>
<pre> char **
 guestfs_inspect_get_filesystems (guestfs_h *g,
                                  const char *root);
</pre>
<p>This returns a list of all the filesystems that we think are associated with this operating system. This includes the root filesystem, other ordinary filesystems, and non-mounted devices like swap partitions.</p>
<p>In the case of a multi-boot virtual machine, it is possible for a filesystem to be shared between operating systems.</p>
<p>Please read &quot;INSPECTION&quot; for more details. See also &quot;guestfs_inspect_get_mountpoints&quot;.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.5.3)</p> <h3>guestfs_inspect_get_format</h3>
<pre> char *
 guestfs_inspect_get_format (guestfs_h *g,
                             const char *root);
</pre>
<p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>Before libguestfs 1.38, there was some unreliable support for detecting installer CDs. This API would return:</p>
<dl> 
<dt>&quot;installed&quot;</dt> 
<dd>This is an installed operating system.</dd> 
<dt>&quot;installer&quot;</dt> 
<dd>The disk image being inspected is not an installed operating system, but a <i>bootable</i> install disk, live CD, or similar.</dd> 
<dt>&quot;unknown&quot;</dt> 
<dd>The format of this disk image is not known.</dd>
</dl>
<p>In libguestfs ≥ 1.38, this only returns &quot;installed&quot;. Use libosinfo directly to detect installer CDs.</p>
<p>Please read &quot;INSPECTION&quot; for more details.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.9.4)</p> <h3>guestfs_inspect_get_hostname</h3>
<pre> char *
 guestfs_inspect_get_hostname (guestfs_h *g,
                               const char *root);
</pre>
<p>This function returns the hostname of the operating system as found by inspection of the guest’s configuration files.</p>
<p>If the hostname could not be determined, then the string &quot;unknown&quot; is returned.</p>
<p>Please read &quot;INSPECTION&quot; for more details.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.7.9)</p> <h3>guestfs_inspect_get_icon</h3>
<pre> char *
 guestfs_inspect_get_icon (guestfs_h *g,
                           const char *root,
                           size_t *size_r,
                           ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_INSPECT_GET_ICON_FAVICON, int favicon,
 GUESTFS_INSPECT_GET_ICON_HIGHQUALITY, int highquality,
</pre>
<p>This function returns an icon corresponding to the inspected operating system. The icon is returned as a buffer containing a PNG image (re-encoded to PNG if necessary).</p>
<p>If it was not possible to get an icon this function returns a zero-length (non-NULL) buffer. <i>Callers must check for this case</i>.</p>
<p>Libguestfs will start by looking for a file called <i>/etc/favicon.png</i> or <i>C:\etc\favicon.png</i> and if it has the correct format, the contents of this file will be returned. You can disable favicons by passing the optional &quot;favicon&quot; boolean as false (default is true).</p>
<p>If finding the favicon fails, then we look in other places in the guest for a suitable icon.</p>
<p>If the optional &quot;highquality&quot; boolean is true then only high quality icons are returned, which means only icons of high resolution with an alpha channel. The default (false) is to return any icon we can, even if it is of substandard quality.</p>
<p>Notes:</p>
<ul> <li>Unlike most other inspection API calls, the guest’s disks must be mounted up before you call this, since it needs to read information from the guest filesystem during the call.</li> <li><b>Security:</b> The icon data comes from the untrusted guest, and should be treated with caution. PNG files have been known to contain exploits. Ensure that libpng (or other relevant libraries) are fully up to date before trying to process or display the icon.</li> <li>The PNG image returned can be any size. It might not be square. Libguestfs tries to return the largest, highest quality icon available. The application must scale the icon to the required size.</li> <li>Extracting icons from Windows guests requires the external <b><a href="/docs/linux/man/1-wrestool/">wrestool</a></b>(1) program from the &quot;icoutils&quot; package, and several programs (<b><a href="/docs/linux/man/1-bmptopnm/">bmptopnm</a></b>(1), <b><a href="/docs/linux/man/1-pnmtopng/">pnmtopng</a></b>(1), <b><a href="/docs/linux/man/1-pamcut/">pamcut</a></b>(1)) from the &quot;netpbm&quot; package. These must be installed separately.</li> <li>Operating system icons are usually trademarks. Seek legal advice before using trademarks in applications.</li>
</ul>
<p>This function returns a buffer, or NULL on error. The size of the returned buffer is written to *size_r. <i>The caller must free the returned buffer after use</i>.</p>
<p>(Added in 1.11.12)</p> <h3>guestfs_inspect_get_icon_va</h3>
<pre> char *
 guestfs_inspect_get_icon_va (guestfs_h *g,
                              const char *root,
                              size_t *size_r,
                              va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_inspect_get_icon&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_inspect_get_icon_argv</h3>
<pre> char *
 guestfs_inspect_get_icon_argv (guestfs_h *g,
                                const char *root,
                                size_t *size_r,
                                const struct guestfs_inspect_get_icon_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_inspect_get_icon&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_inspect_get_major_version</h3>
<pre> int
 guestfs_inspect_get_major_version (guestfs_h *g,
                                    const char *root);
</pre>
<p>This returns the major version number of the inspected operating system.</p>
<p>Windows uses a consistent versioning scheme which is <i>not</i> reflected in the popular public names used by the operating system. Notably the operating system known as &quot;Windows 7&quot; is really version 6.1 (ie. major = 6, minor = 1). You can find out the real versions corresponding to releases of Windows by consulting Wikipedia or MSDN.</p>
<p>If the version could not be determined, then 0 is returned.</p>
<p>Please read &quot;INSPECTION&quot; for more details.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.5.3)</p> <h3>guestfs_inspect_get_minor_version</h3>
<pre> int
 guestfs_inspect_get_minor_version (guestfs_h *g,
                                    const char *root);
</pre>
<p>This returns the minor version number of the inspected operating system.</p>
<p>If the version could not be determined, then 0 is returned.</p>
<p>Please read &quot;INSPECTION&quot; for more details. See also &quot;guestfs_inspect_get_major_version&quot;.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.5.3)</p> <h3>guestfs_inspect_get_mountpoints</h3>
<pre> char **
 guestfs_inspect_get_mountpoints (guestfs_h *g,
                                  const char *root);
</pre>
<p>This returns a hash of where we think the filesystems associated with this operating system should be mounted. Callers should note that this is at best an educated guess made by reading configuration files such as <i>/etc/fstab</i>. <i>In particular note</i> that this may return filesystems which are non-existent or not mountable and callers should be prepared to handle or ignore failures if they try to mount them.</p>
<p>Each element in the returned hashtable has a key which is the path of the mountpoint (eg. <i>/boot</i>) and a value which is the filesystem that would be mounted there (eg. <i>/dev/sda1</i>).</p>
<p>Non-mounted devices such as swap devices are <i>not</i> returned in this list.</p>
<p>For operating systems like Windows which still use drive letters, this call will only return an entry for the first drive &quot;mounted on&quot; <i>/</i>. For information about the mapping of drive letters to partitions, see &quot;guestfs_inspect_get_drive_mappings&quot;.</p>
<p>Please read &quot;INSPECTION&quot; for more details. See also &quot;guestfs_inspect_get_filesystems&quot;.</p>
<p>This function returns a NULL-terminated array of strings, or NULL if there was an error. The array of strings will always have length &quot;2n+1&quot;, where &quot;n&quot; keys and values alternate, followed by the trailing NULL entry. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.5.3)</p> <h3>guestfs_inspect_get_osinfo</h3>
<pre> char *
 guestfs_inspect_get_osinfo (guestfs_h *g,
                             const char *root);
</pre>
<p>This function returns a possible short ID for libosinfo corresponding to the guest.</p>
<p><i>Note:</i> The returned ID is only a guess by libguestfs, and nothing ensures that it actually exists in osinfo-db.</p>
<p>If no ID could not be determined, then the string &quot;unknown&quot; is returned.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.39.1)</p> <h3>guestfs_inspect_get_package_format</h3>
<pre> char *
 guestfs_inspect_get_package_format (guestfs_h *g,
                                     const char *root);
</pre>
<p>This function and &quot;guestfs_inspect_get_package_management&quot; return the package format and package management tool used by the inspected operating system. For example for Fedora these functions would return &quot;rpm&quot; (package format), and &quot;yum&quot; or &quot;dnf&quot; (package management).</p>
<p>This returns the string &quot;unknown&quot; if we could not determine the package format <i>or</i> if the operating system does not have a real packaging system (eg. Windows).</p>
<p>Possible strings include: &quot;rpm&quot;, &quot;deb&quot;, &quot;ebuild&quot;, &quot;pisi&quot;, &quot;pacman&quot;, &quot;pkgsrc&quot;, &quot;apk&quot;, &quot;xbps&quot;. Future versions of libguestfs may return other strings.</p>
<p>Please read &quot;INSPECTION&quot; for more details.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.7.5)</p> <h3>guestfs_inspect_get_package_management</h3>
<pre> char *
 guestfs_inspect_get_package_management (guestfs_h *g,
                                         const char *root);
</pre>
<p>&quot;guestfs_inspect_get_package_format&quot; and this function return the package format and package management tool used by the inspected operating system. For example for Fedora these functions would return &quot;rpm&quot; (package format), and &quot;yum&quot; or &quot;dnf&quot; (package management).</p>
<p>This returns the string &quot;unknown&quot; if we could not determine the package management tool <i>or</i> if the operating system does not have a real packaging system (eg. Windows).</p>
<p>Possible strings include: &quot;yum&quot;, &quot;dnf&quot;, &quot;up2date&quot;, &quot;apt&quot; (for all Debian derivatives), &quot;portage&quot;, &quot;pisi&quot;, &quot;pacman&quot;, &quot;urpmi&quot;, &quot;zypper&quot;, &quot;apk&quot;, &quot;xbps&quot;. Future versions of libguestfs may return other strings.</p>
<p>Please read &quot;INSPECTION&quot; for more details.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.7.5)</p> <h3>guestfs_inspect_get_product_name</h3>
<pre> char *
 guestfs_inspect_get_product_name (guestfs_h *g,
                                   const char *root);
</pre>
<p>This returns the product name of the inspected operating system. The product name is generally some freeform string which can be displayed to the user, but should not be parsed by programs.</p>
<p>If the product name could not be determined, then the string &quot;unknown&quot; is returned.</p>
<p>Please read &quot;INSPECTION&quot; for more details.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.5.3)</p> <h3>guestfs_inspect_get_product_variant</h3>
<pre> char *
 guestfs_inspect_get_product_variant (guestfs_h *g,
                                      const char *root);
</pre>
<p>This returns the product variant of the inspected operating system.</p>
<p>For Windows guests, this returns the contents of the Registry key &quot;HKLM\Software\Microsoft\Windows NT\CurrentVersion&quot; &quot;InstallationType&quot; which is usually a string such as &quot;Client&quot; or &quot;Server&quot; (other values are possible). This can be used to distinguish consumer and enterprise versions of Windows that have the same version number (for example, Windows 7 and Windows 2008 Server are both version 6.1, but the former is &quot;Client&quot; and the latter is &quot;Server&quot;).</p>
<p>For enterprise Linux guests, in future we intend this to return the product variant such as &quot;Desktop&quot;, &quot;Server&quot; and so on. But this is not implemented at present.</p>
<p>If the product variant could not be determined, then the string &quot;unknown&quot; is returned.</p>
<p>Please read &quot;INSPECTION&quot; for more details. See also &quot;guestfs_inspect_get_product_name&quot;, &quot;guestfs_inspect_get_major_version&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.9.13)</p> <h3>guestfs_inspect_get_roots</h3>
<pre> char **
 guestfs_inspect_get_roots (guestfs_h *g);
</pre>
<p>This function is a convenient way to get the list of root devices, as returned from a previous call to &quot;guestfs_inspect_os&quot;, but without redoing the whole inspection process.</p>
<p>This returns an empty list if either no root devices were found or the caller has not called &quot;guestfs_inspect_os&quot;.</p>
<p>Please read &quot;INSPECTION&quot; for more details.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.7.3)</p> <h3>guestfs_inspect_get_type</h3>
<pre> char *
 guestfs_inspect_get_type (guestfs_h *g,
                           const char *root);
</pre>
<p>This returns the type of the inspected operating system. Currently defined types are:</p>
<dl> 
<dt>&quot;linux&quot;</dt> 
<dd>Any Linux-based operating system.</dd> 
<dt>&quot;windows&quot;</dt> 
<dd>Any Microsoft Windows operating system.</dd> 
<dt>&quot;freebsd&quot;</dt> 
<dd>FreeBSD.</dd> 
<dt>&quot;netbsd&quot;</dt> 
<dd>NetBSD.</dd> 
<dt>&quot;openbsd&quot;</dt> 
<dd>OpenBSD.</dd> 
<dt>&quot;hurd&quot;</dt> 
<dd>GNU/Hurd.</dd> 
<dt>&quot;dos&quot;</dt> 
<dd>MS-DOS, FreeDOS and others.</dd> 
<dt>&quot;minix&quot;</dt> 
<dd>MINIX.</dd> 
<dt>&quot;unknown&quot;</dt> 
<dd>The operating system type could not be determined.</dd>
</dl>
<p>Future versions of libguestfs may return other strings here. The caller should be prepared to handle any string.</p>
<p>Please read &quot;INSPECTION&quot; for more details.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.5.3)</p> <h3>guestfs_inspect_get_windows_current_control_set</h3>
<pre> char *
 guestfs_inspect_get_windows_current_control_set (guestfs_h *g,
                                                  const char *root);
</pre>
<p>This returns the Windows CurrentControlSet of the inspected guest. The CurrentControlSet is a registry key name such as &quot;ControlSet001&quot;.</p>
<p>This call assumes that the guest is Windows and that the Registry could be examined by inspection. If this is not the case then an error is returned.</p>
<p>Please read &quot;INSPECTION&quot; for more details.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.9.17)</p> <h3>guestfs_inspect_get_windows_group_policy</h3>
<pre> int
 guestfs_inspect_get_windows_group_policy (guestfs_h *g,
                                           const char *root);
</pre>
<p>This returns true if the Windows guest has group policy. Group policy can interfere with device driver installation, preventing libguestfs features like driver injection from working.</p>
<p>Note that the presence of group policy is only an indication that there may be a problem with driver installation. As group policy is extremely complex and covers many different aspects of Windows configuration, and we make no attempt to parse it, presence of group policy should only raise a warning.</p>
<p>This call assumes that the guest is Windows and that the Registry could be examined by inspection. If this is not the case then an error is returned.</p>
<p>Please read &quot;INSPECTION&quot; for more details.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.57.6)</p> <h3>guestfs_inspect_get_windows_software_hive</h3>
<pre> char *
 guestfs_inspect_get_windows_software_hive (guestfs_h *g,
                                            const char *root);
</pre>
<p>This returns the path to the hive (binary Windows Registry file) corresponding to HKLM\SOFTWARE.</p>
<p>This call assumes that the guest is Windows and that the guest has a software hive file with the right name. If this is not the case then an error is returned. This call does not check that the hive is a valid Windows Registry hive.</p>
<p>You can use &quot;guestfs_hivex_open&quot; to read or write to the hive.</p>
<p>Please read &quot;INSPECTION&quot; for more details.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.35.26)</p> <h3>guestfs_inspect_get_windows_system_hive</h3>
<pre> char *
 guestfs_inspect_get_windows_system_hive (guestfs_h *g,
                                          const char *root);
</pre>
<p>This returns the path to the hive (binary Windows Registry file) corresponding to HKLM\SYSTEM.</p>
<p>This call assumes that the guest is Windows and that the guest has a system hive file with the right name. If this is not the case then an error is returned. This call does not check that the hive is a valid Windows Registry hive.</p>
<p>You can use &quot;guestfs_hivex_open&quot; to read or write to the hive.</p>
<p>Please read &quot;INSPECTION&quot; for more details.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.35.26)</p> <h3>guestfs_inspect_get_windows_systemroot</h3>
<pre> char *
 guestfs_inspect_get_windows_systemroot (guestfs_h *g,
                                         const char *root);
</pre>
<p>This returns the Windows systemroot of the inspected guest. The systemroot is a directory path such as <i>/WINDOWS</i>.</p>
<p>This call assumes that the guest is Windows and that the systemroot could be determined by inspection. If this is not the case then an error is returned.</p>
<p>Please read &quot;INSPECTION&quot; for more details.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.5.25)</p> <h3>guestfs_inspect_is_live</h3>
<pre> int
 guestfs_inspect_is_live (guestfs_h *g,
                          const char *root);
</pre>
<p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This is deprecated and always returns &quot;false&quot;.</p>
<p>Please read &quot;INSPECTION&quot; for more details.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.9.4)</p> <h3>guestfs_inspect_is_multipart</h3>
<pre> int
 guestfs_inspect_is_multipart (guestfs_h *g,
                               const char *root);
</pre>
<p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This is deprecated and always returns &quot;false&quot;.</p>
<p>Please read &quot;INSPECTION&quot; for more details.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.9.4)</p> <h3>guestfs_inspect_is_netinst</h3>
<pre> int
 guestfs_inspect_is_netinst (guestfs_h *g,
                             const char *root);
</pre>
<p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This is deprecated and always returns &quot;false&quot;.</p>
<p>Please read &quot;INSPECTION&quot; for more details.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.9.4)</p> <h3>guestfs_inspect_list_applications</h3>
<pre> struct guestfs_application_list *
 guestfs_inspect_list_applications (guestfs_h *g,
                                    const char *root);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_inspect_list_applications2&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>Return the list of applications installed in the operating system.</p>
<p><i>Note:</i> This call works differently from other parts of the inspection API. You have to call &quot;guestfs_inspect_os&quot;, then &quot;guestfs_inspect_get_mountpoints&quot;, then mount up the disks, before calling this. Listing applications is a significantly more difficult operation which requires access to the full filesystem. Also note that unlike the other &quot;guestfs_inspect_get_*&quot; calls which are just returning data cached in the libguestfs handle, this call actually reads parts of the mounted filesystems during the call.</p>
<p>This returns an empty list if the inspection code was not able to determine the list of applications.</p>
<p>The application structure contains the following fields:</p>
<dl> 
<dt>&quot;app_name&quot;</dt> 
<dd>The name of the application. For Linux guests, this is the package name.</dd> 
<dt>&quot;app_display_name&quot;</dt> 
<dd>The display name of the application, sometimes localized to the install language of the guest operating system. <p>If unavailable this is returned as an empty string &quot;&quot;. Callers needing to display something can use &quot;app_name&quot; instead.</p> </dd> 
<dt>&quot;app_epoch&quot;</dt> 
<dd>For package managers which use epochs, this contains the epoch of the package (an integer). If unavailable, this is returned as 0.</dd> 
<dt>&quot;app_version&quot;</dt> 
<dd>The version string of the application or package. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app_release&quot;</dt> 
<dd>The release string of the application or package, for package managers that use this. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app_install_path&quot;</dt> 
<dd>The installation path of the application (on operating systems such as Windows which use installation paths). This path is in the format used by the guest operating system, it is not a libguestfs path. <p>If unavailable this is returned as an empty string &quot;&quot;.</p> </dd> 
<dt>&quot;app_trans_path&quot;</dt> 
<dd>The install path translated into a libguestfs path. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app_publisher&quot;</dt> 
<dd>The name of the publisher of the application, for package managers that use this. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app_url&quot;</dt> 
<dd>The URL (eg. upstream URL) of the application. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app_source_package&quot;</dt> 
<dd>For packaging systems which support this, the name of the source package. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app_summary&quot;</dt> 
<dd>A short (usually one line) description of the application or package. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app_description&quot;</dt> 
<dd>A longer description of the application or package. If unavailable this is returned as an empty string &quot;&quot;.</dd>
</dl>
<p>Please read &quot;INSPECTION&quot; for more details.</p>
<p>This function returns a &quot;struct guestfs_application_list *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_application_list&quot;</i><i> after use</i>.</p>
<p>(Added in 1.7.8)</p> <h3>guestfs_inspect_list_applications2</h3>
<pre> struct guestfs_application2_list *
 guestfs_inspect_list_applications2 (guestfs_h *g,
                                     const char *root);
</pre>
<p>Return the list of applications installed in the operating system.</p>
<p><i>Note:</i> This call works differently from other parts of the inspection API. You have to call &quot;guestfs_inspect_os&quot;, then &quot;guestfs_inspect_get_mountpoints&quot;, then mount up the disks, before calling this. Listing applications is a significantly more difficult operation which requires access to the full filesystem. Also note that unlike the other &quot;guestfs_inspect_get_*&quot; calls which are just returning data cached in the libguestfs handle, this call actually reads parts of the mounted filesystems during the call.</p>
<p>This returns an empty list if the inspection code was not able to determine the list of applications.</p>
<p>The application structure contains the following fields:</p>
<dl> 
<dt>&quot;app2_name&quot;</dt> 
<dd>The name of the application. For Linux guests, this is the package name.</dd> 
<dt>&quot;app2_display_name&quot;</dt> 
<dd>The display name of the application, sometimes localized to the install language of the guest operating system. <p>If unavailable this is returned as an empty string &quot;&quot;. Callers needing to display something can use &quot;app2_name&quot; instead.</p> </dd> 
<dt>&quot;app2_epoch&quot;</dt> 
<dd>For package managers which use epochs, this contains the epoch of the package (an integer). If unavailable, this is returned as 0.</dd> 
<dt>&quot;app2_version&quot;</dt> 
<dd>The version string of the application or package. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app2_release&quot;</dt> 
<dd>The release string of the application or package, for package managers that use this. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app2_arch&quot;</dt> 
<dd>The architecture string of the application or package, for package managers that use this. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app2_install_path&quot;</dt> 
<dd>The installation path of the application (on operating systems such as Windows which use installation paths). This path is in the format used by the guest operating system, it is not a libguestfs path. <p>If unavailable this is returned as an empty string &quot;&quot;.</p> </dd> 
<dt>&quot;app2_trans_path&quot;</dt> 
<dd>The install path translated into a libguestfs path. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app2_publisher&quot;</dt> 
<dd>The name of the publisher of the application, for package managers that use this. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app2_url&quot;</dt> 
<dd>The URL (eg. upstream URL) of the application. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app2_source_package&quot;</dt> 
<dd>For packaging systems which support this, the name of the source package. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app2_summary&quot;</dt> 
<dd>A short (usually one line) description of the application or package. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app2_description&quot;</dt> 
<dd>A longer description of the application or package. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app2_class&quot;</dt> 
<dd>Classification or primary use of this application. Currently the only defined classification is &quot;antivirus&quot; for Windows antivirus software. If unknown this is returned as an empty string &quot;&quot;.</dd>
</dl>
<p>Please read &quot;INSPECTION&quot; for more details.</p>
<p>This function returns a &quot;struct guestfs_application2_list *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_application2_list&quot;</i><i> after use</i>.</p>
<p>(Added in 1.19.56)</p> <h3>guestfs_inspect_os</h3>
<pre> char **
 guestfs_inspect_os (guestfs_h *g);
</pre>
<p>This function uses other libguestfs functions and certain heuristics to inspect the disk(s) (usually disks belonging to a virtual machine), looking for operating systems.</p>
<p>The list returned is empty if no operating systems were found.</p>
<p>If one operating system was found, then this returns a list with a single element, which is the name of the root filesystem of this operating system. It is also possible for this function to return a list containing more than one element, indicating a dual-boot or multi-boot virtual machine, with each element being the root filesystem of one of the operating systems.</p>
<p>You can pass the root string(s) returned to other &quot;guestfs_inspect_get_*&quot; functions in order to query further information about each operating system, such as the name and version.</p>
<p>This function uses other libguestfs features such as &quot;guestfs_mount_ro&quot; and &quot;guestfs_umount_all&quot; in order to mount and unmount filesystems and look at the contents. This should be called with no disks currently mounted. The function may also use Augeas, so any existing Augeas handle will be closed.</p>
<p>This function cannot decrypt encrypted disks. The caller must do that first (supplying the necessary keys) if the disk is encrypted.</p>
<p>Please read &quot;INSPECTION&quot; for more details.</p>
<p>See also &quot;guestfs_list_filesystems&quot;.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.5.3)</p> <h3>guestfs_is_blockdev</h3>
<pre> int
 guestfs_is_blockdev (guestfs_h *g,
                      const char *path);
</pre>
<p>This function is provided for backwards compatibility with earlier versions of libguestfs. It simply calls &quot;guestfs_is_blockdev_opts&quot; with no optional arguments.</p>
<p>(Added in 1.5.10)</p> <h3>guestfs_is_blockdev_opts</h3>
<pre> int
 guestfs_is_blockdev_opts (guestfs_h *g,
                           const char *path,
                           ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_IS_BLOCKDEV_OPTS_FOLLOWSYMLINKS, int followsymlinks,
</pre>
<p>This returns &quot;true&quot; if and only if there is a block device with the given &quot;path&quot; name.</p>
<p>If the optional flag &quot;followsymlinks&quot; is true, then a symlink (or chain of symlinks) that ends with a block device also causes the function to return true.</p>
<p>This call only looks at files within the guest filesystem. Libguestfs partitions and block devices (eg. <i>/dev/sda</i>) cannot be used as the &quot;path&quot; parameter of this call.</p>
<p>See also &quot;guestfs_stat&quot;.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.5.10)</p> <h3>guestfs_is_blockdev_opts_va</h3>
<pre> int
 guestfs_is_blockdev_opts_va (guestfs_h *g,
                              const char *path,
                              va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_is_blockdev_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_is_blockdev_opts_argv</h3>
<pre> int
 guestfs_is_blockdev_opts_argv (guestfs_h *g,
                                const char *path,
                                const struct guestfs_is_blockdev_opts_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_is_blockdev_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_is_busy</h3>
<pre> int
 guestfs_is_busy (guestfs_h *g);
</pre>
<p>This always returns false. This function is deprecated with no replacement. Do not use this function.</p>
<p>For more information on states, see <b>guestfs</b>(3).</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.0.2)</p> <h3>guestfs_is_chardev</h3>
<pre> int
 guestfs_is_chardev (guestfs_h *g,
                     const char *path);
</pre>
<p>This function is provided for backwards compatibility with earlier versions of libguestfs. It simply calls &quot;guestfs_is_chardev_opts&quot; with no optional arguments.</p>
<p>(Added in 1.5.10)</p> <h3>guestfs_is_chardev_opts</h3>
<pre> int
 guestfs_is_chardev_opts (guestfs_h *g,
                          const char *path,
                          ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_IS_CHARDEV_OPTS_FOLLOWSYMLINKS, int followsymlinks,
</pre>
<p>This returns &quot;true&quot; if and only if there is a character device with the given &quot;path&quot; name.</p>
<p>If the optional flag &quot;followsymlinks&quot; is true, then a symlink (or chain of symlinks) that ends with a chardev also causes the function to return true.</p>
<p>See also &quot;guestfs_stat&quot;.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.5.10)</p> <h3>guestfs_is_chardev_opts_va</h3>
<pre> int
 guestfs_is_chardev_opts_va (guestfs_h *g,
                             const char *path,
                             va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_is_chardev_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_is_chardev_opts_argv</h3>
<pre> int
 guestfs_is_chardev_opts_argv (guestfs_h *g,
                               const char *path,
                               const struct guestfs_is_chardev_opts_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_is_chardev_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_is_config</h3>
<pre> int
 guestfs_is_config (guestfs_h *g);
</pre>
<p>This returns true iff this handle is being configured (in the &quot;CONFIG&quot; state).</p>
<p>For more information on states, see <b>guestfs</b>(3).</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.0.2)</p> <h3>guestfs_is_dir</h3>
<pre> int
 guestfs_is_dir (guestfs_h *g,
                 const char *path);
</pre>
<p>This function is provided for backwards compatibility with earlier versions of libguestfs. It simply calls &quot;guestfs_is_dir_opts&quot; with no optional arguments.</p>
<p>(Added in 0.8)</p> <h3>guestfs_is_dir_opts</h3>
<pre> int
 guestfs_is_dir_opts (guestfs_h *g,
                      const char *path,
                      ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_IS_DIR_OPTS_FOLLOWSYMLINKS, int followsymlinks,
</pre>
<p>This returns &quot;true&quot; if and only if there is a directory with the given &quot;path&quot; name. Note that it returns false for other objects like files.</p>
<p>If the optional flag &quot;followsymlinks&quot; is true, then a symlink (or chain of symlinks) that ends with a directory also causes the function to return true.</p>
<p>See also &quot;guestfs_stat&quot;.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 0.8)</p> <h3>guestfs_is_dir_opts_va</h3>
<pre> int
 guestfs_is_dir_opts_va (guestfs_h *g,
                         const char *path,
                         va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_is_dir_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_is_dir_opts_argv</h3>
<pre> int
 guestfs_is_dir_opts_argv (guestfs_h *g,
                           const char *path,
                           const struct guestfs_is_dir_opts_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_is_dir_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_is_fifo</h3>
<pre> int
 guestfs_is_fifo (guestfs_h *g,
                  const char *path);
</pre>
<p>This function is provided for backwards compatibility with earlier versions of libguestfs. It simply calls &quot;guestfs_is_fifo_opts&quot; with no optional arguments.</p>
<p>(Added in 1.5.10)</p> <h3>guestfs_is_fifo_opts</h3>
<pre> int
 guestfs_is_fifo_opts (guestfs_h *g,
                       const char *path,
                       ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_IS_FIFO_OPTS_FOLLOWSYMLINKS, int followsymlinks,
</pre>
<p>This returns &quot;true&quot; if and only if there is a FIFO (named pipe) with the given &quot;path&quot; name.</p>
<p>If the optional flag &quot;followsymlinks&quot; is true, then a symlink (or chain of symlinks) that ends with a FIFO also causes the function to return true.</p>
<p>See also &quot;guestfs_stat&quot;.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.5.10)</p> <h3>guestfs_is_fifo_opts_va</h3>
<pre> int
 guestfs_is_fifo_opts_va (guestfs_h *g,
                          const char *path,
                          va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_is_fifo_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_is_fifo_opts_argv</h3>
<pre> int
 guestfs_is_fifo_opts_argv (guestfs_h *g,
                            const char *path,
                            const struct guestfs_is_fifo_opts_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_is_fifo_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_is_file</h3>
<pre> int
 guestfs_is_file (guestfs_h *g,
                  const char *path);
</pre>
<p>This function is provided for backwards compatibility with earlier versions of libguestfs. It simply calls &quot;guestfs_is_file_opts&quot; with no optional arguments.</p>
<p>(Added in 0.8)</p> <h3>guestfs_is_file_opts</h3>
<pre> int
 guestfs_is_file_opts (guestfs_h *g,
                       const char *path,
                       ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_IS_FILE_OPTS_FOLLOWSYMLINKS, int followsymlinks,
</pre>
<p>This returns &quot;true&quot; if and only if there is a regular file with the given &quot;path&quot; name. Note that it returns false for other objects like directories.</p>
<p>If the optional flag &quot;followsymlinks&quot; is true, then a symlink (or chain of symlinks) that ends with a file also causes the function to return true.</p>
<p>See also &quot;guestfs_stat&quot;.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 0.8)</p> <h3>guestfs_is_file_opts_va</h3>
<pre> int
 guestfs_is_file_opts_va (guestfs_h *g,
                          const char *path,
                          va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_is_file_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_is_file_opts_argv</h3>
<pre> int
 guestfs_is_file_opts_argv (guestfs_h *g,
                            const char *path,
                            const struct guestfs_is_file_opts_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_is_file_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_is_launching</h3>
<pre> int
 guestfs_is_launching (guestfs_h *g);
</pre>
<p>This returns true iff this handle is launching the subprocess (in the &quot;LAUNCHING&quot; state).</p>
<p>For more information on states, see <b>guestfs</b>(3).</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.0.2)</p> <h3>guestfs_is_lv</h3>
<pre> int
 guestfs_is_lv (guestfs_h *g,
                const char *mountable);
</pre>
<p>This command tests whether &quot;mountable&quot; is a logical volume, and returns true iff this is the case.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.5.3)</p> <h3>guestfs_is_ready</h3>
<pre> int
 guestfs_is_ready (guestfs_h *g);
</pre>
<p>This returns true iff this handle is ready to accept commands (in the &quot;READY&quot; state).</p>
<p>For more information on states, see <b>guestfs</b>(3).</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.0.2)</p> <h3>guestfs_is_socket</h3>
<pre> int
 guestfs_is_socket (guestfs_h *g,
                    const char *path);
</pre>
<p>This function is provided for backwards compatibility with earlier versions of libguestfs. It simply calls &quot;guestfs_is_socket_opts&quot; with no optional arguments.</p>
<p>(Added in 1.5.10)</p> <h3>guestfs_is_socket_opts</h3>
<pre> int
 guestfs_is_socket_opts (guestfs_h *g,
                         const char *path,
                         ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_IS_SOCKET_OPTS_FOLLOWSYMLINKS, int followsymlinks,
</pre>
<p>This returns &quot;true&quot; if and only if there is a Unix domain socket with the given &quot;path&quot; name.</p>
<p>If the optional flag &quot;followsymlinks&quot; is true, then a symlink (or chain of symlinks) that ends with a socket also causes the function to return true.</p>
<p>See also &quot;guestfs_stat&quot;.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.5.10)</p> <h3>guestfs_is_socket_opts_va</h3>
<pre> int
 guestfs_is_socket_opts_va (guestfs_h *g,
                            const char *path,
                            va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_is_socket_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_is_socket_opts_argv</h3>
<pre> int
 guestfs_is_socket_opts_argv (guestfs_h *g,
                              const char *path,
                              const struct guestfs_is_socket_opts_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_is_socket_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_is_symlink</h3>
<pre> int
 guestfs_is_symlink (guestfs_h *g,
                     const char *path);
</pre>
<p>This returns &quot;true&quot; if and only if there is a symbolic link with the given &quot;path&quot; name.</p>
<p>See also &quot;guestfs_stat&quot;.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.5.10)</p> <h3>guestfs_is_whole_device</h3>
<pre> int
 guestfs_is_whole_device (guestfs_h *g,
                          const char *device);
</pre>
<p>This returns &quot;true&quot; if and only if &quot;device&quot; refers to a whole block device. That is, not a partition or a logical device.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.21.9)</p> <h3>guestfs_is_zero</h3>
<pre> int
 guestfs_is_zero (guestfs_h *g,
                  const char *path);
</pre>
<p>This returns true iff the file exists and the file is empty or it contains all zero bytes.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.11.8)</p> <h3>guestfs_is_zero_device</h3>
<pre> int
 guestfs_is_zero_device (guestfs_h *g,
                         const char *device);
</pre>
<p>This returns true iff the device exists and contains all zero bytes.</p>
<p>Note that for large devices this can take a long time to run.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.11.8)</p> <h3>guestfs_isoinfo</h3>
<pre> struct guestfs_isoinfo *
 guestfs_isoinfo (guestfs_h *g,
                  const char *isofile);
</pre>
<p>This is the same as &quot;guestfs_isoinfo_device&quot; except that it works for an ISO file located inside some other mounted filesystem. Note that in the common case where you have added an ISO file as a libguestfs device, you would <i>not</i> call this. Instead you would call &quot;guestfs_isoinfo_device&quot;.</p>
<p>This function returns a &quot;struct guestfs_isoinfo *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_isoinfo&quot;</i><i> after use</i>.</p>
<p>(Added in 1.17.19)</p> <h3>guestfs_isoinfo_device</h3>
<pre> struct guestfs_isoinfo *
 guestfs_isoinfo_device (guestfs_h *g,
                         const char *device);
</pre>
<p>&quot;device&quot; is an ISO device. This returns a struct of information read from the primary volume descriptor (the ISO equivalent of the superblock) of the device.</p>
<p>Usually it is more efficient to use the <b><a href="/docs/linux/man/1-isoinfo/">isoinfo</a></b>(1) command with the <i>-d</i> option on the host to analyze ISO files, instead of going through libguestfs.</p>
<p>For information on the primary volume descriptor fields, see https://wiki.osdev.org/ISO_9660#The_Primary_Volume_Descriptor</p>
<p>This function returns a &quot;struct guestfs_isoinfo *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_isoinfo&quot;</i><i> after use</i>.</p>
<p>(Added in 1.17.19)</p> <h3>guestfs_journal_close</h3>
<pre> int
 guestfs_journal_close (guestfs_h *g);
</pre>
<p>Close the journal handle.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;journal&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.23.11)</p> <h3>guestfs_journal_get</h3>
<pre> struct guestfs_xattr_list *
 guestfs_journal_get (guestfs_h *g);
</pre>
<p>Read the current journal entry. This returns all the fields in the journal as a set of &quot;(attrname, attrval)&quot; pairs. The &quot;attrname&quot; is the field name (a string).</p>
<p>The &quot;attrval&quot; is the field value (a binary blob, often but not always a string). Please note that &quot;attrval&quot; is a byte array, <i>not</i> a \0-terminated C string.</p>
<p>The length of data may be truncated to the data threshold (see: &quot;guestfs_journal_set_data_threshold&quot;, &quot;guestfs_journal_get_data_threshold&quot;).</p>
<p>If you set the data threshold to unlimited (0) then this call can read a journal entry of any size, ie. it is not limited by the libguestfs protocol.</p>
<p>This function returns a &quot;struct guestfs_xattr_list *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_xattr_list&quot;</i><i> after use</i>.</p>
<p>This function depends on the feature &quot;journal&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.23.11)</p> <h3>guestfs_journal_get_data_threshold</h3>
<pre> int64_t
 guestfs_journal_get_data_threshold (guestfs_h *g);
</pre>
<p>Get the current data threshold for reading journal entries. This is a hint to the journal that it may truncate data fields to this size when reading them (note also that it may not truncate them). If this returns 0, then the threshold is unlimited.</p>
<p>See also &quot;guestfs_journal_set_data_threshold&quot;.</p>
<p>On error this function returns -1.</p>
<p>This function depends on the feature &quot;journal&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.23.11)</p> <h3>guestfs_journal_get_realtime_usec</h3>
<pre> int64_t
 guestfs_journal_get_realtime_usec (guestfs_h *g);
</pre>
<p>Get the realtime (wallclock) timestamp of the current journal entry.</p>
<p>On error this function returns -1.</p>
<p>This function depends on the feature &quot;journal&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.27.18)</p> <h3>guestfs_journal_next</h3>
<pre> int
 guestfs_journal_next (guestfs_h *g);
</pre>
<p>Move to the next journal entry. You have to call this at least once after opening the handle before you are able to read data.</p>
<p>The returned boolean tells you if there are any more journal records to read. &quot;true&quot; means you can read the next record (eg. using &quot;guestfs_journal_get&quot;), and &quot;false&quot; means you have reached the end of the journal.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>This function depends on the feature &quot;journal&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.23.11)</p> <h3>guestfs_journal_open</h3>
<pre> int
 guestfs_journal_open (guestfs_h *g,
                       const char *directory);
</pre>
<p>Open the systemd journal located in <i>directory</i>. Any previously opened journal handle is closed.</p>
<p>The contents of the journal can be read using &quot;guestfs_journal_next&quot; and &quot;guestfs_journal_get&quot;.</p>
<p>After you have finished using the journal, you should close the handle by calling &quot;guestfs_journal_close&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;journal&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.23.11)</p> <h3>guestfs_journal_set_data_threshold</h3>
<pre> int
 guestfs_journal_set_data_threshold (guestfs_h *g,
                                     int64_t threshold);
</pre>
<p>Set the data threshold for reading journal entries. This is a hint to the journal that it may truncate data fields to this size when reading them (note also that it may not truncate them). If you set this to 0, then the threshold is unlimited.</p>
<p>See also &quot;guestfs_journal_get_data_threshold&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;journal&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.23.11)</p> <h3>guestfs_journal_skip</h3>
<pre> int64_t
 guestfs_journal_skip (guestfs_h *g,
                       int64_t skip);
</pre>
<p>Skip forwards (&quot;skip ≥ 0&quot;) or backwards (&quot;skip &lt; 0&quot;) in the journal.</p>
<p>The number of entries actually skipped is returned (note &quot;rskip ≥ 0&quot;). If this is not the same as the absolute value of the skip parameter (&quot;|skip|&quot;) you passed in then it means you have reached the end or the start of the journal.</p>
<p>On error this function returns -1.</p>
<p>This function depends on the feature &quot;journal&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.23.11)</p> <h3>guestfs_kill_subprocess</h3>
<pre> int
 guestfs_kill_subprocess (guestfs_h *g);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_shutdown&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This kills the hypervisor.</p>
<p>Do not call this. See: &quot;guestfs_shutdown&quot; instead.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.3)</p> <h3>guestfs_launch</h3>
<pre> int
 guestfs_launch (guestfs_h *g);
</pre>
<p>You should call this after configuring the handle (eg. adding drives) but before performing any actions.</p>
<p>Do not call &quot;guestfs_launch&quot; twice on the same handle. Although it will not give an error (for historical reasons), the precise behaviour when you do this is not well defined. Handles are very cheap to create, so create a new one for each launch.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>(Added in 0.3)</p> <h3>guestfs_lchown</h3>
<pre> int
 guestfs_lchown (guestfs_h *g,
                 int owner,
                 int group,
                 const char *path);
</pre>
<p>Change the file owner to &quot;owner&quot; and group to &quot;group&quot;. This is like &quot;guestfs_chown&quot; but if &quot;path&quot; is a symlink then the link itself is changed, not the target.</p>
<p>Only numeric uid and gid are supported. If you want to use names, you will need to locate and parse the password file yourself (Augeas support makes this relatively easy).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.77)</p> <h3>guestfs_ldmtool_create_all</h3>
<pre> int
 guestfs_ldmtool_create_all (guestfs_h *g);
</pre>
<p>This function scans all block devices looking for Windows dynamic disk volumes and partitions, and creates devices for any that were found.</p>
<p>Call &quot;guestfs_list_ldm_volumes&quot; and &quot;guestfs_list_ldm_partitions&quot; to return all devices.</p>
<p>Note that you <b>don't</b> normally need to call this explicitly, since it is done automatically at &quot;guestfs_launch&quot; time.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;ldm&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.20.0)</p> <h3>guestfs_ldmtool_diskgroup_disks</h3>
<pre> char **
 guestfs_ldmtool_diskgroup_disks (guestfs_h *g,
                                  const char *diskgroup);
</pre>
<p>Return the disks in a Windows dynamic disk group. The &quot;diskgroup&quot; parameter should be the GUID of a disk group, one element from the list returned by &quot;guestfs_ldmtool_scan&quot;.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>This function depends on the feature &quot;ldm&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.20.0)</p> <h3>guestfs_ldmtool_diskgroup_name</h3>
<pre> char *
 guestfs_ldmtool_diskgroup_name (guestfs_h *g,
                                 const char *diskgroup);
</pre>
<p>Return the name of a Windows dynamic disk group. The &quot;diskgroup&quot; parameter should be the GUID of a disk group, one element from the list returned by &quot;guestfs_ldmtool_scan&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>This function depends on the feature &quot;ldm&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.20.0)</p> <h3>guestfs_ldmtool_diskgroup_volumes</h3>
<pre> char **
 guestfs_ldmtool_diskgroup_volumes (guestfs_h *g,
                                    const char *diskgroup);
</pre>
<p>Return the volumes in a Windows dynamic disk group. The &quot;diskgroup&quot; parameter should be the GUID of a disk group, one element from the list returned by &quot;guestfs_ldmtool_scan&quot;.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>This function depends on the feature &quot;ldm&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.20.0)</p> <h3>guestfs_ldmtool_remove_all</h3>
<pre> int
 guestfs_ldmtool_remove_all (guestfs_h *g);
</pre>
<p>This is essentially the opposite of &quot;guestfs_ldmtool_create_all&quot;. It removes the device mapper mappings for all Windows dynamic disk volumes</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;ldm&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.20.0)</p> <h3>guestfs_ldmtool_scan</h3>
<pre> char **
 guestfs_ldmtool_scan (guestfs_h *g);
</pre>
<p>This function scans for Windows dynamic disks. It returns a list of identifiers (GUIDs) for all disk groups that were found. These identifiers can be passed to other &quot;guestfs_ldmtool_*&quot; functions.</p>
<p>This function scans all block devices. To scan a subset of block devices, call &quot;guestfs_ldmtool_scan_devices&quot; instead.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>This function depends on the feature &quot;ldm&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.20.0)</p> <h3>guestfs_ldmtool_scan_devices</h3>
<pre> char **
 guestfs_ldmtool_scan_devices (guestfs_h *g,
                               char *const *devices);
</pre>
<p>This function scans for Windows dynamic disks. It returns a list of identifiers (GUIDs) for all disk groups that were found. These identifiers can be passed to other &quot;guestfs_ldmtool_*&quot; functions.</p>
<p>The parameter &quot;devices&quot; is a list of block devices which are scanned. If this list is empty, all block devices are scanned.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>This function depends on the feature &quot;ldm&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.20.0)</p> <h3>guestfs_ldmtool_volume_hint</h3>
<pre> char *
 guestfs_ldmtool_volume_hint (guestfs_h *g,
                              const char *diskgroup,
                              const char *volume);
</pre>
<p>Return the hint field of the volume named &quot;volume&quot; in the disk group with GUID &quot;diskgroup&quot;. This may not be defined, in which case the empty string is returned. The hint field is often, though not always, the name of a Windows drive, eg. &quot;E:&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>This function depends on the feature &quot;ldm&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.20.0)</p> <h3>guestfs_ldmtool_volume_partitions</h3>
<pre> char **
 guestfs_ldmtool_volume_partitions (guestfs_h *g,
                                    const char *diskgroup,
                                    const char *volume);
</pre>
<p>Return the list of partitions in the volume named &quot;volume&quot; in the disk group with GUID &quot;diskgroup&quot;.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>This function depends on the feature &quot;ldm&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.20.0)</p> <h3>guestfs_ldmtool_volume_type</h3>
<pre> char *
 guestfs_ldmtool_volume_type (guestfs_h *g,
                              const char *diskgroup,
                              const char *volume);
</pre>
<p>Return the type of the volume named &quot;volume&quot; in the disk group with GUID &quot;diskgroup&quot;.</p>
<p>Possible volume types that can be returned here include: &quot;simple&quot;, &quot;spanned&quot;, &quot;striped&quot;, &quot;mirrored&quot;, &quot;raid5&quot;. Other types may also be returned.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>This function depends on the feature &quot;ldm&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.20.0)</p> <h3>guestfs_lgetxattr</h3>
<pre> char *
 guestfs_lgetxattr (guestfs_h *g,
                    const char *path,
                    const char *name,
                    size_t *size_r);
</pre>
<p>Get a single extended attribute from file &quot;path&quot; named &quot;name&quot;. If &quot;path&quot; is a symlink, then this call returns an extended attribute from the symlink.</p>
<p>Normally it is better to get all extended attributes from a file in one go by calling &quot;guestfs_getxattrs&quot;. However some Linux filesystem implementations are buggy and do not provide a way to list out attributes. For these filesystems (notably ntfs-3g) you have to know the names of the extended attributes you want in advance and call this function.</p>
<p>Extended attribute values are blobs of binary data. If there is no extended attribute named &quot;name&quot;, this returns an error.</p>
<p>See also: &quot;guestfs_lgetxattrs&quot;, &quot;guestfs_getxattr&quot;, <b><a href="/docs/linux/man/5-attr/">attr</a></b>(5).</p>
<p>This function returns a buffer, or NULL on error. The size of the returned buffer is written to *size_r. <i>The caller must free the returned buffer after use</i>.</p>
<p>This function depends on the feature &quot;linuxxattrs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.7.24)</p> <h3>guestfs_lgetxattrs</h3>
<pre> struct guestfs_xattr_list *
 guestfs_lgetxattrs (guestfs_h *g,
                     const char *path);
</pre>
<p>This is the same as &quot;guestfs_getxattrs&quot;, but if &quot;path&quot; is a symbolic link, then it returns the extended attributes of the link itself.</p>
<p>This function returns a &quot;struct guestfs_xattr_list *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_xattr_list&quot;</i><i> after use</i>.</p>
<p>This function depends on the feature &quot;linuxxattrs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.59)</p> <h3>guestfs_list_9p</h3>
<pre> char **
 guestfs_list_9p (guestfs_h *g);
</pre>
<p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This call does nothing and returns an error.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.11.12)</p> <h3>guestfs_list_devices</h3>
<pre> char **
 guestfs_list_devices (guestfs_h *g);
</pre>
<p>List all the block devices.</p>
<p>The full block device names are returned, eg. <i>/dev/sda</i>.</p>
<p>See also &quot;guestfs_list_filesystems&quot;.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 0.4)</p> <h3>guestfs_list_disk_labels</h3>
<pre> char **
 guestfs_list_disk_labels (guestfs_h *g);
</pre>
<p>If you add drives using the optional &quot;label&quot; parameter of &quot;guestfs_add_drive_opts&quot;, you can use this call to map between disk labels, and raw block device and partition names (like <i>/dev/sda</i> and <i>/dev/sda1</i>).</p>
<p>This returns a hashtable, where keys are the disk labels (<i>without</i> the <i>/dev/disk/guestfs</i> prefix), and the values are the full raw block device and partition names (eg. <i>/dev/sda</i> and <i>/dev/sda1</i>).</p>
<p>This function returns a NULL-terminated array of strings, or NULL if there was an error. The array of strings will always have length &quot;2n+1&quot;, where &quot;n&quot; keys and values alternate, followed by the trailing NULL entry. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.19.49)</p> <h3>guestfs_list_dm_devices</h3>
<pre> char **
 guestfs_list_dm_devices (guestfs_h *g);
</pre>
<p>List all device mapper devices.</p>
<p>The returned list contains <i>/dev/mapper/*</i> devices, eg. ones created by a previous call to &quot;guestfs_luks_open&quot;.</p>
<p>Device mapper devices which correspond to logical volumes are <i>not</i> returned in this list. Call &quot;guestfs_lvs&quot; if you want to list logical volumes.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.11.15)</p> <h3>guestfs_list_filesystems</h3>
<pre> char **
 guestfs_list_filesystems (guestfs_h *g);
</pre>
<p>This inspection command looks for filesystems on partitions, block devices and logical volumes, returning a list of &quot;mountables&quot; containing filesystems and their type.</p>
<p>The return value is a hash, where the keys are the devices containing filesystems, and the values are the filesystem types. For example:</p>

<pre> &quot;/dev/sda1&quot; =&gt; &quot;ntfs&quot;
 &quot;/dev/sda2&quot; =&gt; &quot;ext2&quot;
 &quot;/dev/vg_guest/lv_root&quot; =&gt; &quot;ext4&quot;
 &quot;/dev/vg_guest/lv_swap&quot; =&gt; &quot;swap&quot;
</pre>
<p>The key is not necessarily a block device. It may also be an opaque ‘mountable’ string which can be passed to &quot;guestfs_mount&quot;.</p>
<p>The value can have the special value &quot;unknown&quot;, meaning the content of the device is undetermined or empty. &quot;swap&quot; means a Linux swap partition.</p>
<p>In libguestfs ≤ 1.36 this command ran other libguestfs commands, which might have included &quot;guestfs_mount&quot; and &quot;guestfs_umount&quot;, and therefore you had to use this soon after launch and only when nothing else was mounted. This restriction is removed in libguestfs ≥ 1.38.</p>
<p>Not all of the filesystems returned will be mountable. In particular, swap partitions are returned in the list. Also this command does not check that each filesystem found is valid and mountable, and some filesystems might be mountable but require special options. Filesystems may not all belong to a single logical operating system (use &quot;guestfs_inspect_os&quot; to look for OSes).</p>
<p>This function returns a NULL-terminated array of strings, or NULL if there was an error. The array of strings will always have length &quot;2n+1&quot;, where &quot;n&quot; keys and values alternate, followed by the trailing NULL entry. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.5.15)</p> <h3>guestfs_list_ldm_partitions</h3>
<pre> char **
 guestfs_list_ldm_partitions (guestfs_h *g);
</pre>
<p>This function returns all Windows dynamic disk partitions that were found at launch time. It returns a list of device names.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>This function depends on the feature &quot;ldm&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.20.0)</p> <h3>guestfs_list_ldm_volumes</h3>
<pre> char **
 guestfs_list_ldm_volumes (guestfs_h *g);
</pre>
<p>This function returns all Windows dynamic disk volumes that were found at launch time. It returns a list of device names.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>This function depends on the feature &quot;ldm&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.20.0)</p> <h3>guestfs_list_md_devices</h3>
<pre> char **
 guestfs_list_md_devices (guestfs_h *g);
</pre>
<p>List all Linux md devices.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.15.4)</p> <h3>guestfs_list_partitions</h3>
<pre> char **
 guestfs_list_partitions (guestfs_h *g);
</pre>
<p>List all the partitions detected on all block devices.</p>
<p>The full partition device names are returned, eg. <i>/dev/sda1</i></p>
<p>This does not return logical volumes. For that you will need to call &quot;guestfs_lvs&quot;.</p>
<p>See also &quot;guestfs_list_filesystems&quot;.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 0.4)</p> <h3>guestfs_ll</h3>
<pre> char *
 guestfs_ll (guestfs_h *g,
             const char *directory);
</pre>
<p>List the files in <i>directory</i> (relative to the root directory, there is no cwd) in the format of &quot;ls -la&quot;.</p>
<p>This command is mostly useful for interactive sessions. It is <i>not</i> intended that you try to parse the output string.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 0.4)</p> <h3>guestfs_llz</h3>
<pre> char *
 guestfs_llz (guestfs_h *g,
              const char *directory);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_lgetxattrs&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>List the files in <i>directory</i> in the format of &quot;ls -laZ&quot;.</p>
<p>This command is mostly useful for interactive sessions. It is <i>not</i> intended that you try to parse the output string.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.17.6)</p> <h3>guestfs_ln</h3>
<pre> int
 guestfs_ln (guestfs_h *g,
             const char *target,
             const char *linkname);
</pre>
<p>This command creates a hard link.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_ln_f</h3>
<pre> int
 guestfs_ln_f (guestfs_h *g,
               const char *target,
               const char *linkname);
</pre>
<p>This command creates a hard link, removing the link &quot;linkname&quot; if it exists already.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_ln_s</h3>
<pre> int
 guestfs_ln_s (guestfs_h *g,
               const char *target,
               const char *linkname);
</pre>
<p>This command creates a symbolic link using the &quot;ln -s&quot; command.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_ln_sf</h3>
<pre> int
 guestfs_ln_sf (guestfs_h *g,
                const char *target,
                const char *linkname);
</pre>
<p>This command creates a symbolic link using the &quot;ln -sf&quot; command, The <i>-f</i> option removes the link (&quot;linkname&quot;) if it exists already.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_lremovexattr</h3>
<pre> int
 guestfs_lremovexattr (guestfs_h *g,
                       const char *xattr,
                       const char *path);
</pre>
<p>This is the same as &quot;guestfs_removexattr&quot;, but if &quot;path&quot; is a symbolic link, then it removes an extended attribute of the link itself.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;linuxxattrs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.59)</p> <h3>guestfs_ls</h3>
<pre> char **
 guestfs_ls (guestfs_h *g,
             const char *directory);
</pre>
<p>List the files in <i>directory</i> (relative to the root directory, there is no cwd). The &quot;.&quot; and &quot;..&quot; entries are not returned, but hidden files are shown.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 0.4)</p> <h3>guestfs_ls0</h3>
<pre> int
 guestfs_ls0 (guestfs_h *g,
              const char *dir,
              const char *filenames);
</pre>
<p>This specialized command is used to get a listing of the filenames in the directory &quot;dir&quot;. The list of filenames is written to the local file <i>filenames</i> (on the host).</p>
<p>In the output file, the filenames are separated by &quot;\0&quot; characters.</p>
<p>&quot;.&quot; and &quot;..&quot; are not returned. The filenames are not sorted.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.19.32)</p> <h3>guestfs_lsetxattr</h3>
<pre> int
 guestfs_lsetxattr (guestfs_h *g,
                    const char *xattr,
                    const char *val,
                    int vallen,
                    const char *path);
</pre>
<p>This is the same as &quot;guestfs_setxattr&quot;, but if &quot;path&quot; is a symbolic link, then it sets an extended attribute of the link itself.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;linuxxattrs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.59)</p> <h3>guestfs_lstat</h3>
<pre> struct guestfs_stat *
 guestfs_lstat (guestfs_h *g,
                const char *path);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_lstatns&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>Returns file information for the given &quot;path&quot;.</p>
<p>This is the same as &quot;guestfs_stat&quot; except that if &quot;path&quot; is a symbolic link, then the link is stat-ed, not the file it refers to.</p>
<p>This is the same as the <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2) system call.</p>
<p>This function returns a &quot;struct guestfs_stat *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_stat&quot;</i><i> after use</i>.</p>
<p>(Added in 1.9.2)</p> <h3>guestfs_lstatlist</h3>
<pre> struct guestfs_stat_list *
 guestfs_lstatlist (guestfs_h *g,
                    const char *path,
                    char *const *names);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_lstatnslist&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This call allows you to perform the &quot;guestfs_lstat&quot; operation on multiple files, where all files are in the directory &quot;path&quot;. &quot;names&quot; is the list of files from this directory.</p>
<p>On return you get a list of stat structs, with a one-to-one correspondence to the &quot;names&quot; list. If any name did not exist or could not be lstat'd, then the &quot;st_ino&quot; field of that structure is set to -1.</p>
<p>This call is intended for programs that want to efficiently list a directory contents without making many round-trips. See also &quot;guestfs_lxattrlist&quot; for a similarly efficient call for getting extended attributes.</p>
<p>This function returns a &quot;struct guestfs_stat_list *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_stat_list&quot;</i><i> after use</i>.</p>
<p>(Added in 1.0.77)</p> <h3>guestfs_lstatns</h3>
<pre> struct guestfs_statns *
 guestfs_lstatns (guestfs_h *g,
                  const char *path);
</pre>
<p>Returns file information for the given &quot;path&quot;.</p>
<p>This is the same as &quot;guestfs_statns&quot; except that if &quot;path&quot; is a symbolic link, then the link is stat-ed, not the file it refers to.</p>
<p>This is the same as the <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2) system call.</p>
<p>This function returns a &quot;struct guestfs_statns *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_statns&quot;</i><i> after use</i>.</p>
<p>(Added in 1.27.53)</p> <h3>guestfs_lstatnslist</h3>
<pre> struct guestfs_statns_list *
 guestfs_lstatnslist (guestfs_h *g,
                      const char *path,
                      char *const *names);
</pre>
<p>This call allows you to perform the &quot;guestfs_lstatns&quot; operation on multiple files, where all files are in the directory &quot;path&quot;. &quot;names&quot; is the list of files from this directory.</p>
<p>On return you get a list of stat structs, with a one-to-one correspondence to the &quot;names&quot; list. If any name did not exist or could not be lstat'd, then the &quot;st_ino&quot; field of that structure is set to -1.</p>
<p>This call is intended for programs that want to efficiently list a directory contents without making many round-trips. See also &quot;guestfs_lxattrlist&quot; for a similarly efficient call for getting extended attributes.</p>
<p>This function returns a &quot;struct guestfs_statns_list *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_statns_list&quot;</i><i> after use</i>.</p>
<p>(Added in 1.27.53)</p> <h3>guestfs_luks_add_key</h3>
<pre> int
 guestfs_luks_add_key (guestfs_h *g,
                       const char *device,
                       const char *key,
                       const char *newkey,
                       int keyslot);
</pre>
<p>This command adds a new key on LUKS device &quot;device&quot;. &quot;key&quot; is any existing key, and is used to access the device. &quot;newkey&quot; is the new key to add. &quot;keyslot&quot; is the key slot that will be replaced.</p>
<p>Note that if &quot;keyslot&quot; already contains a key, then this command will fail. You have to use &quot;guestfs_luks_kill_slot&quot; first to remove that key.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function takes a key or passphrase parameter which could contain sensitive material. Read the section &quot;KEYS AND PASSPHRASES&quot; for more information.</p>
<p>This function depends on the feature &quot;luks&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.5.2)</p> <h3>guestfs_luks_close</h3>
<pre> int
 guestfs_luks_close (guestfs_h *g,
                     const char *device);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_cryptsetup_close&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This closes a LUKS device that was created earlier by &quot;guestfs_luks_open&quot; or &quot;guestfs_luks_open_ro&quot;. The &quot;device&quot; parameter must be the name of the LUKS mapping device (ie. <i>/dev/mapper/mapname</i>) and <i>not</i> the name of the underlying block device.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;luks&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.5.1)</p> <h3>guestfs_luks_format</h3>
<pre> int
 guestfs_luks_format (guestfs_h *g,
                      const char *device,
                      const char *key,
                      int keyslot);
</pre>
<p>This command erases existing data on &quot;device&quot; and formats the device as a LUKS encrypted device. &quot;key&quot; is the initial key, which is added to key slot &quot;keyslot&quot;. (LUKS supports 8 key slots, numbered 0-7).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function takes a key or passphrase parameter which could contain sensitive material. Read the section &quot;KEYS AND PASSPHRASES&quot; for more information.</p>
<p>This function depends on the feature &quot;luks&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.5.2)</p> <h3>guestfs_luks_format_cipher</h3>
<pre> int
 guestfs_luks_format_cipher (guestfs_h *g,
                             const char *device,
                             const char *key,
                             int keyslot,
                             const char *cipher);
</pre>
<p>This command is the same as &quot;guestfs_luks_format&quot; but it also allows you to set the &quot;cipher&quot; used.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function takes a key or passphrase parameter which could contain sensitive material. Read the section &quot;KEYS AND PASSPHRASES&quot; for more information.</p>
<p>This function depends on the feature &quot;luks&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.5.2)</p> <h3>guestfs_luks_kill_slot</h3>
<pre> int
 guestfs_luks_kill_slot (guestfs_h *g,
                         const char *device,
                         const char *key,
                         int keyslot);
</pre>
<p>This command deletes the key in key slot &quot;keyslot&quot; from the encrypted LUKS device &quot;device&quot;. &quot;key&quot; must be one of the <i>other</i> keys.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function takes a key or passphrase parameter which could contain sensitive material. Read the section &quot;KEYS AND PASSPHRASES&quot; for more information.</p>
<p>This function depends on the feature &quot;luks&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.5.2)</p> <h3>guestfs_luks_open</h3>
<pre> int
 guestfs_luks_open (guestfs_h *g,
                    const char *device,
                    const char *key,
                    const char *mapname);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_cryptsetup_open&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command opens a block device which has been encrypted according to the Linux Unified Key Setup (LUKS) standard.</p>
<p>&quot;device&quot; is the encrypted block device or partition.</p>
<p>The caller must supply one of the keys associated with the LUKS block device, in the &quot;key&quot; parameter.</p>
<p>This creates a new block device called <i>/dev/mapper/mapname</i>. Reads and writes to this block device are decrypted from and encrypted to the underlying &quot;device&quot; respectively.</p>
<p>If this block device contains LVM volume groups, then calling &quot;guestfs_lvm_scan&quot; with the &quot;activate&quot; parameter &quot;true&quot; will make them visible.</p>
<p>Use &quot;guestfs_list_dm_devices&quot; to list all device mapper devices.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function takes a key or passphrase parameter which could contain sensitive material. Read the section &quot;KEYS AND PASSPHRASES&quot; for more information.</p>
<p>This function depends on the feature &quot;luks&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.5.1)</p> <h3>guestfs_luks_open_ro</h3>
<pre> int
 guestfs_luks_open_ro (guestfs_h *g,
                       const char *device,
                       const char *key,
                       const char *mapname);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_cryptsetup_open&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This is the same as &quot;guestfs_luks_open&quot; except that a read-only mapping is created.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function takes a key or passphrase parameter which could contain sensitive material. Read the section &quot;KEYS AND PASSPHRASES&quot; for more information.</p>
<p>This function depends on the feature &quot;luks&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.5.1)</p> <h3>guestfs_luks_uuid</h3>
<pre> char *
 guestfs_luks_uuid (guestfs_h *g,
                    const char *device);
</pre>
<p>This returns the UUID of the LUKS device &quot;device&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>This function depends on the feature &quot;luks&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.41.9)</p> <h3>guestfs_lvcreate</h3>
<pre> int
 guestfs_lvcreate (guestfs_h *g,
                   const char *logvol,
                   const char *volgroup,
                   int mbytes);
</pre>
<p>This creates an LVM logical volume called &quot;logvol&quot; on the volume group &quot;volgroup&quot;, with &quot;size&quot; megabytes.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 0.8)</p> <h3>guestfs_lvcreate_free</h3>
<pre> int
 guestfs_lvcreate_free (guestfs_h *g,
                        const char *logvol,
                        const char *volgroup,
                        int percent);
</pre>
<p>Create an LVM logical volume called <i>/dev/volgroup/logvol</i>, using approximately &quot;percent&quot; % of the free space remaining in the volume group. Most usefully, when &quot;percent&quot; is 100 this will create the largest possible LV.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.17.18)</p> <h3>guestfs_lvm_canonical_lv_name</h3>
<pre> char *
 guestfs_lvm_canonical_lv_name (guestfs_h *g,
                                const char *lvname);
</pre>
<p>This converts alternative naming schemes for LVs that you might find to the canonical name. For example, <i>/dev/mapper/VG-LV</i> is converted to <i>/dev/VG/LV</i>.</p>
<p>This command returns an error if the &quot;lvname&quot; parameter does not refer to a logical volume. In this case errno will be set to &quot;EINVAL&quot;.</p>
<p>See also &quot;guestfs_is_lv&quot;, &quot;guestfs_canonical_device_name&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.5.24)</p> <h3>guestfs_lvm_clear_filter</h3>
<pre> int
 guestfs_lvm_clear_filter (guestfs_h *g);
</pre>
<p>This undoes the effect of &quot;guestfs_lvm_set_filter&quot;. LVM will be able to see every block device.</p>
<p>This command also clears the LVM cache and performs a volume group scan.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.5.1)</p> <h3>guestfs_lvm_remove_all</h3>
<pre> int
 guestfs_lvm_remove_all (guestfs_h *g);
</pre>
<p>This command removes all LVM logical volumes, volume groups and physical volumes.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 0.8)</p> <h3>guestfs_lvm_scan</h3>
<pre> int
 guestfs_lvm_scan (guestfs_h *g,
                   int activate);
</pre>
<p>This scans all block devices and rebuilds the list of LVM physical volumes, volume groups and logical volumes.</p>
<p>If the &quot;activate&quot; parameter is &quot;true&quot; then newly found volume groups and logical volumes are activated, meaning the LV <i>/dev/VG/LV</i> devices become visible.</p>
<p>When a libguestfs handle is launched it scans for existing devices, so you do not normally need to use this API. However it is useful when you have added a new device or deleted an existing device (such as when the &quot;guestfs_luks_open&quot; API is used).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.39.8)</p> <h3>guestfs_lvm_set_filter</h3>
<pre> int
 guestfs_lvm_set_filter (guestfs_h *g,
                         char *const *devices);
</pre>
<p>This sets the LVM device filter so that LVM will only be able to &quot;see&quot; the block devices in the list &quot;devices&quot;, and will ignore all other attached block devices.</p>
<p>Where disk image(s) contain duplicate PVs or VGs, this command is useful to get LVM to ignore the duplicates, otherwise LVM can get confused. Note also there are two types of duplication possible: either cloned PVs/VGs which have identical UUIDs; or VGs that are not cloned but just happen to have the same name. In normal operation you cannot create this situation, but you can do it outside LVM, eg. by cloning disk images or by bit twiddling inside the LVM metadata.</p>
<p>This command also clears the LVM cache and performs a volume group scan.</p>
<p>You can filter whole block devices or individual partitions.</p>
<p>You cannot use this if any VG is currently in use (eg. contains a mounted filesystem), even if you are not filtering out that VG.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.5.1)</p> <h3>guestfs_lvremove</h3>
<pre> int
 guestfs_lvremove (guestfs_h *g,
                   const char *device);
</pre>
<p>Remove an LVM logical volume &quot;device&quot;, where &quot;device&quot; is the path to the LV, such as <i>/dev/VG/LV</i>.</p>
<p>You can also remove all LVs in a volume group by specifying the VG name, <i>/dev/VG</i>.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.13)</p> <h3>guestfs_lvrename</h3>
<pre> int
 guestfs_lvrename (guestfs_h *g,
                   const char *logvol,
                   const char *newlogvol);
</pre>
<p>Rename a logical volume &quot;logvol&quot; with the new name &quot;newlogvol&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.83)</p> <h3>guestfs_lvresize</h3>
<pre> int
 guestfs_lvresize (guestfs_h *g,
                   const char *device,
                   int mbytes);
</pre>
<p>This resizes (expands or shrinks) an existing LVM logical volume to &quot;mbytes&quot;. When reducing, data in the reduced part is lost.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.27)</p> <h3>guestfs_lvresize_free</h3>
<pre> int
 guestfs_lvresize_free (guestfs_h *g,
                        const char *lv,
                        int percent);
</pre>
<p>This expands an existing logical volume &quot;lv&quot; so that it fills &quot;pc&quot; % of the remaining free space in the volume group. Commonly you would call this with pc = 100 which expands the logical volume as much as possible, using all remaining free space in the volume group.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.3.3)</p> <h3>guestfs_lvs</h3>
<pre> char **
 guestfs_lvs (guestfs_h *g);
</pre>
<p>List all the logical volumes detected. This is the equivalent of the <b><a href="/docs/linux/man/8-lvs/">lvs</a></b>(8) command.</p>
<p>This returns a list of the logical volume device names (eg. <i>/dev/VolGroup00/LogVol00</i>).</p>
<p>See also &quot;guestfs_lvs_full&quot;, &quot;guestfs_list_filesystems&quot;.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 0.4)</p> <h3>guestfs_lvs_full</h3>
<pre> struct guestfs_lvm_lv_list *
 guestfs_lvs_full (guestfs_h *g);
</pre>
<p>List all the logical volumes detected. This is the equivalent of the <b><a href="/docs/linux/man/8-lvs/">lvs</a></b>(8) command. The &quot;full&quot; version includes all fields.</p>
<p>This function returns a &quot;struct guestfs_lvm_lv_list *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_lvm_lv_list&quot;</i><i> after use</i>.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 0.4)</p> <h3>guestfs_lvuuid</h3>
<pre> char *
 guestfs_lvuuid (guestfs_h *g,
                 const char *device);
</pre>
<p>This command returns the UUID of the LVM LV &quot;device&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.0.87)</p> <h3>guestfs_lxattrlist</h3>
<pre> struct guestfs_xattr_list *
 guestfs_lxattrlist (guestfs_h *g,
                     const char *path,
                     char *const *names);
</pre>
<p>This call allows you to get the extended attributes of multiple files, where all files are in the directory &quot;path&quot;. &quot;names&quot; is the list of files from this directory.</p>
<p>On return you get a flat list of xattr structs which must be interpreted sequentially. The first xattr struct always has a zero-length &quot;attrname&quot;. &quot;attrval&quot; in this struct is zero-length to indicate there was an error doing &quot;guestfs_lgetxattr&quot; for this file, <i>or</i> is a C string which is a decimal number (the number of following attributes for this file, which could be &quot;0&quot;). Then after the first xattr struct are the zero or more attributes for the first named file. This repeats for the second and subsequent files.</p>
<p>This call is intended for programs that want to efficiently list a directory contents without making many round-trips. See also &quot;guestfs_lstatlist&quot; for a similarly efficient call for getting standard stats.</p>
<p>This function returns a &quot;struct guestfs_xattr_list *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_xattr_list&quot;</i><i> after use</i>.</p>
<p>This function depends on the feature &quot;linuxxattrs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.77)</p> <h3>guestfs_max_disks</h3>
<pre> int
 guestfs_max_disks (guestfs_h *g);
</pre>
<p>Return the maximum number of disks that may be added to a handle (eg. by &quot;guestfs_add_drive_opts&quot; and similar calls).</p>
<p>This function was added in libguestfs 1.19.7. In previous versions of libguestfs the limit was 25.</p>
<p>See &quot;MAXIMUM NUMBER OF DISKS&quot; for additional information on this topic.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.19.7)</p> <h3>guestfs_md_create</h3>
<pre> int
 guestfs_md_create (guestfs_h *g,
                    const char *name,
                    char *const *devices,
                    ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_MD_CREATE_MISSINGBITMAP, int64_t missingbitmap,
 GUESTFS_MD_CREATE_NRDEVICES, int nrdevices,
 GUESTFS_MD_CREATE_SPARE, int spare,
 GUESTFS_MD_CREATE_CHUNK, int64_t chunk,
 GUESTFS_MD_CREATE_LEVEL, const char *level,
</pre>
<p>Create a Linux md (RAID) device named &quot;name&quot; on the devices in the list &quot;devices&quot;.</p>
<p>The optional parameters are:</p>
<dl> 
<dt>&quot;missingbitmap&quot;</dt> 
<dd>A bitmap of missing devices. If a bit is set it means that a missing device is added to the array. The least significant bit corresponds to the first device in the array. <p>As examples:</p> <p>If &quot;devices = [&quot;/dev/sda&quot;]&quot; and &quot;missingbitmap = 0x1&quot; then the resulting array would be &quot;[&lt;missing&gt;, &quot;/dev/sda&quot;]&quot;.</p> <p>If &quot;devices = [&quot;/dev/sda&quot;]&quot; and &quot;missingbitmap = 0x2&quot; then the resulting array would be &quot;[&quot;/dev/sda&quot;, &lt;missing&gt;]&quot;.</p> <p>This defaults to 0 (no missing devices).</p> <p>The length of &quot;devices&quot; + the number of bits set in &quot;missingbitmap&quot; must equal &quot;nrdevices&quot; + &quot;spare&quot;.</p> </dd> 
<dt>&quot;nrdevices&quot;</dt> 
<dd>The number of active RAID devices. <p>If not set, this defaults to the length of &quot;devices&quot; plus the number of bits set in &quot;missingbitmap&quot;.</p> </dd> 
<dt>&quot;spare&quot;</dt> 
<dd>The number of spare devices. <p>If not set, this defaults to 0.</p> </dd> 
<dt>&quot;chunk&quot;</dt> 
<dd>The chunk size in bytes. <p>The &quot;chunk&quot; parameter does not make sense, and should not be specified, when &quot;level&quot; is &quot;raid1&quot; (which is the default; see below).</p> </dd> 
<dt>&quot;level&quot;</dt> 
<dd>The RAID level, which can be one of: &quot;linear&quot;, &quot;raid0&quot;, 0, &quot;stripe&quot;, &quot;raid1&quot;, 1, &quot;mirror&quot;, &quot;raid4&quot;, 4, &quot;raid5&quot;, 5, &quot;raid6&quot;, 6, &quot;raid10&quot;, 10. Some of these are synonymous, and more levels may be added in future. <p>If not set, this defaults to &quot;raid1&quot;.</p> </dd>
</dl>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;mdadm&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.15.6)</p> <h3>guestfs_md_create_va</h3>
<pre> int
 guestfs_md_create_va (guestfs_h *g,
                       const char *name,
                       char *const *devices,
                       va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_md_create&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_md_create_argv</h3>
<pre> int
 guestfs_md_create_argv (guestfs_h *g,
                         const char *name,
                         char *const *devices,
                         const struct guestfs_md_create_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_md_create&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_md_detail</h3>
<pre> char **
 guestfs_md_detail (guestfs_h *g,
                    const char *md);
</pre>
<p>This command exposes the output of &quot;mdadm -DY &lt;md&gt;&quot;. The following fields are usually present in the returned hash. Other fields may also be present.</p>
<dl> 
<dt>&quot;level&quot;</dt> 
<dd>The raid level of the MD device.</dd> 
<dt>&quot;devices&quot;</dt> 
<dd>The number of underlying devices in the MD device.</dd> 
<dt>&quot;metadata&quot;</dt> 
<dd>The metadata version used.</dd> 
<dt>&quot;uuid&quot;</dt> 
<dd>The UUID of the MD device.</dd> 
<dt>&quot;name&quot;</dt> 
<dd>The name of the MD device.</dd>
</dl>
<p>This function returns a NULL-terminated array of strings, or NULL if there was an error. The array of strings will always have length &quot;2n+1&quot;, where &quot;n&quot; keys and values alternate, followed by the trailing NULL entry. <i>The caller must free the strings and the array after use</i>.</p>
<p>This function depends on the feature &quot;mdadm&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.15.6)</p> <h3>guestfs_md_stat</h3>
<pre> struct guestfs_mdstat_list *
 guestfs_md_stat (guestfs_h *g,
                  const char *md);
</pre>
<p>This call returns a list of the underlying devices which make up the single software RAID array device &quot;md&quot;.</p>
<p>To get a list of software RAID devices, call &quot;guestfs_list_md_devices&quot;.</p>
<p>Each structure returned corresponds to one device along with additional status information:</p>
<dl> 
<dt>&quot;mdstat_device&quot;</dt> 
<dd>The name of the underlying device.</dd> 
<dt>&quot;mdstat_index&quot;</dt> 
<dd>The index of this device within the array.</dd> 
<dt>&quot;mdstat_flags&quot;</dt> 
<dd>Flags associated with this device. This is a string containing (in no specific order) zero or more of the following flags:</dd>
</dl> <dl> 
<dt>&quot;W&quot;</dt> 
<dd>write-mostly</dd> 
<dt>&quot;F&quot;</dt> 
<dd>device is faulty</dd> 
<dt>&quot;S&quot;</dt> 
<dd>device is a RAID spare</dd> 
<dt>&quot;R&quot;</dt> 
<dd>replacement</dd>
</dl> 
<p>This function returns a &quot;struct guestfs_mdstat_list *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_mdstat_list&quot;</i><i> after use</i>.</p>
<p>This function depends on the feature &quot;mdadm&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.17.21)</p> <h3>guestfs_md_stop</h3>
<pre> int
 guestfs_md_stop (guestfs_h *g,
                  const char *md);
</pre>
<p>This command deactivates the MD array named &quot;md&quot;. The device is stopped, but it is not destroyed or zeroed.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;mdadm&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.15.6)</p> <h3>guestfs_mkdir</h3>
<pre> int
 guestfs_mkdir (guestfs_h *g,
                const char *path);
</pre>
<p>Create a directory named &quot;path&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.8)</p> <h3>guestfs_mkdir_mode</h3>
<pre> int
 guestfs_mkdir_mode (guestfs_h *g,
                     const char *path,
                     int mode);
</pre>
<p>This command creates a directory, setting the initial permissions of the directory to &quot;mode&quot;.</p>
<p>For common Linux filesystems, the actual mode which is set will be &quot;mode &amp; ~umask &amp; 01777&quot;. Non-native-Linux filesystems may interpret the mode in other ways.</p>
<p>See also &quot;guestfs_mkdir&quot;, &quot;guestfs_umask&quot;</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.77)</p> <h3>guestfs_mkdir_p</h3>
<pre> int
 guestfs_mkdir_p (guestfs_h *g,
                  const char *path);
</pre>
<p>Create a directory named &quot;path&quot;, creating any parent directories as necessary. This is like the &quot;mkdir -p&quot; shell command.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.8)</p> <h3>guestfs_mkdtemp</h3>
<pre> char *
 guestfs_mkdtemp (guestfs_h *g,
                  const char *tmpl);
</pre>
<p>This command creates a temporary directory. The &quot;tmpl&quot; parameter should be a full pathname for the temporary directory name with the final six characters being &quot;XXXXXX&quot;.</p>
<p>For example: &quot;/tmp/myprogXXXXXX&quot; or &quot;/Temp/myprogXXXXXX&quot;, the second one being suitable for Windows filesystems.</p>
<p>The name of the temporary directory that was created is returned.</p>
<p>The temporary directory is created with mode 0700 and is owned by root.</p>
<p>The caller is responsible for deleting the temporary directory and its contents after use.</p>
<p>See also: <b><a href="/docs/linux/man/3-mkdtemp/">mkdtemp</a></b>(3)</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.0.54)</p> <h3>guestfs_mke2fs</h3>
<pre> int
 guestfs_mke2fs (guestfs_h *g,
                 const char *device,
                 ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_MKE2FS_BLOCKSCOUNT, int64_t blockscount,
 GUESTFS_MKE2FS_BLOCKSIZE, int64_t blocksize,
 GUESTFS_MKE2FS_FRAGSIZE, int64_t fragsize,
 GUESTFS_MKE2FS_BLOCKSPERGROUP, int64_t blockspergroup,
 GUESTFS_MKE2FS_NUMBEROFGROUPS, int64_t numberofgroups,
 GUESTFS_MKE2FS_BYTESPERINODE, int64_t bytesperinode,
 GUESTFS_MKE2FS_INODESIZE, int64_t inodesize,
 GUESTFS_MKE2FS_JOURNALSIZE, int64_t journalsize,
 GUESTFS_MKE2FS_NUMBEROFINODES, int64_t numberofinodes,
 GUESTFS_MKE2FS_STRIDESIZE, int64_t stridesize,
 GUESTFS_MKE2FS_STRIPEWIDTH, int64_t stripewidth,
 GUESTFS_MKE2FS_MAXONLINERESIZE, int64_t maxonlineresize,
 GUESTFS_MKE2FS_RESERVEDBLOCKSPERCENTAGE, int reservedblockspercentage,
 GUESTFS_MKE2FS_MMPUPDATEINTERVAL, int mmpupdateinterval,
 GUESTFS_MKE2FS_JOURNALDEVICE, const char *journaldevice,
 GUESTFS_MKE2FS_LABEL, const char *label,
 GUESTFS_MKE2FS_LASTMOUNTEDDIR, const char *lastmounteddir,
 GUESTFS_MKE2FS_CREATOROS, const char *creatoros,
 GUESTFS_MKE2FS_FSTYPE, const char *fstype,
 GUESTFS_MKE2FS_USAGETYPE, const char *usagetype,
 GUESTFS_MKE2FS_UUID, const char *uuid,
 GUESTFS_MKE2FS_FORCECREATE, int forcecreate,
 GUESTFS_MKE2FS_WRITESBANDGROUPONLY, int writesbandgrouponly,
 GUESTFS_MKE2FS_LAZYITABLEINIT, int lazyitableinit,
 GUESTFS_MKE2FS_LAZYJOURNALINIT, int lazyjournalinit,
 GUESTFS_MKE2FS_TESTFS, int testfs,
 GUESTFS_MKE2FS_DISCARD, int discard,
 GUESTFS_MKE2FS_QUOTATYPE, int quotatype,
 GUESTFS_MKE2FS_EXTENT, int extent,
 GUESTFS_MKE2FS_FILETYPE, int filetype,
 GUESTFS_MKE2FS_FLEXBG, int flexbg,
 GUESTFS_MKE2FS_HASJOURNAL, int hasjournal,
 GUESTFS_MKE2FS_JOURNALDEV, int journaldev,
 GUESTFS_MKE2FS_LARGEFILE, int largefile,
 GUESTFS_MKE2FS_QUOTA, int quota,
 GUESTFS_MKE2FS_RESIZEINODE, int resizeinode,
 GUESTFS_MKE2FS_SPARSESUPER, int sparsesuper,
 GUESTFS_MKE2FS_UNINITBG, int uninitbg,
</pre>
<p>&quot;mke2fs&quot; is used to create an ext2, ext3, or ext4 filesystem on &quot;device&quot;.</p>
<p>The optional &quot;blockscount&quot; is the size of the filesystem in blocks. If omitted it defaults to the size of &quot;device&quot;. Note if the filesystem is too small to contain a journal, &quot;mke2fs&quot; will silently create an ext2 filesystem instead.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.19.44)</p> <h3>guestfs_mke2fs_va</h3>
<pre> int
 guestfs_mke2fs_va (guestfs_h *g,
                    const char *device,
                    va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_mke2fs&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_mke2fs_argv</h3>
<pre> int
 guestfs_mke2fs_argv (guestfs_h *g,
                      const char *device,
                      const struct guestfs_mke2fs_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_mke2fs&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_mke2fs_J</h3>
<pre> int
 guestfs_mke2fs_J (guestfs_h *g,
                   const char *fstype,
                   int blocksize,
                   const char *device,
                   const char *journal);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_mke2fs&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This creates an ext2/3/4 filesystem on &quot;device&quot; with an external journal on &quot;journal&quot;. It is equivalent to the command:</p>

<pre> mke2fs -t fstype -b blocksize -J device=&lt;journal&gt; &lt;device&gt;
</pre>
<p>See also &quot;guestfs_mke2journal&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.68)</p> <h3>guestfs_mke2fs_JL</h3>
<pre> int
 guestfs_mke2fs_JL (guestfs_h *g,
                    const char *fstype,
                    int blocksize,
                    const char *device,
                    const char *label);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_mke2fs&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This creates an ext2/3/4 filesystem on &quot;device&quot; with an external journal on the journal labeled &quot;label&quot;.</p>
<p>See also &quot;guestfs_mke2journal_L&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.68)</p> <h3>guestfs_mke2fs_JU</h3>
<pre> int
 guestfs_mke2fs_JU (guestfs_h *g,
                    const char *fstype,
                    int blocksize,
                    const char *device,
                    const char *uuid);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_mke2fs&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This creates an ext2/3/4 filesystem on &quot;device&quot; with an external journal on the journal with UUID &quot;uuid&quot;.</p>
<p>See also &quot;guestfs_mke2journal_U&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;linuxfsuuid&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.68)</p> <h3>guestfs_mke2journal</h3>
<pre> int
 guestfs_mke2journal (guestfs_h *g,
                      int blocksize,
                      const char *device);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_mke2fs&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This creates an ext2 external journal on &quot;device&quot;. It is equivalent to the command:</p>

<pre> mke2fs -O journal_dev -b blocksize device
</pre>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.68)</p> <h3>guestfs_mke2journal_L</h3>
<pre> int
 guestfs_mke2journal_L (guestfs_h *g,
                        int blocksize,
                        const char *label,
                        const char *device);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_mke2fs&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This creates an ext2 external journal on &quot;device&quot; with label &quot;label&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.68)</p> <h3>guestfs_mke2journal_U</h3>
<pre> int
 guestfs_mke2journal_U (guestfs_h *g,
                        int blocksize,
                        const char *uuid,
                        const char *device);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_mke2fs&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This creates an ext2 external journal on &quot;device&quot; with UUID &quot;uuid&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;linuxfsuuid&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.68)</p> <h3>guestfs_mkfifo</h3>
<pre> int
 guestfs_mkfifo (guestfs_h *g,
                 int mode,
                 const char *path);
</pre>
<p>This call creates a FIFO (named pipe) called &quot;path&quot; with mode &quot;mode&quot;. It is just a convenient wrapper around &quot;guestfs_mknod&quot;.</p>
<p>Unlike with &quot;guestfs_mknod&quot;, &quot;mode&quot; <b>must</b> contain only permissions bits.</p>
<p>The mode actually set is affected by the umask.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;mknod&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.55)</p> <h3>guestfs_mkfs</h3>
<pre> int
 guestfs_mkfs (guestfs_h *g,
               const char *fstype,
               const char *device);
</pre>
<p>This function is provided for backwards compatibility with earlier versions of libguestfs. It simply calls &quot;guestfs_mkfs_opts&quot; with no optional arguments.</p>
<p>(Added in 0.8)</p> <h3>guestfs_mkfs_opts</h3>
<pre> int
 guestfs_mkfs_opts (guestfs_h *g,
                    const char *fstype,
                    const char *device,
                    ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_MKFS_OPTS_BLOCKSIZE, int blocksize,
 GUESTFS_MKFS_OPTS_FEATURES, const char *features,
 GUESTFS_MKFS_OPTS_INODE, int inode,
 GUESTFS_MKFS_OPTS_SECTORSIZE, int sectorsize,
 GUESTFS_MKFS_OPTS_LABEL, const char *label,
</pre>
<p>This function creates a filesystem on &quot;device&quot;. The filesystem type is &quot;fstype&quot;, for example &quot;ext3&quot;.</p>
<p>The optional arguments are:</p>
<dl> 
<dt>&quot;blocksize&quot;</dt> 
<dd>The filesystem block size. Supported block sizes depend on the filesystem type, but typically they are 1024, 2048 or 4096 for Linux ext2/3 filesystems. <p>For VFAT and NTFS the &quot;blocksize&quot; parameter is treated as the requested cluster size.</p> <p>For UFS block sizes, please see <b>mkfs.ufs</b>(8).</p> </dd> 
<dt>&quot;features&quot;</dt> 
<dd>This passes the <i>-O</i> parameter to the external mkfs program. <p>For certain filesystem types, this allows extra filesystem features to be selected. See <b><a href="/docs/linux/man/8-mke2fs/">mke2fs</a></b>(8) and <b>mkfs.ufs</b>(8) for more details.</p> <p>You cannot use this optional parameter with the &quot;gfs&quot; or &quot;gfs2&quot; filesystem type.</p> </dd> 
<dt>&quot;inode&quot;</dt> 
<dd>This passes the <i>-I</i> parameter to the external <b><a href="/docs/linux/man/8-mke2fs/">mke2fs</a></b>(8) program which sets the inode size (only for ext2/3/4 filesystems at present).</dd> 
<dt>&quot;sectorsize&quot;</dt> 
<dd>This passes the <i>-S</i> parameter to external <b>mkfs.ufs</b>(8) program, which sets sector size for ufs filesystem.</dd>
</dl>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.8)</p> <h3>guestfs_mkfs_opts_va</h3>
<pre> int
 guestfs_mkfs_opts_va (guestfs_h *g,
                       const char *fstype,
                       const char *device,
                       va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_mkfs_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_mkfs_opts_argv</h3>
<pre> int
 guestfs_mkfs_opts_argv (guestfs_h *g,
                         const char *fstype,
                         const char *device,
                         const struct guestfs_mkfs_opts_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_mkfs_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_mkfs_b</h3>
<pre> int
 guestfs_mkfs_b (guestfs_h *g,
                 const char *fstype,
                 int blocksize,
                 const char *device);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_mkfs&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This call is similar to &quot;guestfs_mkfs&quot;, but it allows you to control the block size of the resulting filesystem. Supported block sizes depend on the filesystem type, but typically they are 1024, 2048 or 4096 only.</p>
<p>For VFAT and NTFS the &quot;blocksize&quot; parameter is treated as the requested cluster size.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.68)</p> <h3>guestfs_mkfs_btrfs</h3>
<pre> int
 guestfs_mkfs_btrfs (guestfs_h *g,
                     char *const *devices,
                     ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_MKFS_BTRFS_ALLOCSTART, int64_t allocstart,
 GUESTFS_MKFS_BTRFS_BYTECOUNT, int64_t bytecount,
 GUESTFS_MKFS_BTRFS_DATATYPE, const char *datatype,
 GUESTFS_MKFS_BTRFS_LEAFSIZE, int leafsize,
 GUESTFS_MKFS_BTRFS_LABEL, const char *label,
 GUESTFS_MKFS_BTRFS_METADATA, const char *metadata,
 GUESTFS_MKFS_BTRFS_NODESIZE, int nodesize,
 GUESTFS_MKFS_BTRFS_SECTORSIZE, int sectorsize,
</pre>
<p>Create a btrfs filesystem, allowing all configurables to be set. For more information on the optional arguments, see <b><a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a></b>(8).</p>
<p>Since btrfs filesystems can span multiple devices, this takes a non-empty list of devices.</p>
<p>To create general filesystems, use &quot;guestfs_mkfs&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.17.25)</p> <h3>guestfs_mkfs_btrfs_va</h3>
<pre> int
 guestfs_mkfs_btrfs_va (guestfs_h *g,
                        char *const *devices,
                        va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_mkfs_btrfs&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_mkfs_btrfs_argv</h3>
<pre> int
 guestfs_mkfs_btrfs_argv (guestfs_h *g,
                          char *const *devices,
                          const struct guestfs_mkfs_btrfs_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_mkfs_btrfs&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_mklost_and_found</h3>
<pre> int
 guestfs_mklost_and_found (guestfs_h *g,
                           const char *mountpoint);
</pre>
<p>Make the &quot;lost+found&quot; directory, normally in the root directory of an ext2/3/4 filesystem. &quot;mountpoint&quot; is the directory under which we try to create the &quot;lost+found&quot; directory.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.19.56)</p> <h3>guestfs_mkmountpoint</h3>
<pre> int
 guestfs_mkmountpoint (guestfs_h *g,
                       const char *exemptpath);
</pre>
<p>&quot;guestfs_mkmountpoint&quot; and &quot;guestfs_rmmountpoint&quot; are specialized calls that can be used to create extra mountpoints before mounting the first filesystem.</p>
<p>These calls are <i>only</i> necessary in some very limited circumstances, mainly the case where you want to mount a mix of unrelated and/or read-only filesystems together.</p>
<p>For example, live CDs often contain a &quot;Russian doll&quot; nest of filesystems, an ISO outer layer, with a squashfs image inside, with an ext2/3 image inside that. You can unpack this as follows in guestfish:</p>

<pre> add-ro Fedora-11-i686-Live.iso
 run
 mkmountpoint /cd
 mkmountpoint /sqsh
 mkmountpoint /ext3fs
 mount /dev/sda /cd
 mount-loop /cd/LiveOS/squashfs.img /sqsh
 mount-loop /sqsh/LiveOS/ext3fs.img /ext3fs
</pre>
<p>The inner filesystem is now unpacked under the /ext3fs mountpoint.</p>
<p>&quot;guestfs_mkmountpoint&quot; is not compatible with &quot;guestfs_umount_all&quot;. You may get unexpected errors if you try to mix these calls. It is safest to manually unmount filesystems and remove mountpoints after use.</p>
<p>&quot;guestfs_umount_all&quot; unmounts filesystems by sorting the paths longest first, so for this to work for manual mountpoints, you must ensure that the innermost mountpoints have the longest pathnames, as in the example code above.</p>
<p>For more details see https://bugzilla.redhat.com/show_bug.cgi?id=599503</p>
<p>Autosync [see &quot;guestfs_set_autosync&quot;, this is set by default on handles] can cause &quot;guestfs_umount_all&quot; to be called when the handle is closed which can also trigger these issues.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.62)</p> <h3>guestfs_mknod</h3>
<pre> int
 guestfs_mknod (guestfs_h *g,
                int mode,
                int devmajor,
                int devminor,
                const char *path);
</pre>
<p>This call creates block or character special devices, or named pipes (FIFOs).</p>
<p>The &quot;mode&quot; parameter should be the mode, using the standard constants. &quot;devmajor&quot; and &quot;devminor&quot; are the device major and minor numbers, only used when creating block and character special devices.</p>
<p>Note that, just like <b><a href="/docs/linux/man/2-mknod/">mknod</a></b>(2), the mode must be bitwise OR'd with S_IFBLK, S_IFCHR, S_IFIFO or S_IFSOCK (otherwise this call just creates a regular file). These constants are available in the standard Linux header files, or you can use &quot;guestfs_mknod_b&quot;, &quot;guestfs_mknod_c&quot; or &quot;guestfs_mkfifo&quot; which are wrappers around this command which bitwise OR in the appropriate constant for you.</p>
<p>The mode actually set is affected by the umask.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;mknod&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.55)</p> <h3>guestfs_mknod_b</h3>
<pre> int
 guestfs_mknod_b (guestfs_h *g,
                  int mode,
                  int devmajor,
                  int devminor,
                  const char *path);
</pre>
<p>This call creates a block device node called &quot;path&quot; with mode &quot;mode&quot; and device major/minor &quot;devmajor&quot; and &quot;devminor&quot;. It is just a convenient wrapper around &quot;guestfs_mknod&quot;.</p>
<p>Unlike with &quot;guestfs_mknod&quot;, &quot;mode&quot; <b>must</b> contain only permissions bits.</p>
<p>The mode actually set is affected by the umask.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;mknod&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.55)</p> <h3>guestfs_mknod_c</h3>
<pre> int
 guestfs_mknod_c (guestfs_h *g,
                  int mode,
                  int devmajor,
                  int devminor,
                  const char *path);
</pre>
<p>This call creates a char device node called &quot;path&quot; with mode &quot;mode&quot; and device major/minor &quot;devmajor&quot; and &quot;devminor&quot;. It is just a convenient wrapper around &quot;guestfs_mknod&quot;.</p>
<p>Unlike with &quot;guestfs_mknod&quot;, &quot;mode&quot; <b>must</b> contain only permissions bits.</p>
<p>The mode actually set is affected by the umask.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;mknod&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.55)</p> <h3>guestfs_mksquashfs</h3>
<pre> int
 guestfs_mksquashfs (guestfs_h *g,
                     const char *path,
                     const char *filename,
                     ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_MKSQUASHFS_COMPRESS, const char *compress,
 GUESTFS_MKSQUASHFS_EXCLUDES, char *const *excludes,
</pre>
<p>Create a squashfs filesystem for the specified &quot;path&quot;.</p>
<p>The optional &quot;compress&quot; flag controls compression. If not given, then the output compressed using &quot;gzip&quot;. Otherwise one of the following strings may be given to select the compression type of the squashfs: &quot;gzip&quot;, &quot;lzma&quot;, &quot;lzo&quot;, &quot;lz4&quot;, &quot;xz&quot;.</p>
<p>The other optional arguments are:</p>
<dl> 
<dt>&quot;excludes&quot;</dt> 
<dd>A list of wildcards. Files are excluded if they match any of the wildcards.</dd>
</dl>
<p>Please note that this API may fail when used to compress directories with large files, such as the resulting squashfs will be over 3GB big.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;squashfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.35.25)</p> <h3>guestfs_mksquashfs_va</h3>
<pre> int
 guestfs_mksquashfs_va (guestfs_h *g,
                        const char *path,
                        const char *filename,
                        va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_mksquashfs&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_mksquashfs_argv</h3>
<pre> int
 guestfs_mksquashfs_argv (guestfs_h *g,
                          const char *path,
                          const char *filename,
                          const struct guestfs_mksquashfs_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_mksquashfs&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_mkswap</h3>
<pre> int
 guestfs_mkswap (guestfs_h *g,
                 const char *device);
</pre>
<p>This function is provided for backwards compatibility with earlier versions of libguestfs. It simply calls &quot;guestfs_mkswap_opts&quot; with no optional arguments.</p>
<p>(Added in 1.0.55)</p> <h3>guestfs_mkswap_opts</h3>
<pre> int
 guestfs_mkswap_opts (guestfs_h *g,
                      const char *device,
                      ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_MKSWAP_OPTS_LABEL, const char *label,
 GUESTFS_MKSWAP_OPTS_UUID, const char *uuid,
</pre>
<p>Create a Linux swap partition on &quot;device&quot;.</p>
<p>The option arguments &quot;label&quot; and &quot;uuid&quot; allow you to set the label and/or UUID of the new swap partition.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.55)</p> <h3>guestfs_mkswap_opts_va</h3>
<pre> int
 guestfs_mkswap_opts_va (guestfs_h *g,
                         const char *device,
                         va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_mkswap_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_mkswap_opts_argv</h3>
<pre> int
 guestfs_mkswap_opts_argv (guestfs_h *g,
                           const char *device,
                           const struct guestfs_mkswap_opts_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_mkswap_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_mkswap_L</h3>
<pre> int
 guestfs_mkswap_L (guestfs_h *g,
                   const char *label,
                   const char *device);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_mkswap&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>Create a swap partition on &quot;device&quot; with label &quot;label&quot;.</p>
<p>Note that you cannot attach a swap label to a block device (eg. <i>/dev/sda</i>), just to a partition. This appears to be a limitation of the kernel or swap tools.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.55)</p> <h3>guestfs_mkswap_U</h3>
<pre> int
 guestfs_mkswap_U (guestfs_h *g,
                   const char *uuid,
                   const char *device);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_mkswap&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>Create a swap partition on &quot;device&quot; with UUID &quot;uuid&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;linuxfsuuid&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.55)</p> <h3>guestfs_mkswap_file</h3>
<pre> int
 guestfs_mkswap_file (guestfs_h *g,
                      const char *path);
</pre>
<p>Create a swap file.</p>
<p>This command just writes a swap file signature to an existing file. To create the file itself, use something like &quot;guestfs_fallocate&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_mktemp</h3>
<pre> char *
 guestfs_mktemp (guestfs_h *g,
                 const char *tmpl,
                 ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_MKTEMP_SUFFIX, const char *suffix,
</pre>
<p>This command creates a temporary file. The &quot;tmpl&quot; parameter should be a full pathname for the temporary directory name with the final six characters being &quot;XXXXXX&quot;.</p>
<p>For example: &quot;/tmp/myprogXXXXXX&quot; or &quot;/Temp/myprogXXXXXX&quot;, the second one being suitable for Windows filesystems.</p>
<p>The name of the temporary file that was created is returned.</p>
<p>The temporary file is created with mode 0600 and is owned by root.</p>
<p>The caller is responsible for deleting the temporary file after use.</p>
<p>If the optional &quot;suffix&quot; parameter is given, then the suffix (eg. &quot;.txt&quot;) is appended to the temporary name.</p>
<p>See also: &quot;guestfs_mkdtemp&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.19.53)</p> <h3>guestfs_mktemp_va</h3>
<pre> char *
 guestfs_mktemp_va (guestfs_h *g,
                    const char *tmpl,
                    va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_mktemp&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_mktemp_argv</h3>
<pre> char *
 guestfs_mktemp_argv (guestfs_h *g,
                      const char *tmpl,
                      const struct guestfs_mktemp_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_mktemp&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_modprobe</h3>
<pre> int
 guestfs_modprobe (guestfs_h *g,
                   const char *modulename);
</pre>
<p>This loads a kernel module in the appliance.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;linuxmodules&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.68)</p> <h3>guestfs_mount</h3>
<pre> int
 guestfs_mount (guestfs_h *g,
                const char *mountable,
                const char *mountpoint);
</pre>
<p>Mount a guest disk at a position in the filesystem. Block devices are named <i>/dev/sda</i>, <i>/dev/sdb</i> and so on, as they were added to the guest. If those block devices contain partitions, they will have the usual names (eg. <i>/dev/sda1</i>). Also LVM <i>/dev/VG/LV</i>-style names can be used, or ‘mountable’ strings returned by &quot;guestfs_list_filesystems&quot; or &quot;guestfs_inspect_get_mountpoints&quot;.</p>
<p>The rules are the same as for <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2): A filesystem must first be mounted on <i>/</i> before others can be mounted. Other filesystems can only be mounted on directories which already exist.</p>
<p>The mounted filesystem is writable, if we have sufficient permissions on the underlying device.</p>
<p>Before libguestfs 1.13.16, this call implicitly added the options &quot;sync&quot; and &quot;noatime&quot;. The &quot;sync&quot; option greatly slowed writes and caused many problems for users. If your program might need to work with older versions of libguestfs, use &quot;guestfs_mount_options&quot; instead (using an empty string for the first parameter if you don't want any options).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.3)</p> <h3>guestfs_mount_9p</h3>
<pre> int
 guestfs_mount_9p (guestfs_h *g,
                   const char *mounttag,
                   const char *mountpoint,
                   ...);
</pre>
<p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_MOUNT_9P_OPTIONS, const char *options,
</pre>
<p>This call does nothing and returns an error.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.11.12)</p> <h3>guestfs_mount_9p_va</h3>
<pre> int
 guestfs_mount_9p_va (guestfs_h *g,
                      const char *mounttag,
                      const char *mountpoint,
                      va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_mount_9p&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_mount_9p_argv</h3>
<pre> int
 guestfs_mount_9p_argv (guestfs_h *g,
                        const char *mounttag,
                        const char *mountpoint,
                        const struct guestfs_mount_9p_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_mount_9p&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_mount_local</h3>
<pre> int
 guestfs_mount_local (guestfs_h *g,
                      const char *localmountpoint,
                      ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_MOUNT_LOCAL_READONLY, int readonly,
 GUESTFS_MOUNT_LOCAL_OPTIONS, const char *options,
 GUESTFS_MOUNT_LOCAL_CACHETIMEOUT, int cachetimeout,
 GUESTFS_MOUNT_LOCAL_DEBUGCALLS, int debugcalls,
</pre>
<p>This call exports the libguestfs-accessible filesystem to a local mountpoint (directory) called &quot;localmountpoint&quot;. Ordinary reads and writes to files and directories under &quot;localmountpoint&quot; are redirected through libguestfs.</p>
<p>If the optional &quot;readonly&quot; flag is set to true, then writes to the filesystem return error &quot;EROFS&quot;.</p>
<p>&quot;options&quot; is a comma-separated list of mount options. See <b><a href="/docs/linux/man/1-guestmount/">guestmount</a></b>(1) for some useful options.</p>
<p>&quot;cachetimeout&quot; sets the timeout (in seconds) for cached directory entries. The default is 60 seconds. See <b><a href="/docs/linux/man/1-guestmount/">guestmount</a></b>(1) for further information.</p>
<p>If &quot;debugcalls&quot; is set to true, then additional debugging information is generated for every FUSE call.</p>
<p>When &quot;guestfs_mount_local&quot; returns, the filesystem is ready, but is not processing requests (access to it will block). You have to call &quot;guestfs_mount_local_run&quot; to run the main loop.</p>
<p>See &quot;MOUNT LOCAL&quot; for full documentation.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.17.22)</p> <h3>guestfs_mount_local_va</h3>
<pre> int
 guestfs_mount_local_va (guestfs_h *g,
                         const char *localmountpoint,
                         va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_mount_local&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_mount_local_argv</h3>
<pre> int
 guestfs_mount_local_argv (guestfs_h *g,
                           const char *localmountpoint,
                           const struct guestfs_mount_local_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_mount_local&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_mount_local_run</h3>
<pre> int
 guestfs_mount_local_run (guestfs_h *g);
</pre>
<p>Run the main loop which translates kernel calls to libguestfs calls.</p>
<p>This should only be called after &quot;guestfs_mount_local&quot; returns successfully. The call will not return until the filesystem is unmounted.</p>
<p><b>Note</b> you must <i>not</i> make concurrent libguestfs calls on the same handle from another thread.</p>
<p>You may call this from a different thread than the one which called &quot;guestfs_mount_local&quot;, subject to the usual rules for threads and libguestfs (see &quot;MULTIPLE HANDLES AND MULTIPLE THREADS&quot;).</p>
<p>See &quot;MOUNT LOCAL&quot; for full documentation.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.17.22)</p> <h3>guestfs_mount_loop</h3>
<pre> int
 guestfs_mount_loop (guestfs_h *g,
                     const char *file,
                     const char *mountpoint);
</pre>
<p>This command lets you mount <i>file</i> (a filesystem image in a file) on a mount point. It is entirely equivalent to the command &quot;mount -o loop file mountpoint&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.54)</p> <h3>guestfs_mount_options</h3>
<pre> int
 guestfs_mount_options (guestfs_h *g,
                        const char *options,
                        const char *mountable,
                        const char *mountpoint);
</pre>
<p>This is the same as the &quot;guestfs_mount&quot; command, but it allows you to set the mount options as for the <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) <i>-o</i> flag.</p>
<p>If the &quot;options&quot; parameter is an empty string, then no options are passed (all options default to whatever the filesystem uses).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.10)</p> <h3>guestfs_mount_ro</h3>
<pre> int
 guestfs_mount_ro (guestfs_h *g,
                   const char *mountable,
                   const char *mountpoint);
</pre>
<p>This is the same as the &quot;guestfs_mount&quot; command, but it mounts the filesystem with the read-only (<i>-o ro</i>) flag.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.10)</p> <h3>guestfs_mount_vfs</h3>
<pre> int
 guestfs_mount_vfs (guestfs_h *g,
                    const char *options,
                    const char *vfstype,
                    const char *mountable,
                    const char *mountpoint);
</pre>
<p>This is the same as the &quot;guestfs_mount&quot; command, but it allows you to set both the mount options and the vfstype as for the <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) <i>-o</i> and <i>-t</i> flags.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.10)</p> <h3>guestfs_mountable_device</h3>
<pre> char *
 guestfs_mountable_device (guestfs_h *g,
                           const char *mountable);
</pre>
<p>Returns the device name of a mountable. In quite a lot of cases, the mountable is the device name.</p>
<p>However this doesn't apply for btrfs subvolumes, where the mountable is a combination of both the device name and the subvolume path (see also &quot;guestfs_mountable_subvolume&quot; to extract the subvolume path of the mountable if any).</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.33.15)</p> <h3>guestfs_mountable_subvolume</h3>
<pre> char *
 guestfs_mountable_subvolume (guestfs_h *g,
                              const char *mountable);
</pre>
<p>Returns the subvolume path of a mountable. Btrfs subvolumes mountables are a combination of both the device name and the subvolume path (see also &quot;guestfs_mountable_device&quot; to extract the device of the mountable).</p>
<p>If the mountable does not represent a btrfs subvolume, then this function fails and the &quot;errno&quot; is set to &quot;EINVAL&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.33.15)</p> <h3>guestfs_mountpoints</h3>
<pre> char **
 guestfs_mountpoints (guestfs_h *g);
</pre>
<p>This call is similar to &quot;guestfs_mounts&quot;. That call returns a list of devices. This one returns a hash table (map) of device name to directory where the device is mounted.</p>
<p>This function returns a NULL-terminated array of strings, or NULL if there was an error. The array of strings will always have length &quot;2n+1&quot;, where &quot;n&quot; keys and values alternate, followed by the trailing NULL entry. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.0.62)</p> <h3>guestfs_mounts</h3>
<pre> char **
 guestfs_mounts (guestfs_h *g);
</pre>
<p>This returns the list of currently mounted filesystems. It returns the list of devices (eg. <i>/dev/sda1</i>, <i>/dev/VG/LV</i>).</p>
<p>Some internal mounts are not shown.</p>
<p>See also: &quot;guestfs_mountpoints&quot;</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 0.8)</p> <h3>guestfs_mv</h3>
<pre> int
 guestfs_mv (guestfs_h *g,
             const char *src,
             const char *dest);
</pre>
<p>This moves a file from &quot;src&quot; to &quot;dest&quot; where &quot;dest&quot; is either a destination filename or destination directory.</p>
<p>See also: &quot;guestfs_rename&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.18)</p> <h3>guestfs_nr_devices</h3>
<pre> int
 guestfs_nr_devices (guestfs_h *g);
</pre>
<p>This returns the number of whole block devices that were added. This is the same as the number of devices that would be returned if you called &quot;guestfs_list_devices&quot;.</p>
<p>To find out the maximum number of devices that could be added, call &quot;guestfs_max_disks&quot;.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.19.15)</p> <h3>guestfs_ntfs_3g_probe</h3>
<pre> int
 guestfs_ntfs_3g_probe (guestfs_h *g,
                        int rw,
                        const char *device);
</pre>
<p>This command runs the <b><a href="/docs/linux/man/8-ntfs-3g-probe/">ntfs-3g.probe</a></b>(8) command which probes an NTFS &quot;device&quot; for mountability. (Not all NTFS volumes can be mounted read-write, and some cannot be mounted at all).</p>
<p>&quot;rw&quot; is a boolean flag. Set it to true if you want to test if the volume can be mounted read-write. Set it to false if you want to test if the volume can be mounted read-only.</p>
<p>The return value is an integer which 0 if the operation would succeed, or some non-zero value documented in the <b><a href="/docs/linux/man/8-ntfs-3g-probe/">ntfs-3g.probe</a></b>(8) manual page.</p>
<p>On error this function returns -1.</p>
<p>This function depends on the feature &quot;ntfs3g&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.43)</p> <h3>guestfs_ntfs_chmod</h3>
<pre> int
 guestfs_ntfs_chmod (guestfs_h *g,
                     const char *device,
                     int mode,
                     const char *path,
                     ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_NTFS_CHMOD_RECURSIVE, int recursive,
</pre>
<p>Change file permissions on an NTFS filesystem with a chmod-style permission mask, using <b><a href="/docs/linux/man/8-ntfssecaudit/">ntfssecaudit</a></b>(8). Only numeric modes are supported.</p>
<p><i>Note</i>: When using this command from guestfish, &quot;mode&quot; by default would be decimal, unless you prefix it with 0 to get octal, ie. use 0700 not 700.</p>
<p>The &quot;device&quot; parameter is the NTFS partition device (eg. &quot;/dev/sda5&quot;). This must be unmounted. The &quot;mode&quot; parameter is the permission mode (eg. 0744). The &quot;path&quot; parameter is the file or directory path within the filesystem. If the optional &quot;recursive&quot; flag is set, directory permissions are set recursively.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;ntfs3g&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.55.13)</p> <h3>guestfs_ntfs_chmod_va</h3>
<pre> int
 guestfs_ntfs_chmod_va (guestfs_h *g,
                        const char *device,
                        int mode,
                        const char *path,
                        va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_ntfs_chmod&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_ntfs_chmod_argv</h3>
<pre> int
 guestfs_ntfs_chmod_argv (guestfs_h *g,
                          const char *device,
                          int mode,
                          const char *path,
                          const struct guestfs_ntfs_chmod_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_ntfs_chmod&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_ntfscat_i</h3>
<pre> int
 guestfs_ntfscat_i (guestfs_h *g,
                    const char *device,
                    int64_t inode,
                    const char *filename);
</pre>
<p>Download a file given its inode from a NTFS filesystem and save it as <i>filename</i> on the local machine.</p>
<p>This allows to download some otherwise inaccessible files such as the ones within the $Extend folder.</p>
<p>The filesystem from which to extract the file must be unmounted, otherwise the call will fail.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>(Added in 1.33.14)</p> <h3>guestfs_ntfsclone_in</h3>
<pre> int
 guestfs_ntfsclone_in (guestfs_h *g,
                       const char *backupfile,
                       const char *device);
</pre>
<p>Restore the &quot;backupfile&quot; (from a previous call to &quot;guestfs_ntfsclone_out&quot;) to &quot;device&quot;, overwriting any existing contents of this device.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;ntfs3g&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.17.9)</p> <h3>guestfs_ntfsclone_out</h3>
<pre> int
 guestfs_ntfsclone_out (guestfs_h *g,
                        const char *device,
                        const char *backupfile,
                        ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_NTFSCLONE_OUT_METADATAONLY, int metadataonly,
 GUESTFS_NTFSCLONE_OUT_RESCUE, int rescue,
 GUESTFS_NTFSCLONE_OUT_IGNOREFSCHECK, int ignorefscheck,
 GUESTFS_NTFSCLONE_OUT_PRESERVETIMESTAMPS, int preservetimestamps,
 GUESTFS_NTFSCLONE_OUT_FORCE, int force,
</pre>
<p>Stream the NTFS filesystem &quot;device&quot; to the local file &quot;backupfile&quot;. The format used for the backup file is a special format used by the <b><a href="/docs/linux/man/8-ntfsclone/">ntfsclone</a></b>(8) tool.</p>
<p>If the optional &quot;metadataonly&quot; flag is true, then <i>only</i> the metadata is saved, losing all the user data (this is useful for diagnosing some filesystem problems).</p>
<p>The optional &quot;rescue&quot;, &quot;ignorefscheck&quot;, &quot;preservetimestamps&quot; and &quot;force&quot; flags have precise meanings detailed in the <b><a href="/docs/linux/man/8-ntfsclone/">ntfsclone</a></b>(8) man page.</p>
<p>Use &quot;guestfs_ntfsclone_in&quot; to restore the file back to a libguestfs device.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;ntfs3g&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.17.9)</p> <h3>guestfs_ntfsclone_out_va</h3>
<pre> int
 guestfs_ntfsclone_out_va (guestfs_h *g,
                           const char *device,
                           const char *backupfile,
                           va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_ntfsclone_out&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_ntfsclone_out_argv</h3>
<pre> int
 guestfs_ntfsclone_out_argv (guestfs_h *g,
                             const char *device,
                             const char *backupfile,
                             const struct guestfs_ntfsclone_out_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_ntfsclone_out&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_ntfsfix</h3>
<pre> int
 guestfs_ntfsfix (guestfs_h *g,
                  const char *device,
                  ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_NTFSFIX_CLEARBADSECTORS, int clearbadsectors,
</pre>
<p>This command repairs some fundamental NTFS inconsistencies, resets the NTFS journal file, and schedules an NTFS consistency check for the first boot into Windows.</p>
<p>This is <i>not</i> an equivalent of Windows &quot;chkdsk&quot;. It does <i>not</i> scan the filesystem for inconsistencies.</p>
<p>The optional &quot;clearbadsectors&quot; flag clears the list of bad sectors. This is useful after cloning a disk with bad sectors to a new disk.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;ntfs3g&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.17.9)</p> <h3>guestfs_ntfsfix_va</h3>
<pre> int
 guestfs_ntfsfix_va (guestfs_h *g,
                     const char *device,
                     va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_ntfsfix&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_ntfsfix_argv</h3>
<pre> int
 guestfs_ntfsfix_argv (guestfs_h *g,
                       const char *device,
                       const struct guestfs_ntfsfix_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_ntfsfix&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_ntfsresize</h3>
<pre> int
 guestfs_ntfsresize (guestfs_h *g,
                     const char *device);
</pre>
<p>This function is provided for backwards compatibility with earlier versions of libguestfs. It simply calls &quot;guestfs_ntfsresize_opts&quot; with no optional arguments.</p>
<p>(Added in 1.3.2)</p> <h3>guestfs_ntfsresize_opts</h3>
<pre> int
 guestfs_ntfsresize_opts (guestfs_h *g,
                          const char *device,
                          ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_NTFSRESIZE_OPTS_SIZE, int64_t size,
 GUESTFS_NTFSRESIZE_OPTS_FORCE, int force,
</pre>
<p>This command resizes an NTFS filesystem, expanding or shrinking it to the size of the underlying device.</p>
<p>The optional parameters are:</p>
<dl> 
<dt>&quot;size&quot;</dt> 
<dd>The new size (in bytes) of the filesystem. If omitted, the filesystem is resized to fit the container (eg. partition).</dd> 
<dt>&quot;force&quot;</dt> 
<dd>If this option is true, then force the resize of the filesystem even if the filesystem is marked as requiring a consistency check. <p>After the resize operation, the filesystem is always marked as requiring a consistency check (for safety). You have to boot into Windows to perform this check and clear this condition. If you <i>don't</i> set the &quot;force&quot; option then it is not possible to call &quot;guestfs_ntfsresize&quot; multiple times on a single filesystem without booting into Windows between each resize.</p> </dd>
</dl>
<p>See also <b><a href="/docs/linux/man/8-ntfsresize/">ntfsresize</a></b>(8).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;ntfsprogs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.3.2)</p> <h3>guestfs_ntfsresize_opts_va</h3>
<pre> int
 guestfs_ntfsresize_opts_va (guestfs_h *g,
                             const char *device,
                             va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_ntfsresize_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_ntfsresize_opts_argv</h3>
<pre> int
 guestfs_ntfsresize_opts_argv (guestfs_h *g,
                               const char *device,
                               const struct guestfs_ntfsresize_opts_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_ntfsresize_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_ntfsresize_size</h3>
<pre> int
 guestfs_ntfsresize_size (guestfs_h *g,
                          const char *device,
                          int64_t size);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_ntfsresize&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command is the same as &quot;guestfs_ntfsresize&quot; except that it allows you to specify the new size (in bytes) explicitly.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;ntfsprogs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.3.14)</p> <h3>guestfs_parse_environment</h3>
<pre> int
 guestfs_parse_environment (guestfs_h *g);
</pre>
<p>Parse the program’s environment and set flags in the handle accordingly. For example if &quot;LIBGUESTFS_DEBUG=1&quot; then the ‘verbose’ flag is set in the handle.</p>
<p><i>Most programs do not need to call this</i>. It is done implicitly when you call &quot;guestfs_create&quot;.</p>
<p>See &quot;ENVIRONMENT VARIABLES&quot; for a list of environment variables that can affect libguestfs handles. See also &quot;guestfs_create_flags&quot;, and &quot;guestfs_parse_environment_list&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.19.53)</p> <h3>guestfs_parse_environment_list</h3>
<pre> int
 guestfs_parse_environment_list (guestfs_h *g,
                                 char *const *environment);
</pre>
<p>Parse the list of strings in the argument &quot;environment&quot; and set flags in the handle accordingly. For example if &quot;LIBGUESTFS_DEBUG=1&quot; is a string in the list, then the ‘verbose’ flag is set in the handle.</p>
<p>This is the same as &quot;guestfs_parse_environment&quot; except that it parses an explicit list of strings instead of the program's environment.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.19.53)</p> <h3>guestfs_part_add</h3>
<pre> int
 guestfs_part_add (guestfs_h *g,
                   const char *device,
                   const char *prlogex,
                   int64_t startsect,
                   int64_t endsect);
</pre>
<p>This command adds a partition to &quot;device&quot;. If there is no partition table on the device, call &quot;guestfs_part_init&quot; first.</p>
<p>The &quot;prlogex&quot; parameter is the type of partition. Normally you should pass &quot;p&quot; or &quot;primary&quot; here, but MBR partition tables also support &quot;l&quot; (or &quot;logical&quot;) and &quot;e&quot; (or &quot;extended&quot;) partition types.</p>
<p>&quot;startsect&quot; and &quot;endsect&quot; are the start and end of the partition in <i>sectors</i>. &quot;endsect&quot; may be negative, which means it counts backwards from the end of the disk (-1 is the last sector).</p>
<p>Creating a partition which covers the whole disk is not so easy. Use &quot;guestfs_part_disk&quot; to do that.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.78)</p> <h3>guestfs_part_del</h3>
<pre> int
 guestfs_part_del (guestfs_h *g,
                   const char *device,
                   int partnum);
</pre>
<p>This command deletes the partition numbered &quot;partnum&quot; on &quot;device&quot;.</p>
<p>Note that in the case of MBR partitioning, deleting an extended partition also deletes any logical partitions it contains.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.3.2)</p> <h3>guestfs_part_disk</h3>
<pre> int
 guestfs_part_disk (guestfs_h *g,
                    const char *device,
                    const char *parttype);
</pre>
<p>This command is simply a combination of &quot;guestfs_part_init&quot; followed by &quot;guestfs_part_add&quot; to create a single primary partition covering the whole disk.</p>
<p>&quot;parttype&quot; is the partition table type, usually &quot;mbr&quot; or &quot;gpt&quot;, but other possible values are described in &quot;guestfs_part_init&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.78)</p> <h3>guestfs_part_expand_gpt</h3>
<pre> int
 guestfs_part_expand_gpt (guestfs_h *g,
                          const char *device);
</pre>
<p>Move backup GPT data structures to the end of the disk. This is useful in case of in-place image expand since disk space after backup GPT header is not usable. This is equivalent to &quot;sgdisk -e&quot;.</p>
<p>See also <b><a href="/docs/linux/man/8-sgdisk/">sgdisk</a></b>(8).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;gdisk&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.33.2)</p> <h3>guestfs_part_get_bootable</h3>
<pre> int
 guestfs_part_get_bootable (guestfs_h *g,
                            const char *device,
                            int partnum);
</pre>
<p>This command returns true if the partition &quot;partnum&quot; on &quot;device&quot; has the bootable flag set.</p>
<p>See also &quot;guestfs_part_set_bootable&quot;.</p>
<p>This function returns a C truth value on success or -1 on error.</p>
<p>(Added in 1.3.2)</p> <h3>guestfs_part_get_disk_guid</h3>
<pre> char *
 guestfs_part_get_disk_guid (guestfs_h *g,
                             const char *device);
</pre>
<p>Return the disk identifier (GUID) of a GPT-partitioned &quot;device&quot;. Behaviour is undefined for other partition types.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.33.2)</p> <h3>guestfs_part_get_gpt_attributes</h3>
<pre> int64_t
 guestfs_part_get_gpt_attributes (guestfs_h *g,
                                  const char *device,
                                  int partnum);
</pre>
<p>Return the attribute flags of numbered GPT partition &quot;partnum&quot;. An error is returned for MBR partitions.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.21.1)</p> <h3>guestfs_part_get_gpt_guid</h3>
<pre> char *
 guestfs_part_get_gpt_guid (guestfs_h *g,
                            const char *device,
                            int partnum);
</pre>
<p>Return the GUID of numbered GPT partition &quot;partnum&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.29.25)</p> <h3>guestfs_part_get_gpt_type</h3>
<pre> char *
 guestfs_part_get_gpt_type (guestfs_h *g,
                            const char *device,
                            int partnum);
</pre>
<p>Return the type GUID of numbered GPT partition &quot;partnum&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.21.1)</p> <h3>guestfs_part_get_mbr_id</h3>
<pre> int
 guestfs_part_get_mbr_id (guestfs_h *g,
                          const char *device,
                          int partnum);
</pre>
<p>Returns the MBR type byte (also known as the ID byte) from the numbered partition &quot;partnum&quot;.</p>
<p>Note that only MBR (old DOS-style) partitions have type bytes. You will get undefined results for other partition table types (see &quot;guestfs_part_get_parttype&quot;).</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.3.2)</p> <h3>guestfs_part_get_mbr_part_type</h3>
<pre> char *
 guestfs_part_get_mbr_part_type (guestfs_h *g,
                                 const char *device,
                                 int partnum);
</pre>
<p>This returns the partition type of an MBR partition numbered &quot;partnum&quot; on device &quot;device&quot;.</p>
<p>It returns &quot;primary&quot;, &quot;logical&quot;, or &quot;extended&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.29.32)</p> <h3>guestfs_part_get_name</h3>
<pre> char *
 guestfs_part_get_name (guestfs_h *g,
                        const char *device,
                        int partnum);
</pre>
<p>This gets the partition name on partition numbered &quot;partnum&quot; on device &quot;device&quot;. Note that partitions are numbered from 1.</p>
<p>The partition name can only be read on certain types of partition table. This works on &quot;gpt&quot; but not on &quot;mbr&quot; partitions.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.25.33)</p> <h3>guestfs_part_get_parttype</h3>
<pre> char *
 guestfs_part_get_parttype (guestfs_h *g,
                            const char *device);
</pre>
<p>This command examines the partition table on &quot;device&quot; and returns the partition table type (format) being used.</p>
<p>Common return values include: &quot;msdos&quot; (a DOS/Windows style MBR partition table), &quot;gpt&quot; (a GPT/EFI-style partition table). Other values are possible, although unusual. See &quot;guestfs_part_init&quot; for a full list.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.0.78)</p> <h3>guestfs_part_init</h3>
<pre> int
 guestfs_part_init (guestfs_h *g,
                    const char *device,
                    const char *parttype);
</pre>
<p>This creates an empty partition table on &quot;device&quot; of one of the partition types listed below. Usually &quot;parttype&quot; should be either &quot;msdos&quot; or &quot;gpt&quot; (for large disks).</p>
<p>Initially there are no partitions. Following this, you should call &quot;guestfs_part_add&quot; for each partition required.</p>
<p>Possible values for &quot;parttype&quot; are:</p>
<dl> 
<dt>&quot;efi&quot;</dt> 
 
<dt>&quot;gpt&quot;</dt> 
<dd>Intel EFI / GPT partition table. <p>This is recommended for &gt;= 2 TB partitions that will be accessed from Linux and Intel-based Mac OS X. It also has limited backwards compatibility with the &quot;mbr&quot; format.</p> </dd> 
<dt>&quot;mbr&quot;</dt> 
 
<dt>&quot;msdos&quot;</dt> 
<dd>The standard PC &quot;Master Boot Record&quot; (MBR) format used by MS-DOS and Windows. This partition type will <b>only</b> work for device sizes up to 2 TB. For large disks we recommend using &quot;gpt&quot;.</dd>
</dl>
<p>Other partition table types that may work but are not supported include:</p>
<dl> 
<dt>&quot;aix&quot;</dt> 
<dd>AIX disk labels.</dd> 
<dt>&quot;amiga&quot;</dt> 
 
<dt>&quot;rdb&quot;</dt> 
<dd>Amiga &quot;Rigid Disk Block&quot; format.</dd> 
<dt>&quot;bsd&quot;</dt> 
<dd>BSD disk labels.</dd> 
<dt>&quot;dasd&quot;</dt> 
<dd>DASD, used on IBM mainframes.</dd> 
<dt>&quot;dvh&quot;</dt> 
<dd>MIPS/SGI volumes.</dd> 
<dt>&quot;mac&quot;</dt> 
<dd>Old Mac partition format. Modern Macs use &quot;gpt&quot;.</dd> 
<dt>&quot;pc98&quot;</dt> 
<dd>NEC PC-98 format, common in Japan apparently.</dd> 
<dt>&quot;sun&quot;</dt> 
<dd>Sun disk labels.</dd>
</dl>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.78)</p> <h3>guestfs_part_list</h3>
<pre> struct guestfs_partition_list *
 guestfs_part_list (guestfs_h *g,
                    const char *device);
</pre>
<p>This command parses the partition table on &quot;device&quot; and returns the list of partitions found.</p>
<p>The fields in the returned structure are:</p>
<dl> 
<dt>&quot;part_num&quot;</dt> 
<dd>Partition number, counting from 1.</dd> 
<dt>&quot;part_start&quot;</dt> 
<dd>Start of the partition <i>in bytes</i>. To get sectors you have to divide by the device’s sector size, see &quot;guestfs_blockdev_getss&quot;.</dd> 
<dt>&quot;part_end&quot;</dt> 
<dd>End of the partition in bytes.</dd> 
<dt>&quot;part_size&quot;</dt> 
<dd>Size of the partition in bytes.</dd>
</dl>
<p>This function returns a &quot;struct guestfs_partition_list *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_partition_list&quot;</i><i> after use</i>.</p>
<p>(Added in 1.0.78)</p> <h3>guestfs_part_resize</h3>
<pre> int
 guestfs_part_resize (guestfs_h *g,
                      const char *device,
                      int partnum,
                      int64_t endsect);
</pre>
<p>This command resizes the partition numbered &quot;partnum&quot; on &quot;device&quot; by moving the end position.</p>
<p>Note that this does not modify any filesystem present in the partition. If you wish to do this, you will need to use filesystem resizing commands like &quot;guestfs_resize2fs&quot;.</p>
<p>When growing a partition you will want to grow the filesystem afterwards, but when shrinking, you need to shrink the filesystem before the partition.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.37.20)</p> <h3>guestfs_part_set_bootable</h3>
<pre> int
 guestfs_part_set_bootable (guestfs_h *g,
                            const char *device,
                            int partnum,
                            int bootable);
</pre>
<p>This sets the bootable flag on partition numbered &quot;partnum&quot; on device &quot;device&quot;. Note that partitions are numbered from 1.</p>
<p>The bootable flag is used by some operating systems (notably Windows) to determine which partition to boot from. It is by no means universally recognized.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.78)</p> <h3>guestfs_part_set_disk_guid</h3>
<pre> int
 guestfs_part_set_disk_guid (guestfs_h *g,
                             const char *device,
                             const char *guid);
</pre>
<p>Set the disk identifier (GUID) of a GPT-partitioned &quot;device&quot; to &quot;guid&quot;. Return an error if the partition table of &quot;device&quot; isn't GPT, or if &quot;guid&quot; is not a valid GUID.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.33.2)</p> <h3>guestfs_part_set_disk_guid_random</h3>
<pre> int
 guestfs_part_set_disk_guid_random (guestfs_h *g,
                                    const char *device);
</pre>
<p>Set the disk identifier (GUID) of a GPT-partitioned &quot;device&quot; to a randomly generated value. Return an error if the partition table of &quot;device&quot; isn't GPT.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.33.2)</p> <h3>guestfs_part_set_gpt_attributes</h3>
<pre> int
 guestfs_part_set_gpt_attributes (guestfs_h *g,
                                  const char *device,
                                  int partnum,
                                  int64_t attributes);
</pre>
<p>Set the attribute flags of numbered GPT partition &quot;partnum&quot; to &quot;attributes&quot;. Return an error if the partition table of &quot;device&quot; isn't GPT.</p>
<p>See https://en.wikipedia.org/wiki/GUID_Partition_Table#Partition_entries for a useful list of partition attributes.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.21.1)</p> <h3>guestfs_part_set_gpt_guid</h3>
<pre> int
 guestfs_part_set_gpt_guid (guestfs_h *g,
                            const char *device,
                            int partnum,
                            const char *guid);
</pre>
<p>Set the GUID of numbered GPT partition &quot;partnum&quot; to &quot;guid&quot;. Return an error if the partition table of &quot;device&quot; isn't GPT, or if &quot;guid&quot; is not a valid GUID.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.29.25)</p> <h3>guestfs_part_set_gpt_type</h3>
<pre> int
 guestfs_part_set_gpt_type (guestfs_h *g,
                            const char *device,
                            int partnum,
                            const char *guid);
</pre>
<p>Set the type GUID of numbered GPT partition &quot;partnum&quot; to &quot;guid&quot;. Return an error if the partition table of &quot;device&quot; isn't GPT, or if &quot;guid&quot; is not a valid GUID.</p>
<p>See https://en.wikipedia.org/wiki/GUID_Partition_Table#Partition_type_GUIDs for a useful list of type GUIDs.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.21.1)</p> <h3>guestfs_part_set_mbr_id</h3>
<pre> int
 guestfs_part_set_mbr_id (guestfs_h *g,
                          const char *device,
                          int partnum,
                          int idbyte);
</pre>
<p>Sets the MBR type byte (also known as the ID byte) of the numbered partition &quot;partnum&quot; to &quot;idbyte&quot;. Note that the type bytes quoted in most documentation are in fact hexadecimal numbers, but usually documented without any leading &quot;0x&quot; which might be confusing.</p>
<p>Note that only MBR (old DOS-style) partitions have type bytes. You will get undefined results for other partition table types (see &quot;guestfs_part_get_parttype&quot;).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.3.2)</p> <h3>guestfs_part_set_name</h3>
<pre> int
 guestfs_part_set_name (guestfs_h *g,
                        const char *device,
                        int partnum,
                        const char *name);
</pre>
<p>This sets the partition name on partition numbered &quot;partnum&quot; on device &quot;device&quot;. Note that partitions are numbered from 1.</p>
<p>The partition name can only be set on certain types of partition table. This works on &quot;gpt&quot; but not on &quot;mbr&quot; partitions.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.78)</p> <h3>guestfs_part_to_dev</h3>
<pre> char *
 guestfs_part_to_dev (guestfs_h *g,
                      const char *partition);
</pre>
<p>This function takes a partition name (eg. &quot;/dev/sdb1&quot;) and removes the partition number, returning the device name (eg. &quot;/dev/sdb&quot;).</p>
<p>The named partition must exist, for example as a string returned from &quot;guestfs_list_partitions&quot;.</p>
<p>See also &quot;guestfs_part_to_partnum&quot;, &quot;guestfs_device_index&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.5.15)</p> <h3>guestfs_part_to_partnum</h3>
<pre> int
 guestfs_part_to_partnum (guestfs_h *g,
                          const char *partition);
</pre>
<p>This function takes a partition name (eg. &quot;/dev/sdb1&quot;) and returns the partition number (eg. 1).</p>
<p>The named partition must exist, for example as a string returned from &quot;guestfs_list_partitions&quot;.</p>
<p>See also &quot;guestfs_part_to_dev&quot;.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.13.25)</p> <h3>guestfs_ping_daemon</h3>
<pre> int
 guestfs_ping_daemon (guestfs_h *g);
</pre>
<p>This is a test probe into the guestfs daemon running inside the libguestfs appliance. Calling this function checks that the daemon responds to the ping message, without affecting the daemon or attached block device(s) in any other way.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.18)</p> <h3>guestfs_pread</h3>
<pre> char *
 guestfs_pread (guestfs_h *g,
                const char *path,
                int count,
                int64_t offset,
                size_t *size_r);
</pre>
<p>This command lets you read part of a file. It reads &quot;count&quot; bytes of the file, starting at &quot;offset&quot;, from file &quot;path&quot;.</p>
<p>This may read fewer bytes than requested. For further details see the <b><a href="/docs/linux/man/2-pread/">pread</a></b>(2) system call.</p>
<p>See also &quot;guestfs_pwrite&quot;, &quot;guestfs_pread_device&quot;.</p>
<p>This function returns a buffer, or NULL on error. The size of the returned buffer is written to *size_r. <i>The caller must free the returned buffer after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.0.77)</p> <h3>guestfs_pread_device</h3>
<pre> char *
 guestfs_pread_device (guestfs_h *g,
                       const char *device,
                       int count,
                       int64_t offset,
                       size_t *size_r);
</pre>
<p>This command lets you read part of a block device. It reads &quot;count&quot; bytes of &quot;device&quot;, starting at &quot;offset&quot;.</p>
<p>This may read fewer bytes than requested. For further details see the <b><a href="/docs/linux/man/2-pread/">pread</a></b>(2) system call.</p>
<p>See also &quot;guestfs_pread&quot;.</p>
<p>This function returns a buffer, or NULL on error. The size of the returned buffer is written to *size_r. <i>The caller must free the returned buffer after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.5.21)</p> <h3>guestfs_pvchange_uuid</h3>
<pre> int
 guestfs_pvchange_uuid (guestfs_h *g,
                        const char *device);
</pre>
<p>Generate a new random UUID for the physical volume &quot;device&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.26)</p> <h3>guestfs_pvchange_uuid_all</h3>
<pre> int
 guestfs_pvchange_uuid_all (guestfs_h *g);
</pre>
<p>Generate new random UUIDs for all physical volumes.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.26)</p> <h3>guestfs_pvcreate</h3>
<pre> int
 guestfs_pvcreate (guestfs_h *g,
                   const char *device);
</pre>
<p>This creates an LVM physical volume on the named &quot;device&quot;, where &quot;device&quot; should usually be a partition name such as <i>/dev/sda1</i>.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 0.8)</p> <h3>guestfs_pvremove</h3>
<pre> int
 guestfs_pvremove (guestfs_h *g,
                   const char *device);
</pre>
<p>This wipes a physical volume &quot;device&quot; so that LVM will no longer recognise it.</p>
<p>The implementation uses the <b><a href="/docs/linux/man/8-pvremove/">pvremove</a></b>(8) command which refuses to wipe physical volumes that contain any volume groups, so you have to remove those first.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.13)</p> <h3>guestfs_pvresize</h3>
<pre> int
 guestfs_pvresize (guestfs_h *g,
                   const char *device);
</pre>
<p>This resizes (expands or shrinks) an existing LVM physical volume to match the new size of the underlying device.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.26)</p> <h3>guestfs_pvresize_size</h3>
<pre> int
 guestfs_pvresize_size (guestfs_h *g,
                        const char *device,
                        int64_t size);
</pre>
<p>This command is the same as &quot;guestfs_pvresize&quot; except that it allows you to specify the new size (in bytes) explicitly.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.3.14)</p> <h3>guestfs_pvs</h3>
<pre> char **
 guestfs_pvs (guestfs_h *g);
</pre>
<p>List all the physical volumes detected. This is the equivalent of the <b><a href="/docs/linux/man/8-pvs/">pvs</a></b>(8) command.</p>
<p>This returns a list of just the device names that contain PVs (eg. <i>/dev/sda2</i>).</p>
<p>See also &quot;guestfs_pvs_full&quot;.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 0.4)</p> <h3>guestfs_pvs_full</h3>
<pre> struct guestfs_lvm_pv_list *
 guestfs_pvs_full (guestfs_h *g);
</pre>
<p>List all the physical volumes detected. This is the equivalent of the <b><a href="/docs/linux/man/8-pvs/">pvs</a></b>(8) command. The &quot;full&quot; version includes all fields.</p>
<p>This function returns a &quot;struct guestfs_lvm_pv_list *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_lvm_pv_list&quot;</i><i> after use</i>.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 0.4)</p> <h3>guestfs_pvuuid</h3>
<pre> char *
 guestfs_pvuuid (guestfs_h *g,
                 const char *device);
</pre>
<p>This command returns the UUID of the LVM PV &quot;device&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.0.87)</p> <h3>guestfs_pwrite</h3>
<pre> int
 guestfs_pwrite (guestfs_h *g,
                 const char *path,
                 const char *content,
                 size_t content_size,
                 int64_t offset);
</pre>
<p>This command writes to part of a file. It writes the data buffer &quot;content&quot; to the file &quot;path&quot; starting at offset &quot;offset&quot;.</p>
<p>This command implements the <b><a href="/docs/linux/man/2-pwrite/">pwrite</a></b>(2) system call, and like that system call it may not write the full data requested. The return value is the number of bytes that were actually written to the file. This could even be 0, although short writes are unlikely for regular files in ordinary circumstances.</p>
<p>See also &quot;guestfs_pread&quot;, &quot;guestfs_pwrite_device&quot;.</p>
<p>On error this function returns -1.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.3.14)</p> <h3>guestfs_pwrite_device</h3>
<pre> int
 guestfs_pwrite_device (guestfs_h *g,
                        const char *device,
                        const char *content,
                        size_t content_size,
                        int64_t offset);
</pre>
<p>This command writes to part of a device. It writes the data buffer &quot;content&quot; to &quot;device&quot; starting at offset &quot;offset&quot;.</p>
<p>This command implements the <b><a href="/docs/linux/man/2-pwrite/">pwrite</a></b>(2) system call, and like that system call it may not write the full data requested (although short writes to disk devices and partitions are probably impossible with standard Linux kernels).</p>
<p>See also &quot;guestfs_pwrite&quot;.</p>
<p>On error this function returns -1.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.5.20)</p> <h3>guestfs_read_file</h3>
<pre> char *
 guestfs_read_file (guestfs_h *g,
                    const char *path,
                    size_t *size_r);
</pre>
<p>This call returns the contents of the file &quot;path&quot; as a buffer.</p>
<p>Unlike &quot;guestfs_cat&quot;, this function can correctly handle files that contain embedded ASCII NUL characters.</p>
<p>This function returns a buffer, or NULL on error. The size of the returned buffer is written to *size_r. <i>The caller must free the returned buffer after use</i>.</p>
<p>(Added in 1.0.63)</p> <h3>guestfs_read_lines</h3>
<pre> char **
 guestfs_read_lines (guestfs_h *g,
                     const char *path);
</pre>
<p>Return the contents of the file named &quot;path&quot;.</p>
<p>The file contents are returned as a list of lines. Trailing &quot;LF&quot; and &quot;CRLF&quot; character sequences are <i>not</i> returned.</p>
<p>Note that this function cannot correctly handle binary files (specifically, files containing &quot;\0&quot; character which is treated as end of string). For those you need to use the &quot;guestfs_read_file&quot; function and split the buffer into lines yourself.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 0.7)</p> <h3>guestfs_readdir</h3>
<pre> struct guestfs_dirent_list *
 guestfs_readdir (guestfs_h *g,
                  const char *dir);
</pre>
<p>This returns the list of directory entries in directory &quot;dir&quot;.</p>
<p>All entries in the directory are returned, including &quot;.&quot; and &quot;..&quot;. The entries are <i>not</i> sorted, but returned in the same order as the underlying filesystem.</p>
<p>Also this call returns basic file type information about each file. The &quot;ftyp&quot; field will contain one of the following characters:</p>
<dl> 
<dt>'b'</dt> 
<dd>Block special</dd> 
<dt>'c'</dt> 
<dd>Char special</dd> 
<dt>'d'</dt> 
<dd>Directory</dd> 
<dt>'f'</dt> 
<dd>FIFO (named pipe)</dd> 
<dt>'l'</dt> 
<dd>Symbolic link</dd> 
<dt>'r'</dt> 
<dd>Regular file</dd> 
<dt>'s'</dt> 
<dd>Socket</dd> 
<dt>'u'</dt> 
<dd>Unknown file type</dd> 
<dt>'?'</dt> 
<dd>The <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3) call returned a &quot;d_type&quot; field with an unexpected value</dd>
</dl>
<p>This function is primarily intended for use by programs. To get a simple list of names, use &quot;guestfs_ls&quot;. To get a printable directory for human consumption, use &quot;guestfs_ll&quot;.</p>
<p>This function returns a &quot;struct guestfs_dirent_list *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_dirent_list&quot;</i><i> after use</i>.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>(Added in 1.0.55)</p> <h3>guestfs_readlink</h3>
<pre> char *
 guestfs_readlink (guestfs_h *g,
                   const char *path);
</pre>
<p>This command reads the target of a symbolic link.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_readlinklist</h3>
<pre> char **
 guestfs_readlinklist (guestfs_h *g,
                       const char *path,
                       char *const *names);
</pre>
<p>This call allows you to do a &quot;readlink&quot; operation on multiple files, where all files are in the directory &quot;path&quot;. &quot;names&quot; is the list of files from this directory.</p>
<p>On return you get a list of strings, with a one-to-one correspondence to the &quot;names&quot; list. Each string is the value of the symbolic link.</p>
<p>If the <b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2) operation fails on any name, then the corresponding result string is the empty string &quot;&quot;. However the whole operation is completed even if there were <b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2) errors, and so you can call this function with names where you don't know if they are symbolic links already (albeit slightly less efficient).</p>
<p>This call is intended for programs that want to efficiently list a directory contents without making many round-trips.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.0.77)</p> <h3>guestfs_realpath</h3>
<pre> char *
 guestfs_realpath (guestfs_h *g,
                   const char *path);
</pre>
<p>Return the canonicalized absolute pathname of &quot;path&quot;. The returned path has no &quot;.&quot;, &quot;..&quot; or symbolic link path elements.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_remount</h3>
<pre> int
 guestfs_remount (guestfs_h *g,
                  const char *mountpoint,
                  ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_REMOUNT_RW, int rw,
</pre>
<p>This call allows you to change the &quot;rw&quot; (readonly/read-write) flag on an already mounted filesystem at &quot;mountpoint&quot;, converting a readonly filesystem to be read-write, or vice-versa.</p>
<p>Note that at the moment you must supply the &quot;optional&quot; &quot;rw&quot; parameter. In future we may allow other flags to be adjusted.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.23.2)</p> <h3>guestfs_remount_va</h3>
<pre> int
 guestfs_remount_va (guestfs_h *g,
                     const char *mountpoint,
                     va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_remount&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_remount_argv</h3>
<pre> int
 guestfs_remount_argv (guestfs_h *g,
                       const char *mountpoint,
                       const struct guestfs_remount_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_remount&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_remove_drive</h3>
<pre> int
 guestfs_remove_drive (guestfs_h *g,
                       const char *label);
</pre>
<p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This call does nothing and returns an error.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.19.49)</p> <h3>guestfs_removexattr</h3>
<pre> int
 guestfs_removexattr (guestfs_h *g,
                      const char *xattr,
                      const char *path);
</pre>
<p>This call removes the extended attribute named &quot;xattr&quot; of the file &quot;path&quot;.</p>
<p>See also: &quot;guestfs_lremovexattr&quot;, <b><a href="/docs/linux/man/5-attr/">attr</a></b>(5).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;linuxxattrs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.59)</p> <h3>guestfs_rename</h3>
<pre> int
 guestfs_rename (guestfs_h *g,
                 const char *oldpath,
                 const char *newpath);
</pre>
<p>Rename a file to a new place on the same filesystem. This is the same as the Linux <b><a href="/docs/linux/man/2-rename/">rename</a></b>(2) system call. In most cases you are better to use &quot;guestfs_mv&quot; instead.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.21.5)</p> <h3>guestfs_resize2fs</h3>
<pre> int
 guestfs_resize2fs (guestfs_h *g,
                    const char *device);
</pre>
<p>This resizes an ext2, ext3 or ext4 filesystem to match the size of the underlying device.</p>
<p>See also &quot;RESIZE2FS ERRORS&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.27)</p> <h3>guestfs_resize2fs_M</h3>
<pre> int
 guestfs_resize2fs_M (guestfs_h *g,
                      const char *device);
</pre>
<p>This command is the same as &quot;guestfs_resize2fs&quot;, but the filesystem is resized to its minimum size. This works like the <i>-M</i> option to the <b><a href="/docs/linux/man/8-resize2fs/">resize2fs</a></b>(8) command.</p>
<p>To get the resulting size of the filesystem you should call &quot;guestfs_tune2fs_l&quot; and read the &quot;Block size&quot; and &quot;Block count&quot; values. These two numbers, multiplied together, give the resulting size of the minimal filesystem in bytes.</p>
<p>See also &quot;RESIZE2FS ERRORS&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.9.4)</p> <h3>guestfs_resize2fs_size</h3>
<pre> int
 guestfs_resize2fs_size (guestfs_h *g,
                         const char *device,
                         int64_t size);
</pre>
<p>This command is the same as &quot;guestfs_resize2fs&quot; except that it allows you to specify the new size (in bytes) explicitly.</p>
<p>See also &quot;RESIZE2FS ERRORS&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.3.14)</p> <h3>guestfs_rm</h3>
<pre> int
 guestfs_rm (guestfs_h *g,
             const char *path);
</pre>
<p>Remove the single file &quot;path&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.8)</p> <h3>guestfs_rm_f</h3>
<pre> int
 guestfs_rm_f (guestfs_h *g,
               const char *path);
</pre>
<p>Remove the file &quot;path&quot;.</p>
<p>If the file doesn't exist, that error is ignored. (Other errors, eg. I/O errors or bad paths, are not ignored)</p>
<p>This call cannot remove directories. Use &quot;guestfs_rmdir&quot; to remove an empty directory, or &quot;guestfs_rm_rf&quot; to remove directories recursively.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.19.42)</p> <h3>guestfs_rm_rf</h3>
<pre> int
 guestfs_rm_rf (guestfs_h *g,
                const char *path);
</pre>
<p>Remove the file or directory &quot;path&quot;, recursively removing the contents if its a directory. This is like the &quot;rm -rf&quot; shell command.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.8)</p> <h3>guestfs_rmdir</h3>
<pre> int
 guestfs_rmdir (guestfs_h *g,
                const char *path);
</pre>
<p>Remove the single directory &quot;path&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.8)</p> <h3>guestfs_rmmountpoint</h3>
<pre> int
 guestfs_rmmountpoint (guestfs_h *g,
                       const char *exemptpath);
</pre>
<p>This call removes a mountpoint that was previously created with &quot;guestfs_mkmountpoint&quot;. See &quot;guestfs_mkmountpoint&quot; for full details.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.62)</p> <h3>guestfs_rsync</h3>
<pre> int
 guestfs_rsync (guestfs_h *g,
                const char *src,
                const char *dest,
                ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_RSYNC_ARCHIVE, int archive,
 GUESTFS_RSYNC_DELETEDEST, int deletedest,
</pre>
<p>This call may be used to copy or synchronize two directories under the same libguestfs handle. This uses the <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) program which uses a fast algorithm that avoids copying files unnecessarily.</p>
<p>&quot;src&quot; and &quot;dest&quot; are the source and destination directories. Files are copied from &quot;src&quot; to &quot;dest&quot;.</p>
<p>The optional arguments are:</p>
<dl> 
<dt>&quot;archive&quot;</dt> 
<dd>Turns on archive mode. This is the same as passing the <i>--archive</i> flag to &quot;rsync&quot;.</dd> 
<dt>&quot;deletedest&quot;</dt> 
<dd>Delete files at the destination that do not exist at the source.</dd>
</dl>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;rsync&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.29)</p> <h3>guestfs_rsync_va</h3>
<pre> int
 guestfs_rsync_va (guestfs_h *g,
                   const char *src,
                   const char *dest,
                   va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_rsync&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_rsync_argv</h3>
<pre> int
 guestfs_rsync_argv (guestfs_h *g,
                     const char *src,
                     const char *dest,
                     const struct guestfs_rsync_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_rsync&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_rsync_in</h3>
<pre> int
 guestfs_rsync_in (guestfs_h *g,
                   const char *remote,
                   const char *dest,
                   ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_RSYNC_IN_ARCHIVE, int archive,
 GUESTFS_RSYNC_IN_DELETEDEST, int deletedest,
</pre>
<p>This call may be used to copy or synchronize the filesystem on the host or on a remote computer with the filesystem within libguestfs. This uses the <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) program which uses a fast algorithm that avoids copying files unnecessarily.</p>
<p>This call only works if the network is enabled. See &quot;guestfs_set_network&quot; or the <i>--network</i> option to various tools like <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</p>
<p>Files are copied from the remote server and directory specified by &quot;remote&quot; to the destination directory &quot;dest&quot;.</p>
<p>The format of the remote server string is defined by <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1). Note that there is no way to supply a password or passphrase so the target must be set up not to require one.</p>
<p>The optional arguments are the same as those of &quot;guestfs_rsync&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;rsync&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.29)</p> <h3>guestfs_rsync_in_va</h3>
<pre> int
 guestfs_rsync_in_va (guestfs_h *g,
                      const char *remote,
                      const char *dest,
                      va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_rsync_in&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_rsync_in_argv</h3>
<pre> int
 guestfs_rsync_in_argv (guestfs_h *g,
                        const char *remote,
                        const char *dest,
                        const struct guestfs_rsync_in_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_rsync_in&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_rsync_out</h3>
<pre> int
 guestfs_rsync_out (guestfs_h *g,
                    const char *src,
                    const char *remote,
                    ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_RSYNC_OUT_ARCHIVE, int archive,
 GUESTFS_RSYNC_OUT_DELETEDEST, int deletedest,
</pre>
<p>This call may be used to copy or synchronize the filesystem within libguestfs with a filesystem on the host or on a remote computer. This uses the <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) program which uses a fast algorithm that avoids copying files unnecessarily.</p>
<p>This call only works if the network is enabled. See &quot;guestfs_set_network&quot; or the <i>--network</i> option to various tools like <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</p>
<p>Files are copied from the source directory &quot;src&quot; to the remote server and directory specified by &quot;remote&quot;.</p>
<p>The format of the remote server string is defined by <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1). Note that there is no way to supply a password or passphrase so the target must be set up not to require one.</p>
<p>The optional arguments are the same as those of &quot;guestfs_rsync&quot;.</p>
<p>Globbing does not happen on the &quot;src&quot; parameter. In programs which use the API directly you have to expand wildcards yourself (see &quot;guestfs_glob_expand&quot;). In guestfish you can use the &quot;glob&quot; command (see &quot;glob&quot; in <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1)), for example:</p>

<pre> &gt;&lt;fs&gt; glob rsync-out /* rsync://remote/
</pre>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;rsync&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.29)</p> <h3>guestfs_rsync_out_va</h3>
<pre> int
 guestfs_rsync_out_va (guestfs_h *g,
                       const char *src,
                       const char *remote,
                       va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_rsync_out&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_rsync_out_argv</h3>
<pre> int
 guestfs_rsync_out_argv (guestfs_h *g,
                         const char *src,
                         const char *remote,
                         const struct guestfs_rsync_out_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_rsync_out&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_scrub_device</h3>
<pre> int
 guestfs_scrub_device (guestfs_h *g,
                       const char *device);
</pre>
<p>This command writes patterns over &quot;device&quot; to make data retrieval more difficult.</p>
<p>It is an interface to the <b><a href="/docs/linux/man/1-scrub/">scrub</a></b>(1) program. See that manual page for more details.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;scrub&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.52)</p> <h3>guestfs_scrub_file</h3>
<pre> int
 guestfs_scrub_file (guestfs_h *g,
                     const char *file);
</pre>
<p>This command writes patterns over a file to make data retrieval more difficult.</p>
<p>The file is <i>removed</i> after scrubbing.</p>
<p>It is an interface to the <b><a href="/docs/linux/man/1-scrub/">scrub</a></b>(1) program. See that manual page for more details.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;scrub&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.52)</p> <h3>guestfs_scrub_freespace</h3>
<pre> int
 guestfs_scrub_freespace (guestfs_h *g,
                          const char *dir);
</pre>
<p>This command creates the directory &quot;dir&quot; and then fills it with files until the filesystem is full, and scrubs the files as for &quot;guestfs_scrub_file&quot;, and deletes them. The intention is to scrub any free space on the partition containing &quot;dir&quot;.</p>
<p>It is an interface to the <b><a href="/docs/linux/man/1-scrub/">scrub</a></b>(1) program. See that manual page for more details.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;scrub&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.52)</p> <h3>guestfs_selinux_relabel</h3>
<pre> int
 guestfs_selinux_relabel (guestfs_h *g,
                          const char *specfile,
                          const char *path,
                          ...);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_setfiles&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_SELINUX_RELABEL_FORCE, int force,
</pre>
<p>SELinux relabel parts of the filesystem.</p>
<p>The &quot;specfile&quot; parameter controls the policy spec file used. You have to parse &quot;/etc/selinux/config&quot; to find the correct SELinux policy and then pass the spec file, usually: &quot;/etc/selinux/&quot; + <i>selinuxtype</i> + &quot;/contexts/files/file_contexts&quot;.</p>
<p>The required &quot;path&quot; parameter is the top level directory where relabelling starts. Normally you should pass &quot;path&quot; as &quot;/&quot; to relabel the whole guest filesystem.</p>
<p>The optional &quot;force&quot; boolean controls whether the context is reset for customizable files, and also whether the user, role and range parts of the file context is changed.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;selinuxrelabel&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.33.43)</p> <h3>guestfs_selinux_relabel_va</h3>
<pre> int
 guestfs_selinux_relabel_va (guestfs_h *g,
                             const char *specfile,
                             const char *path,
                             va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_selinux_relabel&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_selinux_relabel_argv</h3>
<pre> int
 guestfs_selinux_relabel_argv (guestfs_h *g,
                               const char *specfile,
                               const char *path,
                               const struct guestfs_selinux_relabel_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_selinux_relabel&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_set_append</h3>
<pre> int
 guestfs_set_append (guestfs_h *g,
                     const char *append);
</pre>
<p>This function is used to add additional options to the libguestfs appliance kernel command line.</p>
<p>The default is &quot;NULL&quot; unless overridden by setting &quot;LIBGUESTFS_APPEND&quot; environment variable.</p>
<p>Setting &quot;append&quot; to &quot;NULL&quot; means <i>no</i> additional options are passed (libguestfs always adds a few of its own).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.26)</p> <h3>guestfs_set_attach_method</h3>
<pre> int
 guestfs_set_attach_method (guestfs_h *g,
                            const char *backend);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_set_backend&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>Set the method that libguestfs uses to connect to the backend guestfsd daemon.</p>
<p>See &quot;BACKEND&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.9.8)</p> <h3>guestfs_set_autosync</h3>
<pre> int
 guestfs_set_autosync (guestfs_h *g,
                       int autosync);
</pre>
<p>If &quot;autosync&quot; is true, this enables autosync. Libguestfs will make a best effort attempt to make filesystems consistent and synchronized when the handle is closed (also if the program exits without closing handles).</p>
<p>This is enabled by default (since libguestfs 1.5.24, previously it was disabled by default).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.3)</p> <h3>guestfs_set_backend</h3>
<pre> int
 guestfs_set_backend (guestfs_h *g,
                      const char *backend);
</pre>
<p>Set the method that libguestfs uses to connect to the backend guestfsd daemon.</p>
<p>This handle property was previously called the &quot;attach method&quot;.</p>
<p>See &quot;BACKEND&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.21.26)</p> <h3>guestfs_set_backend_setting</h3>
<pre> int
 guestfs_set_backend_setting (guestfs_h *g,
                              const char *name,
                              const char *val);
</pre>
<p>Append &quot;name=value&quot; to the backend settings string list. However if a string already exists matching &quot;name&quot; or beginning with &quot;name=&quot;, then that setting is replaced.</p>
<p>See &quot;BACKEND&quot;, &quot;BACKEND SETTINGS&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.27.2)</p> <h3>guestfs_set_backend_settings</h3>
<pre> int
 guestfs_set_backend_settings (guestfs_h *g,
                               char *const *settings);
</pre>
<p>Set a list of zero or more settings which are passed through to the current backend. Each setting is a string which is interpreted in a backend-specific way, or ignored if not understood by the backend.</p>
<p>The default value is an empty list, unless the environment variable &quot;LIBGUESTFS_BACKEND_SETTINGS&quot; was set when the handle was created. This environment variable contains a colon-separated list of settings.</p>
<p>This call replaces all backend settings. If you want to replace a single backend setting, see &quot;guestfs_set_backend_setting&quot;. If you want to clear a single backend setting, see &quot;guestfs_clear_backend_setting&quot;.</p>
<p>See &quot;BACKEND&quot;, &quot;BACKEND SETTINGS&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.25.24)</p> <h3>guestfs_set_cachedir</h3>
<pre> int
 guestfs_set_cachedir (guestfs_h *g,
                       const char *cachedir);
</pre>
<p>Set the directory used by the handle to store the appliance cache, when using a supermin appliance. The appliance is cached and shared between all handles which have the same effective user ID.</p>
<p>The environment variables &quot;LIBGUESTFS_CACHEDIR&quot; and &quot;TMPDIR&quot; control the default value: If &quot;LIBGUESTFS_CACHEDIR&quot; is set, then that is the default. Else if &quot;TMPDIR&quot; is set, then that is the default. Else <i>/var/tmp</i> is the default.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.19.58)</p> <h3>guestfs_set_direct</h3>
<pre> int
 guestfs_set_direct (guestfs_h *g,
                     int direct);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_internal_get_console_socket&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>If the direct appliance mode flag is enabled, then stdin and stdout are passed directly through to the appliance once it is launched.</p>
<p>One consequence of this is that log messages aren't caught by the library and handled by &quot;guestfs_set_log_message_callback&quot;, but go straight to stdout.</p>
<p>You probably don't want to use this unless you know what you are doing.</p>
<p>The default is disabled.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.72)</p> <h3>guestfs_set_e2attrs</h3>
<pre> int
 guestfs_set_e2attrs (guestfs_h *g,
                      const char *file,
                      const char *attrs,
                      ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_SET_E2ATTRS_CLEAR, int clear,
</pre>
<p>This sets or clears the file attributes &quot;attrs&quot; associated with the inode <i>file</i>.</p>
<p>&quot;attrs&quot; is a string of characters representing file attributes. See &quot;guestfs_get_e2attrs&quot; for a list of possible attributes. Not all attributes can be changed.</p>
<p>If optional boolean &quot;clear&quot; is not present or false, then the &quot;attrs&quot; listed are set in the inode.</p>
<p>If &quot;clear&quot; is true, then the &quot;attrs&quot; listed are cleared in the inode.</p>
<p>In both cases, other attributes not present in the &quot;attrs&quot; string are left unchanged.</p>
<p>These attributes are only present when the file is located on an ext2/3/4 filesystem. Using this call on other filesystem types will result in an error.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.17.31)</p> <h3>guestfs_set_e2attrs_va</h3>
<pre> int
 guestfs_set_e2attrs_va (guestfs_h *g,
                         const char *file,
                         const char *attrs,
                         va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_set_e2attrs&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_set_e2attrs_argv</h3>
<pre> int
 guestfs_set_e2attrs_argv (guestfs_h *g,
                           const char *file,
                           const char *attrs,
                           const struct guestfs_set_e2attrs_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_set_e2attrs&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_set_e2generation</h3>
<pre> int
 guestfs_set_e2generation (guestfs_h *g,
                           const char *file,
                           int64_t generation);
</pre>
<p>This sets the ext2 file generation of a file.</p>
<p>See &quot;guestfs_get_e2generation&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.17.31)</p> <h3>guestfs_set_e2label</h3>
<pre> int
 guestfs_set_e2label (guestfs_h *g,
                      const char *device,
                      const char *label);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_set_label&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This sets the ext2/3/4 filesystem label of the filesystem on &quot;device&quot; to &quot;label&quot;. Filesystem labels are limited to 16 characters.</p>
<p>You can use either &quot;guestfs_tune2fs_l&quot; or &quot;guestfs_get_e2label&quot; to return the existing label on a filesystem.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.15)</p> <h3>guestfs_set_e2uuid</h3>
<pre> int
 guestfs_set_e2uuid (guestfs_h *g,
                     const char *device,
                     const char *uuid);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_set_uuid&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This sets the ext2/3/4 filesystem UUID of the filesystem on &quot;device&quot; to &quot;uuid&quot;. The format of the UUID and alternatives such as &quot;clear&quot;, &quot;random&quot; and &quot;time&quot; are described in the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) manpage.</p>
<p>You can use &quot;guestfs_vfs_uuid&quot; to return the existing UUID of a filesystem.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.15)</p> <h3>guestfs_set_hv</h3>
<pre> int
 guestfs_set_hv (guestfs_h *g,
                 const char *hv);
</pre>
<p>Set the hypervisor binary that we will use. The hypervisor depends on the backend, but is usually the location of the qemu/KVM hypervisor.</p>
<p>You can also override this by setting the &quot;LIBGUESTFS_HV&quot; environment variable.</p>
<p>Note that you should call this function as early as possible after creating the handle. This is because some pre-launch operations depend on testing qemu features (by running &quot;qemu -help&quot;). If the qemu binary changes, we don't retest features, and so you might see inconsistent results. Using the environment variable &quot;LIBGUESTFS_HV&quot; is safest of all since that picks the qemu binary at the same time as the handle is created.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.23.17)</p> <h3>guestfs_set_identifier</h3>
<pre> int
 guestfs_set_identifier (guestfs_h *g,
                         const char *identifier);
</pre>
<p>This is an informative string which the caller may optionally set in the handle. It is printed in various places, allowing the current handle to be identified in debugging output.</p>
<p>One important place is when tracing is enabled. If the identifier string is not an empty string, then trace messages change from this:</p>

<pre> libguestfs: trace: get_tmpdir
 libguestfs: trace: get_tmpdir = &quot;/tmp&quot;
</pre>
<p>to this:</p>

<pre> libguestfs: trace: ID: get_tmpdir
 libguestfs: trace: ID: get_tmpdir = &quot;/tmp&quot;
</pre>
<p>where &quot;ID&quot; is the identifier string set by this call.</p>
<p>The identifier must only contain alphanumeric ASCII characters, underscore and minus sign. The default is the empty string.</p>
<p>See also &quot;guestfs_set_program&quot;, &quot;guestfs_set_trace&quot;, &quot;guestfs_get_identifier&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.31.14)</p> <h3>guestfs_set_label</h3>
<pre> int
 guestfs_set_label (guestfs_h *g,
                    const char *mountable,
                    const char *label);
</pre>
<p>Set the filesystem label on &quot;mountable&quot; to &quot;label&quot;.</p>
<p>Only some filesystem types support labels, and libguestfs supports setting labels on only a subset of these.</p>
<dl> 
<dt>ext2, ext3, ext4</dt> 
<dd>Labels are limited to 16 bytes.</dd> 
<dt>NTFS</dt> 
<dd>Labels are limited to 128 unicode characters.</dd> 
<dt>XFS</dt> 
<dd>The label is limited to 12 bytes. The filesystem must not be mounted when trying to set the label.</dd> 
<dt>btrfs</dt> 
<dd>The label is limited to 255 bytes and some characters are not allowed. Setting the label on a btrfs subvolume will set the label on its parent filesystem. The filesystem must not be mounted when trying to set the label.</dd> 
<dt>fat</dt> 
<dd>The label is limited to 11 bytes.</dd> 
<dt>swap</dt> 
<dd>The label is limited to 16 bytes.</dd>
</dl>
<p>If there is no support for changing the label for the type of the specified filesystem, set_label will fail and set errno as ENOTSUP.</p>
<p>To read the label on a filesystem, call &quot;guestfs_vfs_label&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.17.9)</p> <h3>guestfs_set_libvirt_requested_credential</h3>
<pre> int
 guestfs_set_libvirt_requested_credential (guestfs_h *g,
                                           int index,
                                           const char *cred,
                                           size_t cred_size);
</pre>
<p>After requesting the &quot;index&quot;'th credential from the user, call this function to pass the answer back to libvirt.</p>
<p>See &quot;LIBVIRT AUTHENTICATION&quot; for documentation and example code.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.19.52)</p> <h3>guestfs_set_libvirt_supported_credentials</h3>
<pre> int
 guestfs_set_libvirt_supported_credentials (guestfs_h *g,
                                            char *const *creds);
</pre>
<p>Call this function before setting an event handler for &quot;GUESTFS_EVENT_LIBVIRT_AUTH&quot;, to supply the list of credential types that the program knows how to process.</p>
<p>The &quot;creds&quot; list must be a non-empty list of strings. Possible strings are:</p>
<dl> 
<dt>&quot;username&quot;</dt> 
 
<dt>&quot;authname&quot;</dt> 
 
<dt>&quot;language&quot;</dt> 
 
<dt>&quot;cnonce&quot;</dt> 
 
<dt>&quot;passphrase&quot;</dt> 
 
<dt>&quot;echoprompt&quot;</dt> 
 
<dt>&quot;noechoprompt&quot;</dt> 
 
<dt>&quot;realm&quot;</dt> 
 
<dt>&quot;external&quot;</dt> 

</dl>
<p>See libvirt documentation for the meaning of these credential types.</p>
<p>See &quot;LIBVIRT AUTHENTICATION&quot; for documentation and example code.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.19.52)</p> <h3>guestfs_set_memsize</h3>
<pre> int
 guestfs_set_memsize (guestfs_h *g,
                      int memsize);
</pre>
<p>This sets the memory size in megabytes allocated to the hypervisor. This only has any effect if called before &quot;guestfs_launch&quot;.</p>
<p>You can also change this by setting the environment variable &quot;LIBGUESTFS_MEMSIZE&quot; before the handle is created.</p>
<p>For more information on the architecture of libguestfs, see <b>guestfs</b>(3).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.55)</p> <h3>guestfs_set_network</h3>
<pre> int
 guestfs_set_network (guestfs_h *g,
                      int network);
</pre>
<p>If &quot;network&quot; is true, then the network is enabled in the libguestfs appliance. The default is false.</p>
<p>This affects whether commands are able to access the network (see &quot;RUNNING COMMANDS&quot;).</p>
<p>You must call this before calling &quot;guestfs_launch&quot;, otherwise it has no effect.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.5.4)</p> <h3>guestfs_set_path</h3>
<pre> int
 guestfs_set_path (guestfs_h *g,
                   const char *searchpath);
</pre>
<p>Set the path that libguestfs searches for kernel and initrd.img.</p>
<p>The default is &quot;$libdir/guestfs&quot; unless overridden by setting &quot;LIBGUESTFS_PATH&quot; environment variable.</p>
<p>Setting &quot;path&quot; to &quot;NULL&quot; restores the default path.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.3)</p> <h3>guestfs_set_pgroup</h3>
<pre> int
 guestfs_set_pgroup (guestfs_h *g,
                     int pgroup);
</pre>
<p>If &quot;pgroup&quot; is true, child processes are placed into their own process group.</p>
<p>The practical upshot of this is that signals like &quot;SIGINT&quot; (from users pressing &quot;^C&quot;) won't be received by the child process.</p>
<p>The default for this flag is false, because usually you want &quot;^C&quot; to kill the subprocess. Guestfish sets this flag to true when used interactively, so that &quot;^C&quot; can cancel long-running commands gracefully (see &quot;guestfs_user_cancel&quot;).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.11.18)</p> <h3>guestfs_set_program</h3>
<pre> int
 guestfs_set_program (guestfs_h *g,
                      const char *program);
</pre>
<p>Set the program name. This is an informative string which the main program may optionally set in the handle.</p>
<p>When the handle is created, the program name in the handle is set to the basename from &quot;argv[0]&quot;. The program name can never be &quot;NULL&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.21.29)</p> <h3>guestfs_set_qemu</h3>
<pre> int
 guestfs_set_qemu (guestfs_h *g,
                   const char *hv);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_set_hv&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>Set the hypervisor binary (usually qemu) that we will use.</p>
<p>You can also override this by setting the &quot;LIBGUESTFS_HV&quot; environment variable.</p>
<p>Setting &quot;hv&quot; to &quot;NULL&quot; restores the default qemu binary.</p>
<p>Note that you should call this function as early as possible after creating the handle. This is because some pre-launch operations depend on testing qemu features (by running &quot;qemu -help&quot;). If the qemu binary changes, we don't retest features, and so you might see inconsistent results. Using the environment variable &quot;LIBGUESTFS_HV&quot; is safest of all since that picks the qemu binary at the same time as the handle is created.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.6)</p> <h3>guestfs_set_recovery_proc</h3>
<pre> int
 guestfs_set_recovery_proc (guestfs_h *g,
                            int recoveryproc);
</pre>
<p>If this is called with the parameter &quot;false&quot; then &quot;guestfs_launch&quot; does not create a recovery process. The purpose of the recovery process is to stop runaway hypervisor processes in the case where the main program aborts abruptly.</p>
<p>This only has any effect if called before &quot;guestfs_launch&quot;, and the default is true.</p>
<p>About the only time when you would want to disable this is if the main process will fork itself into the background (&quot;daemonize&quot; itself). In this case the recovery process thinks that the main program has disappeared and so kills the hypervisor, which is not very helpful.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.77)</p> <h3>guestfs_set_selinux</h3>
<pre> int
 guestfs_set_selinux (guestfs_h *g,
                      int selinux);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_selinux_relabel&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This sets the selinux flag that is passed to the appliance at boot time. The default is &quot;selinux=0&quot; (disabled).</p>
<p>Note that if SELinux is enabled, it is always in Permissive mode (&quot;enforcing=0&quot;).</p>
<p>For more information on the architecture of libguestfs, see <b>guestfs</b>(3).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.67)</p> <h3>guestfs_set_smp</h3>
<pre> int
 guestfs_set_smp (guestfs_h *g,
                  int smp);
</pre>
<p>Change the number of virtual CPUs assigned to the appliance. The default is 1. Increasing this may improve performance, though often it has no effect.</p>
<p>This function must be called before &quot;guestfs_launch&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.13.15)</p> <h3>guestfs_set_tmpdir</h3>
<pre> int
 guestfs_set_tmpdir (guestfs_h *g,
                     const char *tmpdir);
</pre>
<p>Set the directory used by the handle to store temporary files.</p>
<p>The environment variables &quot;LIBGUESTFS_TMPDIR&quot; and &quot;TMPDIR&quot; control the default value: If &quot;LIBGUESTFS_TMPDIR&quot; is set, then that is the default. Else if &quot;TMPDIR&quot; is set, then that is the default. Else <i>/tmp</i> is the default.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.19.58)</p> <h3>guestfs_set_trace</h3>
<pre> int
 guestfs_set_trace (guestfs_h *g,
                    int trace);
</pre>
<p>If the command trace flag is set to 1, then libguestfs calls, parameters and return values are traced.</p>
<p>If you want to trace C API calls into libguestfs (and other libraries) then possibly a better way is to use the external <b><a href="/docs/linux/man/1-ltrace/">ltrace</a></b>(1) command.</p>
<p>Command traces are disabled unless the environment variable &quot;LIBGUESTFS_TRACE&quot; is defined and set to 1.</p>
<p>Trace messages are normally sent to &quot;stderr&quot;, unless you register a callback to send them somewhere else (see &quot;guestfs_set_event_callback&quot;).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.69)</p> <h3>guestfs_set_uuid</h3>
<pre> int
 guestfs_set_uuid (guestfs_h *g,
                   const char *device,
                   const char *uuid);
</pre>
<p>Set the filesystem UUID on &quot;device&quot; to &quot;uuid&quot;. If this fails and the errno is ENOTSUP, means that there is no support for changing the UUID for the type of the specified filesystem.</p>
<p>Only some filesystem types support setting UUIDs.</p>
<p>To read the UUID on a filesystem, call &quot;guestfs_vfs_uuid&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.23.10)</p> <h3>guestfs_set_uuid_random</h3>
<pre> int
 guestfs_set_uuid_random (guestfs_h *g,
                          const char *device);
</pre>
<p>Set the filesystem UUID on &quot;device&quot; to a random UUID. If this fails and the errno is ENOTSUP, means that there is no support for changing the UUID for the type of the specified filesystem.</p>
<p>Only some filesystem types support setting UUIDs.</p>
<p>To read the UUID on a filesystem, call &quot;guestfs_vfs_uuid&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.29.50)</p> <h3>guestfs_set_verbose</h3>
<pre> int
 guestfs_set_verbose (guestfs_h *g,
                      int verbose);
</pre>
<p>If &quot;verbose&quot; is true, this turns on verbose messages.</p>
<p>Verbose messages are disabled unless the environment variable &quot;LIBGUESTFS_DEBUG&quot; is defined and set to 1.</p>
<p>Verbose messages are normally sent to &quot;stderr&quot;, unless you register a callback to send them somewhere else (see &quot;guestfs_set_event_callback&quot;).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.3)</p> <h3>guestfs_setcon</h3>
<pre> int
 guestfs_setcon (guestfs_h *g,
                 const char *context);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_selinux_relabel&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This sets the SELinux security context of the daemon to the string &quot;context&quot;.</p>
<p>See the documentation about SELINUX in <b>guestfs</b>(3).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;selinux&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.67)</p> <h3>guestfs_setfiles</h3>
<pre> int
 guestfs_setfiles (guestfs_h *g,
                   const char *specfile,
                   char *const *paths,
                   ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_SETFILES_FORCE, int force,
</pre>
<p>This invokes the SELinux &quot;setfiles&quot; command which is a low level tool used to relabel parts of the filesystem.</p>
<p>The &quot;specfile&quot; parameter controls the policy spec file used. You have to parse &quot;/etc/selinux/config&quot; to find the correct SELinux policy and then pass the spec file, usually: &quot;/etc/selinux/&quot; + <i>selinuxtype</i> + &quot;/contexts/files/file_contexts&quot;.</p>
<p>The required &quot;paths&quot; parameter is the list of top level directories where relabelling starts. &quot;setfiles&quot; will only relabel up to filesystem boundaries so, for example, passing just &quot;/&quot; will relabel the whole root filesystem, but no other mounted filesystems. If the list is empty, setfiles is not called.</p>
<p>The optional &quot;force&quot; boolean controls whether the context is reset for customizable files, and also whether the user, role and range parts of the file context is changed.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;selinuxrelabel&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.57.1)</p> <h3>guestfs_setfiles_va</h3>
<pre> int
 guestfs_setfiles_va (guestfs_h *g,
                      const char *specfile,
                      char *const *paths,
                      va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_setfiles&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_setfiles_argv</h3>
<pre> int
 guestfs_setfiles_argv (guestfs_h *g,
                        const char *specfile,
                        char *const *paths,
                        const struct guestfs_setfiles_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_setfiles&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_setxattr</h3>
<pre> int
 guestfs_setxattr (guestfs_h *g,
                   const char *xattr,
                   const char *val,
                   int vallen,
                   const char *path);
</pre>
<p>This call sets the extended attribute named &quot;xattr&quot; of the file &quot;path&quot; to the value &quot;val&quot; (of length &quot;vallen&quot;). The value is arbitrary 8 bit data.</p>
<p>See also: &quot;guestfs_lsetxattr&quot;, <b><a href="/docs/linux/man/5-attr/">attr</a></b>(5).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;linuxxattrs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.59)</p> <h3>guestfs_sfdisk</h3>
<pre> int
 guestfs_sfdisk (guestfs_h *g,
                 const char *device,
                 int cyls,
                 int heads,
                 int sectors,
                 char *const *lines);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_part_add&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This is a direct interface to the <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8) program for creating partitions on block devices.</p>
<p>&quot;device&quot; should be a block device, for example <i>/dev/sda</i>.</p>
<p>&quot;cyls&quot;, &quot;heads&quot; and &quot;sectors&quot; are the number of cylinders, heads and sectors on the device, which are passed directly to <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8) as the <i>-C</i>, <i>-H</i> and <i>-S</i> parameters. If you pass 0 for any of these, then the corresponding parameter is omitted. Usually for ‘large’ disks, you can just pass 0 for these, but for small (floppy-sized) disks, <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8) (or rather, the kernel) cannot work out the right geometry and you will need to tell it.</p>
<p>&quot;lines&quot; is a list of lines that we feed to <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8). For more information refer to the <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8) manpage.</p>
<p>To create a single partition occupying the whole disk, you would pass &quot;lines&quot; as a single element list, when the single element being the string &quot;,&quot; (comma).</p>
<p>See also: &quot;guestfs_sfdisk_l&quot;, &quot;guestfs_sfdisk_N&quot;, &quot;guestfs_part_init&quot;</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.8)</p> <h3>guestfs_sfdiskM</h3>
<pre> int
 guestfs_sfdiskM (guestfs_h *g,
                  const char *device,
                  char *const *lines);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_part_add&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This is a simplified interface to the &quot;guestfs_sfdisk&quot; command, where partition sizes are specified in megabytes only (rounded to the nearest cylinder) and you don't need to specify the cyls, heads and sectors parameters which were rarely if ever used anyway.</p>
<p>See also: &quot;guestfs_sfdisk&quot;, the <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8) manpage and &quot;guestfs_part_disk&quot;</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.55)</p> <h3>guestfs_sfdisk_N</h3>
<pre> int
 guestfs_sfdisk_N (guestfs_h *g,
                   const char *device,
                   int partnum,
                   int cyls,
                   int heads,
                   int sectors,
                   const char *line);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_part_add&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This runs <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8) option to modify just the single partition &quot;n&quot; (note: &quot;n&quot; counts from 1).</p>
<p>For other parameters, see &quot;guestfs_sfdisk&quot;. You should usually pass 0 for the cyls/heads/sectors parameters.</p>
<p>See also: &quot;guestfs_part_add&quot;</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.26)</p> <h3>guestfs_sfdisk_disk_geometry</h3>
<pre> char *
 guestfs_sfdisk_disk_geometry (guestfs_h *g,
                               const char *device);
</pre>
<p>This displays the disk geometry of &quot;device&quot; read from the partition table. Especially in the case where the underlying block device has been resized, this can be different from the kernel’s idea of the geometry (see &quot;guestfs_sfdisk_kernel_geometry&quot;).</p>
<p>The result is in human-readable format, and not designed to be parsed.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.0.26)</p> <h3>guestfs_sfdisk_kernel_geometry</h3>
<pre> char *
 guestfs_sfdisk_kernel_geometry (guestfs_h *g,
                                 const char *device);
</pre>
<p>This displays the kernel’s idea of the geometry of &quot;device&quot;.</p>
<p>The result is in human-readable format, and not designed to be parsed.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.0.26)</p> <h3>guestfs_sfdisk_l</h3>
<pre> char *
 guestfs_sfdisk_l (guestfs_h *g,
                   const char *device);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_part_list&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This displays the partition table on &quot;device&quot;, in the human-readable output of the <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8) command. It is not intended to be parsed.</p>
<p>See also: &quot;guestfs_part_list&quot;</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.0.26)</p> <h3>guestfs_sh</h3>
<pre> char *
 guestfs_sh (guestfs_h *g,
             const char *command);
</pre>
<p>This call runs a command from the guest filesystem via the guest’s <i>/bin/sh</i>.</p>
<p>This is like &quot;guestfs_command&quot;, but passes the command to:</p>

<pre> /bin/sh -c &quot;command&quot;
</pre>
<p>Depending on the guest’s shell, this usually results in wildcards being expanded, shell expressions being interpolated and so on.</p>
<p>All the provisos about &quot;guestfs_command&quot; apply to this call.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.0.50)</p> <h3>guestfs_sh_lines</h3>
<pre> char **
 guestfs_sh_lines (guestfs_h *g,
                   const char *command);
</pre>
<p>This is the same as &quot;guestfs_sh&quot;, but splits the result into a list of lines.</p>
<p>See also: &quot;guestfs_command_lines&quot;</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.0.50)</p> <h3>guestfs_sh_out</h3>
<pre> int
 guestfs_sh_out (guestfs_h *g,
                 const char *command,
                 const char *output);
</pre>
<p>This is the same as &quot;guestfs_sh&quot;, but streams the output back, handling the case where the output from the command is larger than the protocol limit.</p>
<p>See also: &quot;guestfs_command_out&quot;</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.55.6)</p> <h3>guestfs_shutdown</h3>
<pre> int
 guestfs_shutdown (guestfs_h *g);
</pre>
<p>This is the opposite of &quot;guestfs_launch&quot;. It performs an orderly shutdown of the backend process(es). If the autosync flag is set (which is the default) then the disk image is synchronized.</p>
<p>If the subprocess exits with an error then this function will return an error, which should <i>not</i> be ignored (it may indicate that the disk image could not be written out properly).</p>
<p>It is safe to call this multiple times. Extra calls are ignored.</p>
<p>This call does <i>not</i> close or free up the handle. You still need to call &quot;guestfs_close&quot; afterwards.</p>
<p>&quot;guestfs_close&quot; will call this if you don't do it explicitly, but note that any errors are ignored in that case.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.19.16)</p> <h3>guestfs_sleep</h3>
<pre> int
 guestfs_sleep (guestfs_h *g,
                int secs);
</pre>
<p>Sleep for &quot;secs&quot; seconds.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.41)</p> <h3>guestfs_stat</h3>
<pre> struct guestfs_stat *
 guestfs_stat (guestfs_h *g,
               const char *path);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_statns&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>Returns file information for the given &quot;path&quot;.</p>
<p>This is the same as the <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) system call.</p>
<p>This function returns a &quot;struct guestfs_stat *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_stat&quot;</i><i> after use</i>.</p>
<p>(Added in 1.9.2)</p> <h3>guestfs_statns</h3>
<pre> struct guestfs_statns *
 guestfs_statns (guestfs_h *g,
                 const char *path);
</pre>
<p>Returns file information for the given &quot;path&quot;.</p>
<p>This is the same as the <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) system call.</p>
<p>This function returns a &quot;struct guestfs_statns *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_statns&quot;</i><i> after use</i>.</p>
<p>(Added in 1.27.53)</p> <h3>guestfs_statvfs</h3>
<pre> struct guestfs_statvfs *
 guestfs_statvfs (guestfs_h *g,
                  const char *path);
</pre>
<p>Returns file system statistics for any mounted file system. &quot;path&quot; should be a file or directory in the mounted file system (typically it is the mount point itself, but it doesn't need to be).</p>
<p>This is the same as the <b><a href="/docs/linux/man/2-statvfs/">statvfs</a></b>(2) system call.</p>
<p>This function returns a &quot;struct guestfs_statvfs *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_statvfs&quot;</i><i> after use</i>.</p>
<p>(Added in 1.9.2)</p> <h3>guestfs_strings</h3>
<pre> char **
 guestfs_strings (guestfs_h *g,
                  const char *path);
</pre>
<p>This runs the <b><a href="/docs/linux/man/1-strings/">strings</a></b>(1) command on a file and returns the list of printable strings found.</p>
<p>The &quot;strings&quot; command has, in the past, had problems with parsing untrusted files. These are mitigated in the current version of libguestfs, but see &quot;CVE-2014-8484&quot;.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.0.22)</p> <h3>guestfs_strings_e</h3>
<pre> char **
 guestfs_strings_e (guestfs_h *g,
                    const char *encoding,
                    const char *path);
</pre>
<p>This is like the &quot;guestfs_strings&quot; command, but allows you to specify the encoding of strings that are looked for in the source file &quot;path&quot;.</p>
<p>Allowed encodings are:</p>
<dl> 
<dt>s</dt> 
<dd>Single 7-bit-byte characters like ASCII and the ASCII-compatible parts of ISO-8859-X (this is what &quot;guestfs_strings&quot; uses).</dd> 
<dt>S</dt> 
<dd>Single 8-bit-byte characters.</dd> 
<dt>b</dt> 
<dd>16-bit big endian strings such as those encoded in UTF-16BE or UCS-2BE.</dd> 
<dt>l (lower case letter L)</dt> 
<dd>16-bit little endian such as UTF-16LE and UCS-2LE. This is useful for examining binaries in Windows guests.</dd> 
<dt>B</dt> 
<dd>32-bit big endian such as UCS-4BE.</dd> 
<dt>L</dt> 
<dd>32-bit little endian such as UCS-4LE.</dd>
</dl>
<p>The returned strings are transcoded to UTF-8.</p>
<p>The &quot;strings&quot; command has, in the past, had problems with parsing untrusted files. These are mitigated in the current version of libguestfs, but see &quot;CVE-2014-8484&quot;.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.0.22)</p> <h3>guestfs_swapoff_device</h3>
<pre> int
 guestfs_swapoff_device (guestfs_h *g,
                         const char *device);
</pre>
<p>This command disables the libguestfs appliance swap device or partition named &quot;device&quot;. See &quot;guestfs_swapon_device&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_swapoff_file</h3>
<pre> int
 guestfs_swapoff_file (guestfs_h *g,
                       const char *file);
</pre>
<p>This command disables the libguestfs appliance swap on file.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_swapoff_label</h3>
<pre> int
 guestfs_swapoff_label (guestfs_h *g,
                        const char *label);
</pre>
<p>This command disables the libguestfs appliance swap on labeled swap partition.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_swapoff_uuid</h3>
<pre> int
 guestfs_swapoff_uuid (guestfs_h *g,
                       const char *uuid);
</pre>
<p>This command disables the libguestfs appliance swap partition with the given UUID.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;linuxfsuuid&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_swapon_device</h3>
<pre> int
 guestfs_swapon_device (guestfs_h *g,
                        const char *device);
</pre>
<p>This command enables the libguestfs appliance to use the swap device or partition named &quot;device&quot;. The increased memory is made available for all commands, for example those run using &quot;guestfs_command&quot; or &quot;guestfs_sh&quot;.</p>
<p>Note that you should not swap to existing guest swap partitions unless you know what you are doing. They may contain hibernation information, or other information that the guest doesn't want you to trash. You also risk leaking information about the host to the guest this way. Instead, attach a new host device to the guest and swap on that.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_swapon_file</h3>
<pre> int
 guestfs_swapon_file (guestfs_h *g,
                      const char *file);
</pre>
<p>This command enables swap to a file. See &quot;guestfs_swapon_device&quot; for other notes.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_swapon_label</h3>
<pre> int
 guestfs_swapon_label (guestfs_h *g,
                       const char *label);
</pre>
<p>This command enables swap to a labeled swap partition. See &quot;guestfs_swapon_device&quot; for other notes.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_swapon_uuid</h3>
<pre> int
 guestfs_swapon_uuid (guestfs_h *g,
                      const char *uuid);
</pre>
<p>This command enables swap to a swap partition with the given UUID. See &quot;guestfs_swapon_device&quot; for other notes.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;linuxfsuuid&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_sync</h3>
<pre> int
 guestfs_sync (guestfs_h *g);
</pre>
<p>This syncs the disk, so that any writes are flushed through to the underlying disk image.</p>
<p>You should always call this if you have modified a disk image, before closing the handle.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.3)</p> <h3>guestfs_syslinux</h3>
<pre> int
 guestfs_syslinux (guestfs_h *g,
                   const char *device,
                   ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_SYSLINUX_DIRECTORY, const char *directory,
</pre>
<p>Install the SYSLINUX bootloader on &quot;device&quot;.</p>
<p>The device parameter must be either a whole disk formatted as a FAT filesystem, or a partition formatted as a FAT filesystem. In the latter case, the partition should be marked as &quot;active&quot; (&quot;guestfs_part_set_bootable&quot;) and a Master Boot Record must be installed (eg. using &quot;guestfs_pwrite_device&quot;) on the first sector of the whole disk. The SYSLINUX package comes with some suitable Master Boot Records. See the <b><a href="/docs/linux/man/1-syslinux/">syslinux</a></b>(1) man page for further information.</p>
<p>The optional arguments are:</p>
<dl> 
<dt><i>directory</i></dt> 
<dd>Install SYSLINUX in the named subdirectory, instead of in the root directory of the FAT filesystem.</dd>
</dl>
<p>Additional configuration can be supplied to SYSLINUX by placing a file called <i>syslinux.cfg</i> on the FAT filesystem, either in the root directory, or under <i>directory</i> if that optional argument is being used. For further information about the contents of this file, see <b><a href="/docs/linux/man/1-syslinux/">syslinux</a></b>(1).</p>
<p>See also &quot;guestfs_extlinux&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;syslinux&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.21.27)</p> <h3>guestfs_syslinux_va</h3>
<pre> int
 guestfs_syslinux_va (guestfs_h *g,
                      const char *device,
                      va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_syslinux&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_syslinux_argv</h3>
<pre> int
 guestfs_syslinux_argv (guestfs_h *g,
                        const char *device,
                        const struct guestfs_syslinux_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_syslinux&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_tail</h3>
<pre> char **
 guestfs_tail (guestfs_h *g,
               const char *path);
</pre>
<p>This command returns up to the last 10 lines of a file as a list of strings.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.0.54)</p> <h3>guestfs_tail_n</h3>
<pre> char **
 guestfs_tail_n (guestfs_h *g,
                 int nrlines,
                 const char *path);
</pre>
<p>If the parameter &quot;nrlines&quot; is a positive number, this returns the last &quot;nrlines&quot; lines of the file &quot;path&quot;.</p>
<p>If the parameter &quot;nrlines&quot; is a negative number, this returns lines from the file &quot;path&quot;, starting with the &quot;-nrlines&quot;'th line.</p>
<p>If the parameter &quot;nrlines&quot; is zero, this returns an empty list.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.0.54)</p> <h3>guestfs_tar_in</h3>
<pre> int
 guestfs_tar_in (guestfs_h *g,
                 const char *tarfile,
                 const char *directory);
</pre>
<p>This function is provided for backwards compatibility with earlier versions of libguestfs. It simply calls &quot;guestfs_tar_in_opts&quot; with no optional arguments.</p>
<p>(Added in 1.0.3)</p> <h3>guestfs_tar_in_opts</h3>
<pre> int
 guestfs_tar_in_opts (guestfs_h *g,
                      const char *tarfile,
                      const char *directory,
                      ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_TAR_IN_OPTS_COMPRESS, const char *compress,
 GUESTFS_TAR_IN_OPTS_XATTRS, int xattrs,
 GUESTFS_TAR_IN_OPTS_SELINUX, int selinux,
 GUESTFS_TAR_IN_OPTS_ACLS, int acls,
 GUESTFS_TAR_IN_OPTS_KEEPDIRLINK, int keepdirlink,
</pre>
<p>This command uploads and unpacks local file &quot;tarfile&quot; into <i>directory</i>.</p>
<p>The optional &quot;compress&quot; flag controls compression. If not given, then the input should be an uncompressed tar file. Otherwise one of the following strings may be given to select the compression type of the input file: &quot;compress&quot;, &quot;gzip&quot;, &quot;bzip2&quot;, &quot;xz&quot;, &quot;lzop&quot;, &quot;lzma&quot;, &quot;zstd&quot;. (Note that not all builds of libguestfs will support all of these compression types).</p>
<p>The other optional arguments are:</p>
<dl> 
<dt>&quot;xattrs&quot;</dt> 
<dd>If set to true, extended attributes are restored from the tar file.</dd> 
<dt>&quot;selinux&quot;</dt> 
<dd>If set to true, SELinux contexts are restored from the tar file.</dd> 
<dt>&quot;acls&quot;</dt> 
<dd>If set to true, POSIX ACLs are restored from the tar file.</dd> 
<dt>&quot;keepdirlink&quot;</dt> 
<dd>If set to true, existing symlinks to directories are followed when extracting from the tar file. This is important for usrmerge systems where <i>/lib</i> is a symlink to <i>/usr/lib</i>.</dd>
</dl>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.3)</p> <h3>guestfs_tar_in_opts_va</h3>
<pre> int
 guestfs_tar_in_opts_va (guestfs_h *g,
                         const char *tarfile,
                         const char *directory,
                         va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_tar_in_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_tar_in_opts_argv</h3>
<pre> int
 guestfs_tar_in_opts_argv (guestfs_h *g,
                           const char *tarfile,
                           const char *directory,
                           const struct guestfs_tar_in_opts_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_tar_in_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_tar_out</h3>
<pre> int
 guestfs_tar_out (guestfs_h *g,
                  const char *directory,
                  const char *tarfile);
</pre>
<p>This function is provided for backwards compatibility with earlier versions of libguestfs. It simply calls &quot;guestfs_tar_out_opts&quot; with no optional arguments.</p>
<p>(Added in 1.0.3)</p> <h3>guestfs_tar_out_opts</h3>
<pre> int
 guestfs_tar_out_opts (guestfs_h *g,
                       const char *directory,
                       const char *tarfile,
                       ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_TAR_OUT_OPTS_COMPRESS, const char *compress,
 GUESTFS_TAR_OUT_OPTS_NUMERICOWNER, int numericowner,
 GUESTFS_TAR_OUT_OPTS_EXCLUDES, char *const *excludes,
 GUESTFS_TAR_OUT_OPTS_XATTRS, int xattrs,
 GUESTFS_TAR_OUT_OPTS_SELINUX, int selinux,
 GUESTFS_TAR_OUT_OPTS_ACLS, int acls,
</pre>
<p>This command packs the contents of <i>directory</i> and downloads it to local file &quot;tarfile&quot;.</p>
<p>The optional &quot;compress&quot; flag controls compression. If not given, then the output will be an uncompressed tar file. Otherwise one of the following strings may be given to select the compression type of the output file: &quot;compress&quot;, &quot;gzip&quot;, &quot;bzip2&quot;, &quot;xz&quot;, &quot;lzop&quot;, &quot;lzma&quot;, &quot;zstd&quot;. (Note that not all builds of libguestfs will support all of these compression types).</p>
<p>The other optional arguments are:</p>
<dl> 
<dt>&quot;excludes&quot;</dt> 
<dd>A list of wildcards. Files are excluded if they match any of the wildcards.</dd> 
<dt>&quot;numericowner&quot;</dt> 
<dd>If set to true, the output tar file will contain UID/GID numbers instead of user/group names.</dd> 
<dt>&quot;xattrs&quot;</dt> 
<dd>If set to true, extended attributes are saved in the output tar.</dd> 
<dt>&quot;selinux&quot;</dt> 
<dd>If set to true, SELinux contexts are saved in the output tar.</dd> 
<dt>&quot;acls&quot;</dt> 
<dd>If set to true, POSIX ACLs are saved in the output tar.</dd>
</dl>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.3)</p> <h3>guestfs_tar_out_opts_va</h3>
<pre> int
 guestfs_tar_out_opts_va (guestfs_h *g,
                          const char *directory,
                          const char *tarfile,
                          va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_tar_out_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_tar_out_opts_argv</h3>
<pre> int
 guestfs_tar_out_opts_argv (guestfs_h *g,
                            const char *directory,
                            const char *tarfile,
                            const struct guestfs_tar_out_opts_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_tar_out_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_tgz_in</h3>
<pre> int
 guestfs_tgz_in (guestfs_h *g,
                 const char *tarball,
                 const char *directory);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_tar_in&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command uploads and unpacks local file &quot;tarball&quot; (a <i>gzip compressed</i> tar file) into <i>directory</i>.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.3)</p> <h3>guestfs_tgz_out</h3>
<pre> int
 guestfs_tgz_out (guestfs_h *g,
                  const char *directory,
                  const char *tarball);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_tar_out&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command packs the contents of <i>directory</i> and downloads it to local file &quot;tarball&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.3)</p> <h3>guestfs_touch</h3>
<pre> int
 guestfs_touch (guestfs_h *g,
                const char *path);
</pre>
<p>Touch acts like the <b><a href="/docs/linux/man/1-touch/">touch</a></b>(1) command. It can be used to update the timestamps on a file, or, if the file does not exist, to create a new zero-length file.</p>
<p>This command only works on regular files, and will fail on other file types such as directories, symbolic links, block special etc.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.3)</p> <h3>guestfs_truncate</h3>
<pre> int
 guestfs_truncate (guestfs_h *g,
                   const char *path);
</pre>
<p>This command truncates &quot;path&quot; to a zero-length file. The file must exist already.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.77)</p> <h3>guestfs_truncate_size</h3>
<pre> int
 guestfs_truncate_size (guestfs_h *g,
                        const char *path,
                        int64_t size);
</pre>
<p>This command truncates &quot;path&quot; to size &quot;size&quot; bytes. The file must exist already.</p>
<p>If the current file size is less than &quot;size&quot; then the file is extended to the required size with zero bytes. This creates a sparse file (ie. disk blocks are not allocated for the file until you write to it). To create a non-sparse file of zeroes, use &quot;guestfs_fallocate64&quot; instead.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.77)</p> <h3>guestfs_tune2fs</h3>
<pre> int
 guestfs_tune2fs (guestfs_h *g,
                  const char *device,
                  ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_TUNE2FS_FORCE, int force,
 GUESTFS_TUNE2FS_MAXMOUNTCOUNT, int maxmountcount,
 GUESTFS_TUNE2FS_MOUNTCOUNT, int mountcount,
 GUESTFS_TUNE2FS_ERRORBEHAVIOR, const char *errorbehavior,
 GUESTFS_TUNE2FS_GROUP, int64_t group,
 GUESTFS_TUNE2FS_INTERVALBETWEENCHECKS, int intervalbetweenchecks,
 GUESTFS_TUNE2FS_RESERVEDBLOCKSPERCENTAGE, int reservedblockspercentage,
 GUESTFS_TUNE2FS_LASTMOUNTEDDIRECTORY, const char *lastmounteddirectory,
 GUESTFS_TUNE2FS_RESERVEDBLOCKSCOUNT, int64_t reservedblockscount,
 GUESTFS_TUNE2FS_USER, int64_t user,
</pre>
<p>This call allows you to adjust various filesystem parameters of an ext2/ext3/ext4 filesystem called &quot;device&quot;.</p>
<p>The optional parameters are:</p>
<dl> 
<dt>&quot;force&quot;</dt> 
<dd>Force tune2fs to complete the operation even in the face of errors. This is the same as the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) &quot;-f&quot; option.</dd> 
<dt>&quot;maxmountcount&quot;</dt> 
<dd>Set the number of mounts after which the filesystem is checked by <b><a href="/docs/linux/man/8-e2fsck/">e2fsck</a></b>(8). If this is 0 then the number of mounts is disregarded. This is the same as the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) &quot;-c&quot; option.</dd> 
<dt>&quot;mountcount&quot;</dt> 
<dd>Set the number of times the filesystem has been mounted. This is the same as the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) &quot;-C&quot; option.</dd> 
<dt>&quot;errorbehavior&quot;</dt> 
<dd>Change the behavior of the kernel code when errors are detected. Possible values currently are: &quot;continue&quot;, &quot;remount-ro&quot;, &quot;panic&quot;. In practice these options don't really make any difference, particularly for write errors. <p>This is the same as the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) &quot;-e&quot; option.</p> </dd> 
<dt>&quot;group&quot;</dt> 
<dd>Set the group which can use reserved filesystem blocks. This is the same as the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) &quot;-g&quot; option except that it can only be specified as a number.</dd> 
<dt>&quot;intervalbetweenchecks&quot;</dt> 
<dd>Adjust the maximal time between two filesystem checks (in seconds). If the option is passed as 0 then time-dependent checking is disabled. <p>This is the same as the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) &quot;-i&quot; option.</p> </dd> 
<dt>&quot;reservedblockspercentage&quot;</dt> 
<dd>Set the percentage of the filesystem which may only be allocated by privileged processes. This is the same as the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) &quot;-m&quot; option.</dd> 
<dt>&quot;lastmounteddirectory&quot;</dt> 
<dd>Set the last mounted directory. This is the same as the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) &quot;-M&quot; option.</dd> 
<dt>&quot;reservedblockscount&quot; Set the number of reserved filesystem blocks. This is the same as the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) &quot;-r&quot; option.</dt> 
 
<dt>&quot;user&quot;</dt> 
<dd>Set the user who can use the reserved filesystem blocks. This is the same as the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) &quot;-u&quot; option except that it can only be specified as a number.</dd>
</dl>
<p>To get the current values of filesystem parameters, see &quot;guestfs_tune2fs_l&quot;. For precise details of how tune2fs works, see the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) man page.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.15.4)</p> <h3>guestfs_tune2fs_va</h3>
<pre> int
 guestfs_tune2fs_va (guestfs_h *g,
                     const char *device,
                     va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_tune2fs&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_tune2fs_argv</h3>
<pre> int
 guestfs_tune2fs_argv (guestfs_h *g,
                       const char *device,
                       const struct guestfs_tune2fs_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_tune2fs&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_tune2fs_l</h3>
<pre> char **
 guestfs_tune2fs_l (guestfs_h *g,
                    const char *device);
</pre>
<p>This returns the contents of the ext2, ext3 or ext4 filesystem superblock on &quot;device&quot;.</p>
<p>It is the same as running &quot;tune2fs -l device&quot;. See <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) manpage for more details. The list of fields returned isn't clearly defined, and depends on both the version of &quot;tune2fs&quot; that libguestfs was built against, and the filesystem itself.</p>
<p>This function returns a NULL-terminated array of strings, or NULL if there was an error. The array of strings will always have length &quot;2n+1&quot;, where &quot;n&quot; keys and values alternate, followed by the trailing NULL entry. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.9.2)</p> <h3>guestfs_txz_in</h3>
<pre> int
 guestfs_txz_in (guestfs_h *g,
                 const char *tarball,
                 const char *directory);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_tar_in&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command uploads and unpacks local file &quot;tarball&quot; (an <i>xz compressed</i> tar file) into <i>directory</i>.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;xz&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.3.2)</p> <h3>guestfs_txz_out</h3>
<pre> int
 guestfs_txz_out (guestfs_h *g,
                  const char *directory,
                  const char *tarball);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_tar_out&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command packs the contents of <i>directory</i> and downloads it to local file &quot;tarball&quot; (as an xz compressed tar archive).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;xz&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.3.2)</p> <h3>guestfs_umask</h3>
<pre> int
 guestfs_umask (guestfs_h *g,
                int mask);
</pre>
<p>This function sets the mask used for creating new files and device nodes to &quot;mask &amp; 0777&quot;.</p>
<p>Typical umask values would be 022 which creates new files with permissions like &quot;-rw-r--r--&quot; or &quot;-rwxr-xr-x&quot;, and 002 which creates new files with permissions like &quot;-rw-rw-r--&quot; or &quot;-rwxrwxr-x&quot;.</p>
<p>The default umask is 022. This is important because it means that directories and device nodes will be created with 0644 or 0755 mode even if you specify 0777.</p>
<p>See also &quot;guestfs_get_umask&quot;, <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2), &quot;guestfs_mknod&quot;, &quot;guestfs_mkdir&quot;.</p>
<p>This call returns the previous umask.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.0.55)</p> <h3>guestfs_umount</h3>
<pre> int
 guestfs_umount (guestfs_h *g,
                 const char *pathordevice);
</pre>
<p>This function is provided for backwards compatibility with earlier versions of libguestfs. It simply calls &quot;guestfs_umount_opts&quot; with no optional arguments.</p>
<p>(Added in 0.8)</p> <h3>guestfs_umount_opts</h3>
<pre> int
 guestfs_umount_opts (guestfs_h *g,
                      const char *pathordevice,
                      ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_UMOUNT_OPTS_FORCE, int force,
 GUESTFS_UMOUNT_OPTS_LAZYUNMOUNT, int lazyunmount,
</pre>
<p>This unmounts the given filesystem. The filesystem may be specified either by its mountpoint (path) or the device which contains the filesystem.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.8)</p> <h3>guestfs_umount_opts_va</h3>
<pre> int
 guestfs_umount_opts_va (guestfs_h *g,
                         const char *pathordevice,
                         va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_umount_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_umount_opts_argv</h3>
<pre> int
 guestfs_umount_opts_argv (guestfs_h *g,
                           const char *pathordevice,
                           const struct guestfs_umount_opts_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_umount_opts&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_umount_all</h3>
<pre> int
 guestfs_umount_all (guestfs_h *g);
</pre>
<p>This unmounts all mounted filesystems.</p>
<p>Some internal mounts are not unmounted by this call.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.8)</p> <h3>guestfs_umount_local</h3>
<pre> int
 guestfs_umount_local (guestfs_h *g,
                       ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_UMOUNT_LOCAL_RETRY, int retry,
</pre>
<p>If libguestfs is exporting the filesystem on a local mountpoint, then this unmounts it.</p>
<p>See &quot;MOUNT LOCAL&quot; for full documentation.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.17.22)</p> <h3>guestfs_umount_local_va</h3>
<pre> int
 guestfs_umount_local_va (guestfs_h *g,
                          va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_umount_local&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_umount_local_argv</h3>
<pre> int
 guestfs_umount_local_argv (guestfs_h *g,
                            const struct guestfs_umount_local_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_umount_local&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_upload</h3>
<pre> int
 guestfs_upload (guestfs_h *g,
                 const char *filename,
                 const char *remotefilename);
</pre>
<p>Upload local file <i>filename</i> to <i>remotefilename</i> on the filesystem.</p>
<p><i>filename</i> can also be a named pipe.</p>
<p>See also &quot;guestfs_download&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>(Added in 1.0.2)</p> <h3>guestfs_upload_offset</h3>
<pre> int
 guestfs_upload_offset (guestfs_h *g,
                        const char *filename,
                        const char *remotefilename,
                        int64_t offset);
</pre>
<p>Upload local file <i>filename</i> to <i>remotefilename</i> on the filesystem.</p>
<p><i>remotefilename</i> is overwritten starting at the byte &quot;offset&quot; specified. The intention is to overwrite parts of existing files or devices, although if a non-existent file is specified then it is created with a &quot;hole&quot; before &quot;offset&quot;. The size of the data written is implicit in the size of the source <i>filename</i>.</p>
<p>Note that there is no limit on the amount of data that can be uploaded with this call, unlike with &quot;guestfs_pwrite&quot;, and this call always writes the full amount unless an error occurs.</p>
<p>See also &quot;guestfs_upload&quot;, &quot;guestfs_pwrite&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>(Added in 1.5.17)</p> <h3>guestfs_user_cancel</h3>
<pre> int
 guestfs_user_cancel (guestfs_h *g);
</pre>
<p>This function cancels the current upload or download operation.</p>
<p>Unlike most other libguestfs calls, this function is signal safe and thread safe. You can call it from a signal handler or from another thread, without needing to do any locking.</p>
<p>The transfer that was in progress (if there is one) will stop shortly afterwards, and will return an error. The errno (see &quot;guestfs_last_errno&quot;) is set to &quot;EINTR&quot;, so you can test for this to find out if the operation was cancelled or failed because of another error.</p>
<p>No cleanup is performed: for example, if a file was being uploaded then after cancellation there may be a partially uploaded file. It is the caller’s responsibility to clean up if necessary.</p>
<p>There are two common places that you might call &quot;guestfs_user_cancel&quot;:</p>
<p>In an interactive text-based program, you might call it from a &quot;SIGINT&quot; signal handler so that pressing &quot;^C&quot; cancels the current operation. (You also need to call &quot;guestfs_set_pgroup&quot; so that child processes don't receive the &quot;^C&quot; signal).</p>
<p>In a graphical program, when the main thread is displaying a progress bar with a cancel button, wire up the cancel button to call this function.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.11.18)</p> <h3>guestfs_utimens</h3>
<pre> int
 guestfs_utimens (guestfs_h *g,
                  const char *path,
                  int64_t atsecs,
                  int64_t atnsecs,
                  int64_t mtsecs,
                  int64_t mtnsecs);
</pre>
<p>This command sets the timestamps of a file with nanosecond precision.</p>
<p>&quot;atsecs&quot;, &quot;atnsecs&quot; are the last access time (atime) in secs and nanoseconds from the epoch.</p>
<p>&quot;mtsecs&quot;, &quot;mtnsecs&quot; are the last modification time (mtime) in secs and nanoseconds from the epoch.</p>
<p>If the *nsecs field contains the special value -1 then the corresponding timestamp is set to the current time. (The *secs field is ignored in this case).</p>
<p>If the *nsecs field contains the special value -2 then the corresponding timestamp is left unchanged. (The *secs field is ignored in this case).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.77)</p> <h3>guestfs_utsname</h3>
<pre> struct guestfs_utsname *
 guestfs_utsname (guestfs_h *g);
</pre>
<p>This returns the kernel version of the appliance, where this is available. This information is only useful for debugging. Nothing in the returned structure is defined by the API.</p>
<p>This function returns a &quot;struct guestfs_utsname *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_utsname&quot;</i><i> after use</i>.</p>
<p>(Added in 1.19.27)</p> <h3>guestfs_version</h3>
<pre> struct guestfs_version *
 guestfs_version (guestfs_h *g);
</pre>
<p>Return the libguestfs version number that the program is linked against.</p>
<p>Note that because of dynamic linking this is not necessarily the version of libguestfs that you compiled against. You can compile the program, and then at runtime dynamically link against a completely different <i>libguestfs.so</i> library.</p>
<p>This call was added in version 1.0.58. In previous versions of libguestfs there was no way to get the version number. From C code you can use dynamic linker functions to find out if this symbol exists (if it doesn't, then it’s an earlier version).</p>
<p>The call returns a structure with four elements. The first three (&quot;major&quot;, &quot;minor&quot; and &quot;release&quot;) are numbers and correspond to the usual version triplet. The fourth element (&quot;extra&quot;) is a string and is normally empty, but may be used for distro-specific information.</p>
<p>To construct the original version string: &quot;$major.$minor.$release$extra&quot;</p>
<p>See also: &quot;LIBGUESTFS VERSION NUMBERS&quot;.</p>
<p><i>Note:</i> Don't use this call to test for availability of features. In enterprise distributions we backport features from later versions into earlier versions, making this an unreliable way to test for features. Use &quot;guestfs_available&quot; or &quot;guestfs_feature_available&quot; instead.</p>
<p>This function returns a &quot;struct guestfs_version *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_version&quot;</i><i> after use</i>.</p>
<p>(Added in 1.0.58)</p> <h3>guestfs_vfs_label</h3>
<pre> char *
 guestfs_vfs_label (guestfs_h *g,
                    const char *mountable);
</pre>
<p>This returns the label of the filesystem on &quot;mountable&quot;.</p>
<p>If the filesystem is unlabeled, this returns the empty string.</p>
<p>To find a filesystem from the label, use &quot;guestfs_findfs_label&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.3.18)</p> <h3>guestfs_vfs_minimum_size</h3>
<pre> int64_t
 guestfs_vfs_minimum_size (guestfs_h *g,
                           const char *mountable);
</pre>
<p>Get the minimum size of filesystem in bytes. This is the minimum possible size for filesystem shrinking.</p>
<p>If getting minimum size of specified filesystem is not supported, this will fail and set errno as ENOTSUP.</p>
<p>See also <b><a href="/docs/linux/man/8-ntfsresize/">ntfsresize</a></b>(8), <b><a href="/docs/linux/man/8-resize2fs/">resize2fs</a></b>(8), <b><a href="/docs/linux/man/8-btrfs/">btrfs</a></b>(8), <b><a href="/docs/linux/man/8-xfs_info/">xfs_info</a></b>(8).</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.31.18)</p> <h3>guestfs_vfs_type</h3>
<pre> char *
 guestfs_vfs_type (guestfs_h *g,
                   const char *mountable);
</pre>
<p>This command gets the filesystem type corresponding to the filesystem on &quot;mountable&quot;.</p>
<p>For most filesystems, the result is the name of the Linux VFS module which would be used to mount this filesystem if you mounted it without specifying the filesystem type. For example a string such as &quot;ext3&quot; or &quot;ntfs&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.0.75)</p> <h3>guestfs_vfs_uuid</h3>
<pre> char *
 guestfs_vfs_uuid (guestfs_h *g,
                   const char *mountable);
</pre>
<p>This returns the filesystem UUID of the filesystem on &quot;mountable&quot;.</p>
<p>If the filesystem does not have a UUID, this returns the empty string.</p>
<p>To find a filesystem from the UUID, use &quot;guestfs_findfs_uuid&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.3.18)</p> <h3>guestfs_vg_activate</h3>
<pre> int
 guestfs_vg_activate (guestfs_h *g,
                      int activate,
                      char *const *volgroups);
</pre>
<p>This command activates or (if &quot;activate&quot; is false) deactivates all logical volumes in the listed volume groups &quot;volgroups&quot;.</p>
<p>This command is the same as running &quot;vgchange -a y|n volgroups...&quot;</p>
<p>Note that if &quot;volgroups&quot; is an empty list then <b>all</b> volume groups are activated or deactivated.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.26)</p> <h3>guestfs_vg_activate_all</h3>
<pre> int
 guestfs_vg_activate_all (guestfs_h *g,
                          int activate);
</pre>
<p>This command activates or (if &quot;activate&quot; is false) deactivates all logical volumes in all volume groups.</p>
<p>This command is the same as running &quot;vgchange -a y|n&quot;</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.26)</p> <h3>guestfs_vgchange_uuid</h3>
<pre> int
 guestfs_vgchange_uuid (guestfs_h *g,
                        const char *vg);
</pre>
<p>Generate a new random UUID for the volume group &quot;vg&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.26)</p> <h3>guestfs_vgchange_uuid_all</h3>
<pre> int
 guestfs_vgchange_uuid_all (guestfs_h *g);
</pre>
<p>Generate new random UUIDs for all volume groups.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.26)</p> <h3>guestfs_vgcreate</h3>
<pre> int
 guestfs_vgcreate (guestfs_h *g,
                   const char *volgroup,
                   char *const *physvols);
</pre>
<p>This creates an LVM volume group called &quot;volgroup&quot; from the non-empty list of physical volumes &quot;physvols&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 0.8)</p> <h3>guestfs_vglvuuids</h3>
<pre> char **
 guestfs_vglvuuids (guestfs_h *g,
                    const char *vgname);
</pre>
<p>Given a VG called &quot;vgname&quot;, this returns the UUIDs of all the logical volumes created in this volume group.</p>
<p>You can use this along with &quot;guestfs_lvs&quot; and &quot;guestfs_lvuuid&quot; calls to associate logical volumes and volume groups.</p>
<p>See also &quot;guestfs_vgpvuuids&quot;.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.0.87)</p> <h3>guestfs_vgmeta</h3>
<pre> char *
 guestfs_vgmeta (guestfs_h *g,
                 const char *vgname,
                 size_t *size_r);
</pre>
<p>&quot;vgname&quot; is an LVM volume group. This command examines the volume group and returns its metadata.</p>
<p>Note that the metadata is an internal structure used by LVM, subject to change at any time, and is provided for information only.</p>
<p>This function returns a buffer, or NULL on error. The size of the returned buffer is written to *size_r. <i>The caller must free the returned buffer after use</i>.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.17.20)</p> <h3>guestfs_vgpvuuids</h3>
<pre> char **
 guestfs_vgpvuuids (guestfs_h *g,
                    const char *vgname);
</pre>
<p>Given a VG called &quot;vgname&quot;, this returns the UUIDs of all the physical volumes that this volume group resides on.</p>
<p>You can use this along with &quot;guestfs_pvs&quot; and &quot;guestfs_pvuuid&quot; calls to associate physical volumes and volume groups.</p>
<p>See also &quot;guestfs_vglvuuids&quot;.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>(Added in 1.0.87)</p> <h3>guestfs_vgremove</h3>
<pre> int
 guestfs_vgremove (guestfs_h *g,
                   const char *vgname);
</pre>
<p>Remove an LVM volume group &quot;vgname&quot;, (for example &quot;VG&quot;).</p>
<p>This also forcibly removes all logical volumes in the volume group (if any).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.13)</p> <h3>guestfs_vgrename</h3>
<pre> int
 guestfs_vgrename (guestfs_h *g,
                   const char *volgroup,
                   const char *newvolgroup);
</pre>
<p>Rename a volume group &quot;volgroup&quot; with the new name &quot;newvolgroup&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.0.83)</p> <h3>guestfs_vgs</h3>
<pre> char **
 guestfs_vgs (guestfs_h *g);
</pre>
<p>List all the volumes groups detected. This is the equivalent of the <b><a href="/docs/linux/man/8-vgs/">vgs</a></b>(8) command.</p>
<p>This returns a list of just the volume group names that were detected (eg. &quot;VolGroup00&quot;).</p>
<p>See also &quot;guestfs_vgs_full&quot;.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 0.4)</p> <h3>guestfs_vgs_full</h3>
<pre> struct guestfs_lvm_vg_list *
 guestfs_vgs_full (guestfs_h *g);
</pre>
<p>List all the volumes groups detected. This is the equivalent of the <b><a href="/docs/linux/man/8-vgs/">vgs</a></b>(8) command. The &quot;full&quot; version includes all fields.</p>
<p>This function returns a &quot;struct guestfs_lvm_vg_list *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_lvm_vg_list&quot;</i><i> after use</i>.</p>
<p>This function depends on the feature &quot;lvm2&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 0.4)</p> <h3>guestfs_vgscan</h3>
<pre> int
 guestfs_vgscan (guestfs_h *g);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_lvm_scan&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This rescans all block devices and rebuilds the list of LVM physical volumes, volume groups and logical volumes.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.3.2)</p> <h3>guestfs_vguuid</h3>
<pre> char *
 guestfs_vguuid (guestfs_h *g,
                 const char *vgname);
</pre>
<p>This command returns the UUID of the LVM VG named &quot;vgname&quot;.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.0.87)</p> <h3>guestfs_wait_ready</h3>
<pre> int
 guestfs_wait_ready (guestfs_h *g);
</pre>
<p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This function is a no op.</p>
<p>In versions of the API &lt; 1.0.71 you had to call this function just after calling &quot;guestfs_launch&quot; to wait for the launch to complete. However this is no longer necessary because &quot;guestfs_launch&quot; now does the waiting.</p>
<p>If you see any calls to this function in code then you can just remove them, unless you want to retain compatibility with older versions of the API.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 0.3)</p> <h3>guestfs_wc_c</h3>
<pre> int
 guestfs_wc_c (guestfs_h *g,
               const char *path);
</pre>
<p>This command counts the characters in a file, using the &quot;wc -c&quot; external command.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.0.54)</p> <h3>guestfs_wc_l</h3>
<pre> int
 guestfs_wc_l (guestfs_h *g,
               const char *path);
</pre>
<p>This command counts the lines in a file, using the &quot;wc -l&quot; external command.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.0.54)</p> <h3>guestfs_wc_w</h3>
<pre> int
 guestfs_wc_w (guestfs_h *g,
               const char *path);
</pre>
<p>This command counts the words in a file, using the &quot;wc -w&quot; external command.</p>
<p>On error this function returns -1.</p>
<p>(Added in 1.0.54)</p> <h3>guestfs_wipefs</h3>
<pre> int
 guestfs_wipefs (guestfs_h *g,
                 const char *device);
</pre>
<p>This command erases filesystem or RAID signatures from the specified &quot;device&quot; to make the filesystem invisible to libblkid.</p>
<p>This does not erase the filesystem itself nor any other data from the &quot;device&quot;.</p>
<p>Compare with &quot;guestfs_zero&quot; which zeroes the first few blocks of a device.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;wipefs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.17.6)</p> <h3>guestfs_write</h3>
<pre> int
 guestfs_write (guestfs_h *g,
                const char *path,
                const char *content,
                size_t content_size);
</pre>
<p>This call creates a file called &quot;path&quot;. The content of the file is the string &quot;content&quot; (which can contain any 8 bit data).</p>
<p>See also &quot;guestfs_write_append&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.3.14)</p> <h3>guestfs_write_append</h3>
<pre> int
 guestfs_write_append (guestfs_h *g,
                       const char *path,
                       const char *content,
                       size_t content_size);
</pre>
<p>This call appends &quot;content&quot; to the end of file &quot;path&quot;. If &quot;path&quot; does not exist, then a new file is created.</p>
<p>See also &quot;guestfs_write&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>(Added in 1.11.18)</p> <h3>guestfs_write_file</h3>
<pre> int
 guestfs_write_file (guestfs_h *g,
                     const char *path,
                     const char *content,
                     int size);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_write&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This call creates a file called &quot;path&quot;. The contents of the file is the string &quot;content&quot; (which can contain any 8 bit data), with length &quot;size&quot;.</p>
<p>As a special case, if &quot;size&quot; is 0 then the length is calculated using &quot;strlen&quot; (so in this case the content cannot contain embedded ASCII NULs).</p>
<p><i>NB.</i> Owing to a bug, writing content containing ASCII NUL characters does <i>not</i> work, even if the length is specified.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 0.8)</p> <h3>guestfs_xfs_admin</h3>
<pre> int
 guestfs_xfs_admin (guestfs_h *g,
                    const char *device,
                    ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_XFS_ADMIN_EXTUNWRITTEN, int extunwritten,
 GUESTFS_XFS_ADMIN_IMGFILE, int imgfile,
 GUESTFS_XFS_ADMIN_V2LOG, int v2log,
 GUESTFS_XFS_ADMIN_PROJID32BIT, int projid32bit,
 GUESTFS_XFS_ADMIN_LAZYCOUNTER, int lazycounter,
 GUESTFS_XFS_ADMIN_LABEL, const char *label,
 GUESTFS_XFS_ADMIN_UUID, const char *uuid,
</pre>
<p>Change the parameters of the XFS filesystem on &quot;device&quot;.</p>
<p>Devices that are mounted cannot be modified. Administrators must unmount filesystems before this call can modify parameters.</p>
<p>Some of the parameters of a mounted filesystem can be examined and modified using the &quot;guestfs_xfs_info&quot; and &quot;guestfs_xfs_growfs&quot; calls.</p>
<p>Beginning with XFS version 5, it is no longer possible to modify the lazy-counters setting (ie. &quot;lazycounter&quot; parameter has no effect).</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;xfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.33)</p> <h3>guestfs_xfs_admin_va</h3>
<pre> int
 guestfs_xfs_admin_va (guestfs_h *g,
                       const char *device,
                       va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_xfs_admin&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_xfs_admin_argv</h3>
<pre> int
 guestfs_xfs_admin_argv (guestfs_h *g,
                         const char *device,
                         const struct guestfs_xfs_admin_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_xfs_admin&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_xfs_growfs</h3>
<pre> int
 guestfs_xfs_growfs (guestfs_h *g,
                     const char *path,
                     ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_XFS_GROWFS_DATASEC, int datasec,
 GUESTFS_XFS_GROWFS_LOGSEC, int logsec,
 GUESTFS_XFS_GROWFS_RTSEC, int rtsec,
 GUESTFS_XFS_GROWFS_DATASIZE, int64_t datasize,
 GUESTFS_XFS_GROWFS_LOGSIZE, int64_t logsize,
 GUESTFS_XFS_GROWFS_RTSIZE, int64_t rtsize,
 GUESTFS_XFS_GROWFS_RTEXTSIZE, int64_t rtextsize,
 GUESTFS_XFS_GROWFS_MAXPCT, int maxpct,
</pre>
<p>Grow the XFS filesystem mounted at &quot;path&quot;.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;xfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.28)</p> <h3>guestfs_xfs_growfs_va</h3>
<pre> int
 guestfs_xfs_growfs_va (guestfs_h *g,
                        const char *path,
                        va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_xfs_growfs&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_xfs_growfs_argv</h3>
<pre> int
 guestfs_xfs_growfs_argv (guestfs_h *g,
                          const char *path,
                          const struct guestfs_xfs_growfs_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_xfs_growfs&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_xfs_info</h3>
<pre> struct guestfs_xfsinfo *
 guestfs_xfs_info (guestfs_h *g,
                   const char *pathordevice);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_xfs_info2&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>&quot;pathordevice&quot; is a mounted XFS filesystem or a device containing an XFS filesystem. This command returns miscellaneous metadata about the XFS filesystem.</p>
<p>The returned struct contains miscellaneous metadata. Missing fields are returned as -1 (for numeric fields) or empty string.</p>
<p>This function returns a &quot;struct guestfs_xfsinfo *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_xfsinfo&quot;</i><i> after use</i>.</p>
<p>This function depends on the feature &quot;xfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.21)</p> <h3>guestfs_xfs_info2</h3>
<pre> char **
 guestfs_xfs_info2 (guestfs_h *g,
                    const char *pathordevice);
</pre>
<p>&quot;pathordevice&quot; is a mounted XFS filesystem or a device containing an XFS filesystem. This command returns miscellaneous metadata about the XFS filesystem.</p>
<p>The output is a hash derived from the output of <b><a href="/docs/linux/man/8-xfs_info/">xfs_info</a></b>(8), and generally looks like:</p>

<pre> meta-data: /dev/sda1
 meta-data.isize: 512
 meta-data.agcount: 4
 meta-data.agsize: 65528 blks
 meta-data.sectsz: 512
 meta-data.attr: 2
 meta-data.projid32bit: 1
 meta-data.crc: 1
 [...]
 data.bsize: 4096
 data.blocks: 262112
 [...]
</pre>
<p>More information can be found by reading <b><a href="/docs/linux/man/8-xfs_info/">xfs_info</a></b>(8).</p>
<p>This function returns a NULL-terminated array of strings, or NULL if there was an error. The array of strings will always have length &quot;2n+1&quot;, where &quot;n&quot; keys and values alternate, followed by the trailing NULL entry. <i>The caller must free the strings and the array after use</i>.</p>
<p>This function depends on the feature &quot;xfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.59.2)</p> <h3>guestfs_xfs_repair</h3>
<pre> int
 guestfs_xfs_repair (guestfs_h *g,
                     const char *device,
                     ...);
</pre>
<p>You may supply a list of optional arguments to this call. Use zero or more of the following pairs of parameters, and terminate the list with -1 on its own. See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p>

<pre> GUESTFS_XFS_REPAIR_FORCELOGZERO, int forcelogzero,
 GUESTFS_XFS_REPAIR_NOMODIFY, int nomodify,
 GUESTFS_XFS_REPAIR_NOPREFETCH, int noprefetch,
 GUESTFS_XFS_REPAIR_FORCEGEOMETRY, int forcegeometry,
 GUESTFS_XFS_REPAIR_MAXMEM, int64_t maxmem,
 GUESTFS_XFS_REPAIR_IHASHSIZE, int64_t ihashsize,
 GUESTFS_XFS_REPAIR_BHASHSIZE, int64_t bhashsize,
 GUESTFS_XFS_REPAIR_AGSTRIDE, int64_t agstride,
 GUESTFS_XFS_REPAIR_LOGDEV, const char *logdev,
 GUESTFS_XFS_REPAIR_RTDEV, const char *rtdev,
</pre>
<p>Repair corrupt or damaged XFS filesystem on &quot;device&quot;.</p>
<p>The filesystem is specified using the &quot;device&quot; argument which should be the device name of the disk partition or volume containing the filesystem. If given the name of a block device, &quot;xfs_repair&quot; will attempt to find the raw device associated with the specified block device and will use the raw device instead.</p>
<p>Regardless, the filesystem to be repaired must be unmounted, otherwise, the resulting filesystem may be inconsistent or corrupt.</p>
<p>The returned status indicates whether filesystem corruption was detected (returns 1) or was not detected (returns 0).</p>
<p>On error this function returns -1.</p>
<p>This function depends on the feature &quot;xfs&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.19.36)</p> <h3>guestfs_xfs_repair_va</h3>
<pre> int
 guestfs_xfs_repair_va (guestfs_h *g,
                        const char *device,
                        va_list args);
</pre>
<p>This is the &quot;va_list variant&quot; of &quot;guestfs_xfs_repair&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_xfs_repair_argv</h3>
<pre> int
 guestfs_xfs_repair_argv (guestfs_h *g,
                          const char *device,
                          const struct guestfs_xfs_repair_argv *optargs);
</pre>
<p>This is the &quot;argv variant&quot; of &quot;guestfs_xfs_repair&quot;.</p>
<p>See &quot;CALLS WITH OPTIONAL ARGUMENTS&quot;.</p> <h3>guestfs_yara_destroy</h3>
<pre> int
 guestfs_yara_destroy (guestfs_h *g);
</pre>
<p>Destroy previously loaded Yara rules in order to free libguestfs resources.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;libyara&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.37.13)</p> <h3>guestfs_yara_load</h3>
<pre> int
 guestfs_yara_load (guestfs_h *g,
                    const char *filename);
</pre>
<p>Upload a set of Yara rules from local file <i>filename</i>.</p>
<p>Yara rules allow to categorize files based on textual or binary patterns within their content. See &quot;guestfs_yara_scan&quot; to see how to scan files with the loaded rules.</p>
<p>Rules can be in binary format, as when compiled with yarac command, or in source code format. In the latter case, the rules will be first compiled and then loaded.</p>
<p>Rules in source code format cannot include external files. In such cases, it is recommended to compile them first.</p>
<p>Previously loaded rules will be destroyed.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>This function depends on the feature &quot;libyara&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.37.13)</p> <h3>guestfs_yara_scan</h3>
<pre> struct guestfs_yara_detection_list *
 guestfs_yara_scan (guestfs_h *g,
                    const char *path);
</pre>
<p>Scan a file with the previously loaded Yara rules.</p>
<p>For each matching rule, a &quot;yara_detection&quot; structure is returned.</p>
<p>The &quot;yara_detection&quot; structure contains the following fields.</p>
<dl> 
<dt>&quot;yara_name&quot;</dt> 
<dd>Path of the file matching a Yara rule.</dd> 
<dt>&quot;yara_rule&quot;</dt> 
<dd>Identifier of the Yara rule which matched against the given file.</dd>
</dl>
<p>This function returns a &quot;struct guestfs_yara_detection_list *&quot;, or NULL if there was an error. <i>The caller must call </i><i>&quot;guestfs_free_yara_detection_list&quot;</i><i> after use</i>.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>This function depends on the feature &quot;libyara&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.37.13)</p> <h3>guestfs_zegrep</h3>
<pre> char **
 guestfs_zegrep (guestfs_h *g,
                 const char *regex,
                 const char *path);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_grep&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This calls the external &quot;zegrep&quot; program and returns the matching lines.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_zegrepi</h3>
<pre> char **
 guestfs_zegrepi (guestfs_h *g,
                  const char *regex,
                  const char *path);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_grep&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This calls the external &quot;zegrep -i&quot; program and returns the matching lines.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_zero</h3>
<pre> int
 guestfs_zero (guestfs_h *g,
               const char *device);
</pre>
<p>This command writes zeroes over the first few blocks of &quot;device&quot;.</p>
<p>How many blocks are zeroed isn't specified (but it’s <i>not</i> enough to securely wipe the device). It should be sufficient to remove any partition tables, filesystem superblocks and so on.</p>
<p>If blocks are already zero, then this command avoids writing zeroes. This prevents the underlying device from becoming non-sparse or growing unnecessarily.</p>
<p>See also: &quot;guestfs_zero_device&quot;, &quot;guestfs_scrub_device&quot;, &quot;guestfs_is_zero_device&quot;</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>(Added in 1.0.16)</p> <h3>guestfs_zero_device</h3>
<pre> int
 guestfs_zero_device (guestfs_h *g,
                      const char *device);
</pre>
<p>This command writes zeroes over the entire &quot;device&quot;. Compare with &quot;guestfs_zero&quot; which just zeroes the first few blocks of a device.</p>
<p>If blocks are already zero, then this command avoids writing zeroes. This prevents the underlying device from becoming non-sparse or growing unnecessarily.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>(Added in 1.3.1)</p> <h3>guestfs_zero_free_space</h3>
<pre> int
 guestfs_zero_free_space (guestfs_h *g,
                          const char *directory);
</pre>
<p>Zero the free space in the filesystem mounted on <i>directory</i>. The filesystem must be mounted read-write.</p>
<p>The filesystem contents are not affected, but any free space in the filesystem is freed.</p>
<p>Free space is not &quot;trimmed&quot;. You may want to call &quot;guestfs_fstrim&quot; either as an alternative to this, or after calling this, depending on your requirements.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This long-running command can generate progress notification messages so that the caller can display a progress bar or indicator. To receive these messages, the caller must register a progress event callback. See &quot;GUESTFS_EVENT_PROGRESS&quot;.</p>
<p>(Added in 1.17.18)</p> <h3>guestfs_zerofree</h3>
<pre> int
 guestfs_zerofree (guestfs_h *g,
                   const char *device);
</pre>
<p>This runs the <i>zerofree</i> program on &quot;device&quot;. This program claims to zero unused inodes and disk blocks on an ext2/3 filesystem, thus making it possible to compress the filesystem more effectively.</p>
<p>You should <b>not</b> run this program if the filesystem is mounted.</p>
<p>It is possible that using this program can damage the filesystem or data on the filesystem.</p>
<p>This function returns 0 on success or -1 on error.</p>
<p>This function depends on the feature &quot;zerofree&quot;. See also &quot;guestfs_feature_available&quot;.</p>
<p>(Added in 1.0.26)</p> <h3>guestfs_zfgrep</h3>
<pre> char **
 guestfs_zfgrep (guestfs_h *g,
                 const char *pattern,
                 const char *path);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_grep&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This calls the external &quot;zfgrep&quot; program and returns the matching lines.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_zfgrepi</h3>
<pre> char **
 guestfs_zfgrepi (guestfs_h *g,
                  const char *pattern,
                  const char *path);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_grep&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This calls the external &quot;zfgrep -i&quot; program and returns the matching lines.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_zfile</h3>
<pre> char *
 guestfs_zfile (guestfs_h *g,
                const char *meth,
                const char *path);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_file&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command runs <b><a href="/docs/linux/man/1-file/">file</a></b>(1) after first decompressing &quot;path&quot; using &quot;meth&quot;.</p>
<p>&quot;meth&quot; must be one of &quot;gzip&quot;, &quot;compress&quot; or &quot;bzip2&quot;.</p>
<p>Since 1.0.63, use &quot;guestfs_file&quot; instead which can now process compressed files.</p>
<p>This function returns a string, or NULL on error. <i>The caller must free the returned string after use</i>.</p>
<p>(Added in 1.0.59)</p> <h3>guestfs_zgrep</h3>
<pre> char **
 guestfs_zgrep (guestfs_h *g,
                const char *regex,
                const char *path);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_grep&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This calls the external <b><a href="/docs/linux/man/1-zgrep/">zgrep</a></b>(1) program and returns the matching lines.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.0.66)</p> <h3>guestfs_zgrepi</h3>
<pre> char **
 guestfs_zgrepi (guestfs_h *g,
                 const char *regex,
                 const char *path);
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;guestfs_grep&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This calls the external &quot;zgrep -i&quot; program and returns the matching lines.</p>
<p>This function returns a NULL-terminated array of strings (like <b><a href="/docs/linux/man/3-environ/">environ</a></b>(3)), or NULL if there was an error. <i>The caller must free the strings and the array after use</i>.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot;.</p>
<p>(Added in 1.0.66)</p> <h2>STRUCTURES</h2> <h3>guestfs_int_bool</h3>
<pre> struct guestfs_int_bool {
   int32_t i;
   int32_t b;
 };
 
 struct guestfs_int_bool_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_int_bool *val; /* Elements. */
 };
 int guestfs_compare_int_bool (const struct guestfs_int_bool *, const struct guestfs_int_bool *);
 int guestfs_compare_int_bool_list (const struct guestfs_int_bool_list *, const struct guestfs_int_bool_list *);
 
 struct guestfs_int_bool *guestfs_copy_int_bool (const struct guestfs_int_bool *);
 struct guestfs_int_bool_list *guestfs_copy_int_bool_list (const struct guestfs_int_bool_list *);
 
 void guestfs_free_int_bool (struct guestfs_int_bool *);
 void guestfs_free_int_bool_list (struct guestfs_int_bool_list *);
</pre> <h3>guestfs_lvm_pv</h3>
<pre> struct guestfs_lvm_pv {
   char *pv_name;
   /* The next field is NOT nul-terminated, be careful when printing it: */
   char pv_uuid[32];
   char *pv_fmt;
   uint64_t pv_size;
   uint64_t dev_size;
   uint64_t pv_free;
   uint64_t pv_used;
   char *pv_attr;
   int64_t pv_pe_count;
   int64_t pv_pe_alloc_count;
   char *pv_tags;
   uint64_t pe_start;
   int64_t pv_mda_count;
   uint64_t pv_mda_free;
 };
 
 struct guestfs_lvm_pv_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_lvm_pv *val; /* Elements. */
 };
 int guestfs_compare_lvm_pv (const struct guestfs_lvm_pv *, const struct guestfs_lvm_pv *);
 int guestfs_compare_lvm_pv_list (const struct guestfs_lvm_pv_list *, const struct guestfs_lvm_pv_list *);
 
 struct guestfs_lvm_pv *guestfs_copy_lvm_pv (const struct guestfs_lvm_pv *);
 struct guestfs_lvm_pv_list *guestfs_copy_lvm_pv_list (const struct guestfs_lvm_pv_list *);
 
 void guestfs_free_lvm_pv (struct guestfs_lvm_pv *);
 void guestfs_free_lvm_pv_list (struct guestfs_lvm_pv_list *);
</pre> <h3>guestfs_lvm_vg</h3>
<pre> struct guestfs_lvm_vg {
   char *vg_name;
   /* The next field is NOT nul-terminated, be careful when printing it: */
   char vg_uuid[32];
   char *vg_fmt;
   char *vg_attr;
   uint64_t vg_size;
   uint64_t vg_free;
   char *vg_sysid;
   uint64_t vg_extent_size;
   int64_t vg_extent_count;
   int64_t vg_free_count;
   int64_t max_lv;
   int64_t max_pv;
   int64_t pv_count;
   int64_t lv_count;
   int64_t snap_count;
   int64_t vg_seqno;
   char *vg_tags;
   int64_t vg_mda_count;
   uint64_t vg_mda_free;
 };
 
 struct guestfs_lvm_vg_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_lvm_vg *val; /* Elements. */
 };
 int guestfs_compare_lvm_vg (const struct guestfs_lvm_vg *, const struct guestfs_lvm_vg *);
 int guestfs_compare_lvm_vg_list (const struct guestfs_lvm_vg_list *, const struct guestfs_lvm_vg_list *);
 
 struct guestfs_lvm_vg *guestfs_copy_lvm_vg (const struct guestfs_lvm_vg *);
 struct guestfs_lvm_vg_list *guestfs_copy_lvm_vg_list (const struct guestfs_lvm_vg_list *);
 
 void guestfs_free_lvm_vg (struct guestfs_lvm_vg *);
 void guestfs_free_lvm_vg_list (struct guestfs_lvm_vg_list *);
</pre> <h3>guestfs_lvm_lv</h3>
<pre> struct guestfs_lvm_lv {
   char *lv_name;
   /* The next field is NOT nul-terminated, be careful when printing it: */
   char lv_uuid[32];
   char *lv_attr;
   int64_t lv_major;
   int64_t lv_minor;
   int64_t lv_kernel_major;
   int64_t lv_kernel_minor;
   uint64_t lv_size;
   int64_t seg_count;
   char *origin;
   /* The next field is [0..100] or -1 meaning 'not present': */
   float snap_percent;
   /* The next field is [0..100] or -1 meaning 'not present': */
   float copy_percent;
   char *move_pv;
   char *lv_tags;
   char *mirror_log;
   char *modules;
 };
 
 struct guestfs_lvm_lv_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_lvm_lv *val; /* Elements. */
 };
 int guestfs_compare_lvm_lv (const struct guestfs_lvm_lv *, const struct guestfs_lvm_lv *);
 int guestfs_compare_lvm_lv_list (const struct guestfs_lvm_lv_list *, const struct guestfs_lvm_lv_list *);
 
 struct guestfs_lvm_lv *guestfs_copy_lvm_lv (const struct guestfs_lvm_lv *);
 struct guestfs_lvm_lv_list *guestfs_copy_lvm_lv_list (const struct guestfs_lvm_lv_list *);
 
 void guestfs_free_lvm_lv (struct guestfs_lvm_lv *);
 void guestfs_free_lvm_lv_list (struct guestfs_lvm_lv_list *);
</pre> <h3>guestfs_stat</h3>
<pre> struct guestfs_stat {
   int64_t dev;
   int64_t ino;
   int64_t mode;
   int64_t nlink;
   int64_t uid;
   int64_t gid;
   int64_t rdev;
   int64_t size;
   int64_t blksize;
   int64_t blocks;
   int64_t atime;
   int64_t mtime;
   int64_t ctime;
 };
 
 struct guestfs_stat_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_stat *val; /* Elements. */
 };
 int guestfs_compare_stat (const struct guestfs_stat *, const struct guestfs_stat *);
 int guestfs_compare_stat_list (const struct guestfs_stat_list *, const struct guestfs_stat_list *);
 
 struct guestfs_stat *guestfs_copy_stat (const struct guestfs_stat *);
 struct guestfs_stat_list *guestfs_copy_stat_list (const struct guestfs_stat_list *);
 
 void guestfs_free_stat (struct guestfs_stat *);
 void guestfs_free_stat_list (struct guestfs_stat_list *);
</pre> <h3>guestfs_statns</h3>
<pre> struct guestfs_statns {
   int64_t st_dev;
   int64_t st_ino;
   int64_t st_mode;
   int64_t st_nlink;
   int64_t st_uid;
   int64_t st_gid;
   int64_t st_rdev;
   int64_t st_size;
   int64_t st_blksize;
   int64_t st_blocks;
   int64_t st_atime_sec;
   int64_t st_atime_nsec;
   int64_t st_mtime_sec;
   int64_t st_mtime_nsec;
   int64_t st_ctime_sec;
   int64_t st_ctime_nsec;
   int64_t st_spare1;
   int64_t st_spare2;
   int64_t st_spare3;
   int64_t st_spare4;
   int64_t st_spare5;
   int64_t st_spare6;
 };
 
 struct guestfs_statns_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_statns *val; /* Elements. */
 };
 int guestfs_compare_statns (const struct guestfs_statns *, const struct guestfs_statns *);
 int guestfs_compare_statns_list (const struct guestfs_statns_list *, const struct guestfs_statns_list *);
 
 struct guestfs_statns *guestfs_copy_statns (const struct guestfs_statns *);
 struct guestfs_statns_list *guestfs_copy_statns_list (const struct guestfs_statns_list *);
 
 void guestfs_free_statns (struct guestfs_statns *);
 void guestfs_free_statns_list (struct guestfs_statns_list *);
</pre> <h3>guestfs_statvfs</h3>
<pre> struct guestfs_statvfs {
   int64_t bsize;
   int64_t frsize;
   int64_t blocks;
   int64_t bfree;
   int64_t bavail;
   int64_t files;
   int64_t ffree;
   int64_t favail;
   int64_t fsid;
   int64_t flag;
   int64_t namemax;
 };
 
 struct guestfs_statvfs_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_statvfs *val; /* Elements. */
 };
 int guestfs_compare_statvfs (const struct guestfs_statvfs *, const struct guestfs_statvfs *);
 int guestfs_compare_statvfs_list (const struct guestfs_statvfs_list *, const struct guestfs_statvfs_list *);
 
 struct guestfs_statvfs *guestfs_copy_statvfs (const struct guestfs_statvfs *);
 struct guestfs_statvfs_list *guestfs_copy_statvfs_list (const struct guestfs_statvfs_list *);
 
 void guestfs_free_statvfs (struct guestfs_statvfs *);
 void guestfs_free_statvfs_list (struct guestfs_statvfs_list *);
</pre> <h3>guestfs_dirent</h3>
<pre> struct guestfs_dirent {
   int64_t ino;
   char ftyp;
   char *name;
 };
 
 struct guestfs_dirent_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_dirent *val; /* Elements. */
 };
 int guestfs_compare_dirent (const struct guestfs_dirent *, const struct guestfs_dirent *);
 int guestfs_compare_dirent_list (const struct guestfs_dirent_list *, const struct guestfs_dirent_list *);
 
 struct guestfs_dirent *guestfs_copy_dirent (const struct guestfs_dirent *);
 struct guestfs_dirent_list *guestfs_copy_dirent_list (const struct guestfs_dirent_list *);
 
 void guestfs_free_dirent (struct guestfs_dirent *);
 void guestfs_free_dirent_list (struct guestfs_dirent_list *);
</pre> <h3>guestfs_version</h3>
<pre> struct guestfs_version {
   int64_t major;
   int64_t minor;
   int64_t release;
   char *extra;
 };
 
 struct guestfs_version_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_version *val; /* Elements. */
 };
 int guestfs_compare_version (const struct guestfs_version *, const struct guestfs_version *);
 int guestfs_compare_version_list (const struct guestfs_version_list *, const struct guestfs_version_list *);
 
 struct guestfs_version *guestfs_copy_version (const struct guestfs_version *);
 struct guestfs_version_list *guestfs_copy_version_list (const struct guestfs_version_list *);
 
 void guestfs_free_version (struct guestfs_version *);
 void guestfs_free_version_list (struct guestfs_version_list *);
</pre> <h3>guestfs_xattr</h3>
<pre> struct guestfs_xattr {
   char *attrname;
   /* The next two fields describe a byte array. */
   uint32_t attrval_len;
   char *attrval;
 };
 
 struct guestfs_xattr_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_xattr *val; /* Elements. */
 };
 int guestfs_compare_xattr (const struct guestfs_xattr *, const struct guestfs_xattr *);
 int guestfs_compare_xattr_list (const struct guestfs_xattr_list *, const struct guestfs_xattr_list *);
 
 struct guestfs_xattr *guestfs_copy_xattr (const struct guestfs_xattr *);
 struct guestfs_xattr_list *guestfs_copy_xattr_list (const struct guestfs_xattr_list *);
 
 void guestfs_free_xattr (struct guestfs_xattr *);
 void guestfs_free_xattr_list (struct guestfs_xattr_list *);
</pre> <h3>guestfs_inotify_event</h3>
<pre> struct guestfs_inotify_event {
   int64_t in_wd;
   uint32_t in_mask;
   uint32_t in_cookie;
   char *in_name;
 };
 
 struct guestfs_inotify_event_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_inotify_event *val; /* Elements. */
 };
 int guestfs_compare_inotify_event (const struct guestfs_inotify_event *, const struct guestfs_inotify_event *);
 int guestfs_compare_inotify_event_list (const struct guestfs_inotify_event_list *, const struct guestfs_inotify_event_list *);
 
 struct guestfs_inotify_event *guestfs_copy_inotify_event (const struct guestfs_inotify_event *);
 struct guestfs_inotify_event_list *guestfs_copy_inotify_event_list (const struct guestfs_inotify_event_list *);
 
 void guestfs_free_inotify_event (struct guestfs_inotify_event *);
 void guestfs_free_inotify_event_list (struct guestfs_inotify_event_list *);
</pre> <h3>guestfs_partition</h3>
<pre> struct guestfs_partition {
   int32_t part_num;
   uint64_t part_start;
   uint64_t part_end;
   uint64_t part_size;
 };
 
 struct guestfs_partition_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_partition *val; /* Elements. */
 };
 int guestfs_compare_partition (const struct guestfs_partition *, const struct guestfs_partition *);
 int guestfs_compare_partition_list (const struct guestfs_partition_list *, const struct guestfs_partition_list *);
 
 struct guestfs_partition *guestfs_copy_partition (const struct guestfs_partition *);
 struct guestfs_partition_list *guestfs_copy_partition_list (const struct guestfs_partition_list *);
 
 void guestfs_free_partition (struct guestfs_partition *);
 void guestfs_free_partition_list (struct guestfs_partition_list *);
</pre> <h3>guestfs_application</h3>
<pre> struct guestfs_application {
   char *app_name;
   char *app_display_name;
   int32_t app_epoch;
   char *app_version;
   char *app_release;
   char *app_install_path;
   char *app_trans_path;
   char *app_publisher;
   char *app_url;
   char *app_source_package;
   char *app_summary;
   char *app_description;
 };
 
 struct guestfs_application_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_application *val; /* Elements. */
 };
 int guestfs_compare_application (const struct guestfs_application *, const struct guestfs_application *);
 int guestfs_compare_application_list (const struct guestfs_application_list *, const struct guestfs_application_list *);
 
 struct guestfs_application *guestfs_copy_application (const struct guestfs_application *);
 struct guestfs_application_list *guestfs_copy_application_list (const struct guestfs_application_list *);
 
 void guestfs_free_application (struct guestfs_application *);
 void guestfs_free_application_list (struct guestfs_application_list *);
</pre> <h3>guestfs_application2</h3>
<pre> struct guestfs_application2 {
   char *app2_name;
   char *app2_display_name;
   int32_t app2_epoch;
   char *app2_version;
   char *app2_release;
   char *app2_arch;
   char *app2_install_path;
   char *app2_trans_path;
   char *app2_publisher;
   char *app2_url;
   char *app2_source_package;
   char *app2_summary;
   char *app2_description;
   char *app2_class;
   char *app2_spare2;
   char *app2_spare3;
   char *app2_spare4;
 };
 
 struct guestfs_application2_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_application2 *val; /* Elements. */
 };
 int guestfs_compare_application2 (const struct guestfs_application2 *, const struct guestfs_application2 *);
 int guestfs_compare_application2_list (const struct guestfs_application2_list *, const struct guestfs_application2_list *);
 
 struct guestfs_application2 *guestfs_copy_application2 (const struct guestfs_application2 *);
 struct guestfs_application2_list *guestfs_copy_application2_list (const struct guestfs_application2_list *);
 
 void guestfs_free_application2 (struct guestfs_application2 *);
 void guestfs_free_application2_list (struct guestfs_application2_list *);
</pre> <h3>guestfs_isoinfo</h3>
<pre> struct guestfs_isoinfo {
   char *iso_system_id;
   char *iso_volume_id;
   uint32_t iso_volume_space_size;
   uint32_t iso_volume_set_size;
   uint32_t iso_volume_sequence_number;
   uint32_t iso_logical_block_size;
   char *iso_volume_set_id;
   char *iso_publisher_id;
   char *iso_data_preparer_id;
   char *iso_application_id;
   char *iso_copyright_file_id;
   char *iso_abstract_file_id;
   char *iso_bibliographic_file_id;
   int64_t iso_volume_creation_t;
   int64_t iso_volume_modification_t;
   int64_t iso_volume_expiration_t;
   int64_t iso_volume_effective_t;
 };
 
 struct guestfs_isoinfo_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_isoinfo *val; /* Elements. */
 };
 int guestfs_compare_isoinfo (const struct guestfs_isoinfo *, const struct guestfs_isoinfo *);
 int guestfs_compare_isoinfo_list (const struct guestfs_isoinfo_list *, const struct guestfs_isoinfo_list *);
 
 struct guestfs_isoinfo *guestfs_copy_isoinfo (const struct guestfs_isoinfo *);
 struct guestfs_isoinfo_list *guestfs_copy_isoinfo_list (const struct guestfs_isoinfo_list *);
 
 void guestfs_free_isoinfo (struct guestfs_isoinfo *);
 void guestfs_free_isoinfo_list (struct guestfs_isoinfo_list *);
</pre> <h3>guestfs_mdstat</h3>
<pre> struct guestfs_mdstat {
   char *mdstat_device;
   int32_t mdstat_index;
   char *mdstat_flags;
 };
 
 struct guestfs_mdstat_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_mdstat *val; /* Elements. */
 };
 int guestfs_compare_mdstat (const struct guestfs_mdstat *, const struct guestfs_mdstat *);
 int guestfs_compare_mdstat_list (const struct guestfs_mdstat_list *, const struct guestfs_mdstat_list *);
 
 struct guestfs_mdstat *guestfs_copy_mdstat (const struct guestfs_mdstat *);
 struct guestfs_mdstat_list *guestfs_copy_mdstat_list (const struct guestfs_mdstat_list *);
 
 void guestfs_free_mdstat (struct guestfs_mdstat *);
 void guestfs_free_mdstat_list (struct guestfs_mdstat_list *);
</pre> <h3>guestfs_btrfssubvolume</h3>
<pre> struct guestfs_btrfssubvolume {
   uint64_t btrfssubvolume_id;
   uint64_t btrfssubvolume_top_level_id;
   char *btrfssubvolume_path;
 };
 
 struct guestfs_btrfssubvolume_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_btrfssubvolume *val; /* Elements. */
 };
 int guestfs_compare_btrfssubvolume (const struct guestfs_btrfssubvolume *, const struct guestfs_btrfssubvolume *);
 int guestfs_compare_btrfssubvolume_list (const struct guestfs_btrfssubvolume_list *, const struct guestfs_btrfssubvolume_list *);
 
 struct guestfs_btrfssubvolume *guestfs_copy_btrfssubvolume (const struct guestfs_btrfssubvolume *);
 struct guestfs_btrfssubvolume_list *guestfs_copy_btrfssubvolume_list (const struct guestfs_btrfssubvolume_list *);
 
 void guestfs_free_btrfssubvolume (struct guestfs_btrfssubvolume *);
 void guestfs_free_btrfssubvolume_list (struct guestfs_btrfssubvolume_list *);
</pre> <h3>guestfs_btrfsqgroup</h3>
<pre> struct guestfs_btrfsqgroup {
   char *btrfsqgroup_id;
   uint64_t btrfsqgroup_rfer;
   uint64_t btrfsqgroup_excl;
 };
 
 struct guestfs_btrfsqgroup_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_btrfsqgroup *val; /* Elements. */
 };
 int guestfs_compare_btrfsqgroup (const struct guestfs_btrfsqgroup *, const struct guestfs_btrfsqgroup *);
 int guestfs_compare_btrfsqgroup_list (const struct guestfs_btrfsqgroup_list *, const struct guestfs_btrfsqgroup_list *);
 
 struct guestfs_btrfsqgroup *guestfs_copy_btrfsqgroup (const struct guestfs_btrfsqgroup *);
 struct guestfs_btrfsqgroup_list *guestfs_copy_btrfsqgroup_list (const struct guestfs_btrfsqgroup_list *);
 
 void guestfs_free_btrfsqgroup (struct guestfs_btrfsqgroup *);
 void guestfs_free_btrfsqgroup_list (struct guestfs_btrfsqgroup_list *);
</pre> <h3>guestfs_btrfsbalance</h3>
<pre> struct guestfs_btrfsbalance {
   char *btrfsbalance_status;
   uint64_t btrfsbalance_total;
   uint64_t btrfsbalance_balanced;
   uint64_t btrfsbalance_considered;
   uint64_t btrfsbalance_left;
 };
 
 struct guestfs_btrfsbalance_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_btrfsbalance *val; /* Elements. */
 };
 int guestfs_compare_btrfsbalance (const struct guestfs_btrfsbalance *, const struct guestfs_btrfsbalance *);
 int guestfs_compare_btrfsbalance_list (const struct guestfs_btrfsbalance_list *, const struct guestfs_btrfsbalance_list *);
 
 struct guestfs_btrfsbalance *guestfs_copy_btrfsbalance (const struct guestfs_btrfsbalance *);
 struct guestfs_btrfsbalance_list *guestfs_copy_btrfsbalance_list (const struct guestfs_btrfsbalance_list *);
 
 void guestfs_free_btrfsbalance (struct guestfs_btrfsbalance *);
 void guestfs_free_btrfsbalance_list (struct guestfs_btrfsbalance_list *);
</pre> <h3>guestfs_btrfsscrub</h3>
<pre> struct guestfs_btrfsscrub {
   uint64_t btrfsscrub_data_extents_scrubbed;
   uint64_t btrfsscrub_tree_extents_scrubbed;
   uint64_t btrfsscrub_data_bytes_scrubbed;
   uint64_t btrfsscrub_tree_bytes_scrubbed;
   uint64_t btrfsscrub_read_errors;
   uint64_t btrfsscrub_csum_errors;
   uint64_t btrfsscrub_verify_errors;
   uint64_t btrfsscrub_no_csum;
   uint64_t btrfsscrub_csum_discards;
   uint64_t btrfsscrub_super_errors;
   uint64_t btrfsscrub_malloc_errors;
   uint64_t btrfsscrub_uncorrectable_errors;
   uint64_t btrfsscrub_unverified_errors;
   uint64_t btrfsscrub_corrected_errors;
   uint64_t btrfsscrub_last_physical;
 };
 
 struct guestfs_btrfsscrub_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_btrfsscrub *val; /* Elements. */
 };
 int guestfs_compare_btrfsscrub (const struct guestfs_btrfsscrub *, const struct guestfs_btrfsscrub *);
 int guestfs_compare_btrfsscrub_list (const struct guestfs_btrfsscrub_list *, const struct guestfs_btrfsscrub_list *);
 
 struct guestfs_btrfsscrub *guestfs_copy_btrfsscrub (const struct guestfs_btrfsscrub *);
 struct guestfs_btrfsscrub_list *guestfs_copy_btrfsscrub_list (const struct guestfs_btrfsscrub_list *);
 
 void guestfs_free_btrfsscrub (struct guestfs_btrfsscrub *);
 void guestfs_free_btrfsscrub_list (struct guestfs_btrfsscrub_list *);
</pre> <h3>guestfs_xfsinfo</h3>
<pre> struct guestfs_xfsinfo {
   char *xfs_mntpoint;
   uint32_t xfs_inodesize;
   uint32_t xfs_agcount;
   uint32_t xfs_agsize;
   uint32_t xfs_sectsize;
   uint32_t xfs_attr;
   uint32_t xfs_blocksize;
   uint64_t xfs_datablocks;
   uint32_t xfs_imaxpct;
   uint32_t xfs_sunit;
   uint32_t xfs_swidth;
   uint32_t xfs_dirversion;
   uint32_t xfs_dirblocksize;
   uint32_t xfs_cimode;
   char *xfs_logname;
   uint32_t xfs_logblocksize;
   uint32_t xfs_logblocks;
   uint32_t xfs_logversion;
   uint32_t xfs_logsectsize;
   uint32_t xfs_logsunit;
   uint32_t xfs_lazycount;
   char *xfs_rtname;
   uint32_t xfs_rtextsize;
   uint64_t xfs_rtblocks;
   uint64_t xfs_rtextents;
 };
 
 struct guestfs_xfsinfo_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_xfsinfo *val; /* Elements. */
 };
 int guestfs_compare_xfsinfo (const struct guestfs_xfsinfo *, const struct guestfs_xfsinfo *);
 int guestfs_compare_xfsinfo_list (const struct guestfs_xfsinfo_list *, const struct guestfs_xfsinfo_list *);
 
 struct guestfs_xfsinfo *guestfs_copy_xfsinfo (const struct guestfs_xfsinfo *);
 struct guestfs_xfsinfo_list *guestfs_copy_xfsinfo_list (const struct guestfs_xfsinfo_list *);
 
 void guestfs_free_xfsinfo (struct guestfs_xfsinfo *);
 void guestfs_free_xfsinfo_list (struct guestfs_xfsinfo_list *);
</pre> <h3>guestfs_utsname</h3>
<pre> struct guestfs_utsname {
   char *uts_sysname;
   char *uts_release;
   char *uts_version;
   char *uts_machine;
 };
 
 struct guestfs_utsname_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_utsname *val; /* Elements. */
 };
 int guestfs_compare_utsname (const struct guestfs_utsname *, const struct guestfs_utsname *);
 int guestfs_compare_utsname_list (const struct guestfs_utsname_list *, const struct guestfs_utsname_list *);
 
 struct guestfs_utsname *guestfs_copy_utsname (const struct guestfs_utsname *);
 struct guestfs_utsname_list *guestfs_copy_utsname_list (const struct guestfs_utsname_list *);
 
 void guestfs_free_utsname (struct guestfs_utsname *);
 void guestfs_free_utsname_list (struct guestfs_utsname_list *);
</pre> <h3>guestfs_hivex_node</h3>
<pre> struct guestfs_hivex_node {
   int64_t hivex_node_h;
 };
 
 struct guestfs_hivex_node_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_hivex_node *val; /* Elements. */
 };
 int guestfs_compare_hivex_node (const struct guestfs_hivex_node *, const struct guestfs_hivex_node *);
 int guestfs_compare_hivex_node_list (const struct guestfs_hivex_node_list *, const struct guestfs_hivex_node_list *);
 
 struct guestfs_hivex_node *guestfs_copy_hivex_node (const struct guestfs_hivex_node *);
 struct guestfs_hivex_node_list *guestfs_copy_hivex_node_list (const struct guestfs_hivex_node_list *);
 
 void guestfs_free_hivex_node (struct guestfs_hivex_node *);
 void guestfs_free_hivex_node_list (struct guestfs_hivex_node_list *);
</pre> <h3>guestfs_hivex_value</h3>
<pre> struct guestfs_hivex_value {
   int64_t hivex_value_h;
 };
 
 struct guestfs_hivex_value_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_hivex_value *val; /* Elements. */
 };
 int guestfs_compare_hivex_value (const struct guestfs_hivex_value *, const struct guestfs_hivex_value *);
 int guestfs_compare_hivex_value_list (const struct guestfs_hivex_value_list *, const struct guestfs_hivex_value_list *);
 
 struct guestfs_hivex_value *guestfs_copy_hivex_value (const struct guestfs_hivex_value *);
 struct guestfs_hivex_value_list *guestfs_copy_hivex_value_list (const struct guestfs_hivex_value_list *);
 
 void guestfs_free_hivex_value (struct guestfs_hivex_value *);
 void guestfs_free_hivex_value_list (struct guestfs_hivex_value_list *);
</pre> <h3>guestfs_internal_mountable</h3>
<pre> struct guestfs_internal_mountable {
   int32_t im_type;
   char *im_device;
   char *im_volume;
 };
 
 struct guestfs_internal_mountable_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_internal_mountable *val; /* Elements. */
 };
 int guestfs_compare_internal_mountable (const struct guestfs_internal_mountable *, const struct guestfs_internal_mountable *);
 int guestfs_compare_internal_mountable_list (const struct guestfs_internal_mountable_list *, const struct guestfs_internal_mountable_list *);
 
 struct guestfs_internal_mountable *guestfs_copy_internal_mountable (const struct guestfs_internal_mountable *);
 struct guestfs_internal_mountable_list *guestfs_copy_internal_mountable_list (const struct guestfs_internal_mountable_list *);
 
 void guestfs_free_internal_mountable (struct guestfs_internal_mountable *);
 void guestfs_free_internal_mountable_list (struct guestfs_internal_mountable_list *);
</pre> <h3>guestfs_tsk_dirent</h3>
<pre> struct guestfs_tsk_dirent {
   uint64_t tsk_inode;
   char tsk_type;
   int64_t tsk_size;
   char *tsk_name;
   uint32_t tsk_flags;
   int64_t tsk_atime_sec;
   int64_t tsk_atime_nsec;
   int64_t tsk_mtime_sec;
   int64_t tsk_mtime_nsec;
   int64_t tsk_ctime_sec;
   int64_t tsk_ctime_nsec;
   int64_t tsk_crtime_sec;
   int64_t tsk_crtime_nsec;
   int64_t tsk_nlink;
   char *tsk_link;
   int64_t tsk_spare1;
 };
 
 struct guestfs_tsk_dirent_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_tsk_dirent *val; /* Elements. */
 };
 int guestfs_compare_tsk_dirent (const struct guestfs_tsk_dirent *, const struct guestfs_tsk_dirent *);
 int guestfs_compare_tsk_dirent_list (const struct guestfs_tsk_dirent_list *, const struct guestfs_tsk_dirent_list *);
 
 struct guestfs_tsk_dirent *guestfs_copy_tsk_dirent (const struct guestfs_tsk_dirent *);
 struct guestfs_tsk_dirent_list *guestfs_copy_tsk_dirent_list (const struct guestfs_tsk_dirent_list *);
 
 void guestfs_free_tsk_dirent (struct guestfs_tsk_dirent *);
 void guestfs_free_tsk_dirent_list (struct guestfs_tsk_dirent_list *);
</pre> <h3>guestfs_yara_detection</h3>
<pre> struct guestfs_yara_detection {
   char *yara_name;
   char *yara_rule;
 };
 
 struct guestfs_yara_detection_list {
   uint32_t len; /* Number of elements in list. */
   struct guestfs_yara_detection *val; /* Elements. */
 };
 int guestfs_compare_yara_detection (const struct guestfs_yara_detection *, const struct guestfs_yara_detection *);
 int guestfs_compare_yara_detection_list (const struct guestfs_yara_detection_list *, const struct guestfs_yara_detection_list *);
 
 struct guestfs_yara_detection *guestfs_copy_yara_detection (const struct guestfs_yara_detection *);
 struct guestfs_yara_detection_list *guestfs_copy_yara_detection_list (const struct guestfs_yara_detection_list *);
 
 void guestfs_free_yara_detection (struct guestfs_yara_detection *);
 void guestfs_free_yara_detection_list (struct guestfs_yara_detection_list *);
</pre> <h2>AVAILABILITY</h2> <h3>GROUPS OF FUNCTIONALITY IN THE APPLIANCE</h3>
<p>Using &quot;guestfs_available&quot; you can test availability of the following groups of functions. This test queries the appliance to see if the appliance you are currently using supports the functionality.</p>
<dl> 
<dt><b>acl</b></dt> 
<dd>The following functions: &quot;guestfs_acl_delete_def_file&quot; &quot;guestfs_acl_get_file&quot; &quot;guestfs_acl_set_file&quot;</dd> 
<dt><b>blkdiscard</b></dt> 
<dd>The following functions: &quot;guestfs_blkdiscard&quot;</dd> 
<dt><b>blkdiscardzeroes</b></dt> 
<dd>The following functions: &quot;guestfs_blkdiscardzeroes&quot;</dd> 
<dt><b>btrfs</b></dt> 
<dd>The following functions: &quot;guestfs_btrfs_balance_cancel&quot; &quot;guestfs_btrfs_balance_pause&quot; &quot;guestfs_btrfs_balance_resume&quot; &quot;guestfs_btrfs_balance_status&quot; &quot;guestfs_btrfs_device_add&quot; &quot;guestfs_btrfs_device_delete&quot; &quot;guestfs_btrfs_filesystem_balance&quot; &quot;guestfs_btrfs_filesystem_defragment&quot; &quot;guestfs_btrfs_filesystem_resize&quot; &quot;guestfs_btrfs_filesystem_show&quot; &quot;guestfs_btrfs_filesystem_sync&quot; &quot;guestfs_btrfs_fsck&quot; &quot;guestfs_btrfs_image&quot; &quot;guestfs_btrfs_qgroup_assign&quot; &quot;guestfs_btrfs_qgroup_create&quot; &quot;guestfs_btrfs_qgroup_destroy&quot; &quot;guestfs_btrfs_qgroup_limit&quot; &quot;guestfs_btrfs_qgroup_remove&quot; &quot;guestfs_btrfs_qgroup_show&quot; &quot;guestfs_btrfs_quota_enable&quot; &quot;guestfs_btrfs_quota_rescan&quot; &quot;guestfs_btrfs_replace&quot; &quot;guestfs_btrfs_rescue_chunk_recover&quot; &quot;guestfs_btrfs_rescue_super_recover&quot; &quot;guestfs_btrfs_scrub_cancel&quot; &quot;guestfs_btrfs_scrub_full&quot; &quot;guestfs_btrfs_scrub_resume&quot; &quot;guestfs_btrfs_scrub_start&quot; &quot;guestfs_btrfs_scrub_status&quot; &quot;guestfs_btrfs_set_seeding&quot; &quot;guestfs_btrfs_subvolume_create&quot; &quot;guestfs_btrfs_subvolume_delete&quot; &quot;guestfs_btrfs_subvolume_get_default&quot; &quot;guestfs_btrfs_subvolume_list&quot; &quot;guestfs_btrfs_subvolume_set_default&quot; &quot;guestfs_btrfs_subvolume_show&quot; &quot;guestfs_btrfs_subvolume_snapshot&quot; &quot;guestfs_btrfstune_enable_extended_inode_refs&quot; &quot;guestfs_btrfstune_enable_skinny_metadata_extent_refs&quot; &quot;guestfs_btrfstune_seeding&quot; &quot;guestfs_mkfs_btrfs&quot;</dd> 
<dt><b>clevisluks</b></dt> 
<dd>The following functions: &quot;guestfs_clevis_luks_unlock&quot;</dd> 
<dt><b>extlinux</b></dt> 
<dd>The following functions: &quot;guestfs_extlinux&quot;</dd> 
<dt><b>f2fs</b></dt> 
<dd>The following functions: &quot;guestfs_f2fs_expand&quot;</dd> 
<dt><b>fstrim</b></dt> 
<dd>The following functions: &quot;guestfs_fstrim&quot;</dd> 
<dt><b>gdisk</b></dt> 
<dd>The following functions: &quot;guestfs_part_expand_gpt&quot;</dd> 
<dt><b>grub</b></dt> 
<dd>The following functions: &quot;guestfs_grub_install&quot;</dd> 
<dt><b>hivex</b></dt> 
<dd>The following functions: &quot;guestfs_hivex_close&quot; &quot;guestfs_hivex_commit&quot; &quot;guestfs_hivex_node_add_child&quot; &quot;guestfs_hivex_node_children&quot; &quot;guestfs_hivex_node_delete_child&quot; &quot;guestfs_hivex_node_get_child&quot; &quot;guestfs_hivex_node_get_value&quot; &quot;guestfs_hivex_node_name&quot; &quot;guestfs_hivex_node_parent&quot; &quot;guestfs_hivex_node_set_value&quot; &quot;guestfs_hivex_node_values&quot; &quot;guestfs_hivex_open&quot; &quot;guestfs_hivex_root&quot; &quot;guestfs_hivex_value_key&quot; &quot;guestfs_hivex_value_string&quot; &quot;guestfs_hivex_value_type&quot; &quot;guestfs_hivex_value_utf8&quot; &quot;guestfs_hivex_value_value&quot;</dd> 
<dt><b>inotify</b></dt> 
<dd>The following functions: &quot;guestfs_inotify_add_watch&quot; &quot;guestfs_inotify_close&quot; &quot;guestfs_inotify_files&quot; &quot;guestfs_inotify_init&quot; &quot;guestfs_inotify_read&quot; &quot;guestfs_inotify_rm_watch&quot;</dd> 
<dt><b>journal</b></dt> 
<dd>The following functions: &quot;guestfs_internal_journal_get&quot; &quot;guestfs_journal_close&quot; &quot;guestfs_journal_get_data_threshold&quot; &quot;guestfs_journal_get_realtime_usec&quot; &quot;guestfs_journal_next&quot; &quot;guestfs_journal_open&quot; &quot;guestfs_journal_set_data_threshold&quot; &quot;guestfs_journal_skip&quot;</dd> 
<dt><b>ldm</b></dt> 
<dd>The following functions: &quot;guestfs_ldmtool_create_all&quot; &quot;guestfs_ldmtool_diskgroup_disks&quot; &quot;guestfs_ldmtool_diskgroup_name&quot; &quot;guestfs_ldmtool_diskgroup_volumes&quot; &quot;guestfs_ldmtool_remove_all&quot; &quot;guestfs_ldmtool_scan&quot; &quot;guestfs_ldmtool_scan_devices&quot; &quot;guestfs_ldmtool_volume_hint&quot; &quot;guestfs_ldmtool_volume_partitions&quot; &quot;guestfs_ldmtool_volume_type&quot; &quot;guestfs_list_ldm_partitions&quot; &quot;guestfs_list_ldm_volumes&quot;</dd> 
<dt><b>libtsk</b></dt> 
<dd>The following functions: &quot;guestfs_internal_filesystem_walk&quot; &quot;guestfs_internal_find_inode&quot;</dd> 
<dt><b>libyara</b></dt> 
<dd>The following functions: &quot;guestfs_internal_yara_scan&quot; &quot;guestfs_yara_destroy&quot; &quot;guestfs_yara_load&quot;</dd> 
<dt><b>linuxcaps</b></dt> 
<dd>The following functions: &quot;guestfs_cap_get_file&quot; &quot;guestfs_cap_set_file&quot;</dd> 
<dt><b>linuxfsuuid</b></dt> 
<dd>The following functions: &quot;guestfs_mke2fs_JU&quot; &quot;guestfs_mke2journal_U&quot; &quot;guestfs_mkswap_U&quot; &quot;guestfs_swapoff_uuid&quot; &quot;guestfs_swapon_uuid&quot;</dd> 
<dt><b>linuxmodules</b></dt> 
<dd>The following functions: &quot;guestfs_modprobe&quot;</dd> 
<dt><b>linuxxattrs</b></dt> 
<dd>The following functions: &quot;guestfs_getxattr&quot; &quot;guestfs_getxattrs&quot; &quot;guestfs_internal_lxattrlist&quot; &quot;guestfs_lgetxattr&quot; &quot;guestfs_lgetxattrs&quot; &quot;guestfs_lremovexattr&quot; &quot;guestfs_lsetxattr&quot; &quot;guestfs_removexattr&quot; &quot;guestfs_setxattr&quot;</dd> 
<dt><b>luks</b></dt> 
<dd>The following functions: &quot;guestfs_cryptsetup_close&quot; &quot;guestfs_cryptsetup_open&quot; &quot;guestfs_luks_add_key&quot; &quot;guestfs_luks_close&quot; &quot;guestfs_luks_format&quot; &quot;guestfs_luks_format_cipher&quot; &quot;guestfs_luks_kill_slot&quot; &quot;guestfs_luks_open&quot; &quot;guestfs_luks_open_ro&quot; &quot;guestfs_luks_uuid&quot;</dd> 
<dt><b>lvm2</b></dt> 
<dd>The following functions: &quot;guestfs_lvcreate&quot; &quot;guestfs_lvcreate_free&quot; &quot;guestfs_lvm_remove_all&quot; &quot;guestfs_lvm_set_filter&quot; &quot;guestfs_lvremove&quot; &quot;guestfs_lvresize&quot; &quot;guestfs_lvresize_free&quot; &quot;guestfs_lvs&quot; &quot;guestfs_lvs_full&quot; &quot;guestfs_pvchange_uuid&quot; &quot;guestfs_pvchange_uuid_all&quot; &quot;guestfs_pvcreate&quot; &quot;guestfs_pvremove&quot; &quot;guestfs_pvresize&quot; &quot;guestfs_pvresize_size&quot; &quot;guestfs_pvs&quot; &quot;guestfs_pvs_full&quot; &quot;guestfs_vg_activate&quot; &quot;guestfs_vg_activate_all&quot; &quot;guestfs_vgchange_uuid&quot; &quot;guestfs_vgchange_uuid_all&quot; &quot;guestfs_vgcreate&quot; &quot;guestfs_vgmeta&quot; &quot;guestfs_vgremove&quot; &quot;guestfs_vgs&quot; &quot;guestfs_vgs_full&quot;</dd> 
<dt><b>mdadm</b></dt> 
<dd>The following functions: &quot;guestfs_md_create&quot; &quot;guestfs_md_detail&quot; &quot;guestfs_md_stat&quot; &quot;guestfs_md_stop&quot;</dd> 
<dt><b>mknod</b></dt> 
<dd>The following functions: &quot;guestfs_mkfifo&quot; &quot;guestfs_mknod&quot; &quot;guestfs_mknod_b&quot; &quot;guestfs_mknod_c&quot;</dd> 
<dt><b>ntfs3g</b></dt> 
<dd>The following functions: &quot;guestfs_ntfs_3g_probe&quot; &quot;guestfs_ntfs_chmod&quot; &quot;guestfs_ntfsclone_in&quot; &quot;guestfs_ntfsclone_out&quot; &quot;guestfs_ntfsfix&quot;</dd> 
<dt><b>ntfsprogs</b></dt> 
<dd>The following functions: &quot;guestfs_ntfsresize&quot; &quot;guestfs_ntfsresize_size&quot;</dd> 
<dt><b>rsync</b></dt> 
<dd>The following functions: &quot;guestfs_rsync&quot; &quot;guestfs_rsync_in&quot; &quot;guestfs_rsync_out&quot;</dd> 
<dt><b>scrub</b></dt> 
<dd>The following functions: &quot;guestfs_scrub_device&quot; &quot;guestfs_scrub_file&quot; &quot;guestfs_scrub_freespace&quot;</dd> 
<dt><b>selinux</b></dt> 
<dd>The following functions: &quot;guestfs_getcon&quot; &quot;guestfs_setcon&quot;</dd> 
<dt><b>selinuxrelabel</b></dt> 
<dd>The following functions: &quot;guestfs_selinux_relabel&quot; &quot;guestfs_setfiles&quot;</dd> 
<dt><b>sleuthkit</b></dt> 
<dd>The following functions: &quot;guestfs_download_blocks&quot; &quot;guestfs_download_inode&quot;</dd> 
<dt><b>squashfs</b></dt> 
<dd>The following functions: &quot;guestfs_mksquashfs&quot;</dd> 
<dt><b>syslinux</b></dt> 
<dd>The following functions: &quot;guestfs_syslinux&quot;</dd> 
<dt><b>wipefs</b></dt> 
<dd>The following functions: &quot;guestfs_wipefs&quot;</dd> 
<dt><b>xfs</b></dt> 
<dd>The following functions: &quot;guestfs_xfs_admin&quot; &quot;guestfs_xfs_growfs&quot; &quot;guestfs_xfs_info&quot; &quot;guestfs_xfs_info2&quot; &quot;guestfs_xfs_repair&quot;</dd> 
<dt><b>xz</b></dt> 
<dd>The following functions: &quot;guestfs_txz_in&quot; &quot;guestfs_txz_out&quot;</dd> 
<dt><b>zerofree</b></dt> 
<dd>The following functions: &quot;guestfs_zerofree&quot;</dd>
</dl> <h3>FILESYSTEM AVAILABLE</h3>
<p>The &quot;guestfs_filesystem_available&quot; call tests whether a filesystem type is supported by the appliance kernel.</p>
<p>This is mainly useful as a negative test. If this returns true, it doesn't mean that a particular filesystem can be mounted, since filesystems can fail for other reasons such as it being a later version of the filesystem, or having incompatible features.</p> <h3>GUESTFISH supported COMMAND</h3>
<p>In <b>guestfish</b>(3) there is a handy interactive command &quot;supported&quot; which prints out the available groups and whether they are supported by this build of libguestfs. Note however that you have to do &quot;run&quot; first.</p> <h3>SINGLE CALLS AT COMPILE TIME</h3>
<p>Since version 1.5.8, &quot;&lt;guestfs.h&gt;&quot; defines symbols for each C API function, such as:</p>

<pre> #define GUESTFS_HAVE_DD 1
</pre>
<p>if &quot;guestfs_dd&quot; is available.</p>
<p>Before version 1.5.8, if you needed to test whether a single libguestfs function is available at compile time, we recommended using build tools such as autoconf or cmake. For example in autotools you could use:</p>

<pre> AC_CHECK_LIB([guestfs],[guestfs_create])
 AC_CHECK_FUNCS([guestfs_dd])
</pre>
<p>which would result in &quot;HAVE_GUESTFS_DD&quot; being either defined or not defined in your program.</p> <h3>SINGLE CALLS AT RUN TIME</h3>
<p>Testing at compile time doesn't guarantee that a function really exists in the library. The reason is that you might be dynamically linked against a previous <i>libguestfs.so</i> (dynamic library) which doesn't have the call. This situation unfortunately results in a segmentation fault, which is a shortcoming of the C dynamic linking system itself.</p>
<p>You can use <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3) to test if a function is available at run time, as in this example program (note that you still need the compile time check as well):</p>

<pre> #include &lt;stdio.h&gt;
 #include &lt;stdlib.h&gt;
 #include &lt;unistd.h&gt;
 #include &lt;dlfcn.h&gt;
 #include &lt;guestfs.h&gt;
 
 main ()
 {
 #ifdef GUESTFS_HAVE_DD
   void *dl;
   int has_function;
 
   /* Test if the function guestfs_dd is really available. */
   dl = dlopen (NULL, RTLD_LAZY);
   if (!dl) {
     fprintf (stderr, &quot;dlopen: %s\n&quot;, dlerror ());
     exit (EXIT_FAILURE);
   }
   has_function = dlsym (dl, &quot;guestfs_dd&quot;) != NULL;
   dlclose (dl);
 
   if (!has_function)
     printf (&quot;this libguestfs.so does NOT have guestfs_dd function\n&quot;);
   else {
     printf (&quot;this libguestfs.so has guestfs_dd function\n&quot;);
     /* Now it's safe to call
     guestfs_dd (g, &quot;foo&quot;, &quot;bar&quot;);
     */
   }
 #else
   printf (&quot;guestfs_dd function was not found at compile time\n&quot;);
 #endif
  }
</pre>
<p>You may think the above is an awful lot of hassle, and it is. There are other ways outside of the C linking system to ensure that this kind of incompatibility never arises, such as using package versioning:</p>

<pre> Requires: libguestfs &gt;= 1.0.80
</pre> <h2>CALLS WITH OPTIONAL ARGUMENTS</h2>
<p>A recent feature of the API is the introduction of calls which take optional arguments. In C these are declared 3 ways. The main way is as a call which takes variable arguments (ie. &quot;...&quot;), as in this example:</p>

<pre> int guestfs_add_drive_opts (guestfs_h *g, const char *filename, ...);
</pre>
<p>Call this with a list of optional arguments, terminated by -1. So to call with no optional arguments specified:</p>

<pre> guestfs_add_drive_opts (g, filename, -1);
</pre>
<p>With a single optional argument:</p>

<pre> guestfs_add_drive_opts (g, filename,
                         GUESTFS_ADD_DRIVE_OPTS_FORMAT, &quot;qcow2&quot;,
                         -1);
</pre>
<p>With two:</p>

<pre> guestfs_add_drive_opts (g, filename,
                         GUESTFS_ADD_DRIVE_OPTS_FORMAT, &quot;qcow2&quot;,
                         GUESTFS_ADD_DRIVE_OPTS_READONLY, 1,
                         -1);
</pre>
<p>and so forth. Don’t forget the terminating -1 otherwise Bad Things will happen!</p> <h3>USING va_list FOR OPTIONAL ARGUMENTS</h3>
<p>The second variant has the same name with the suffix &quot;_va&quot;, which works the same way but takes a &quot;va_list&quot;. See the C manual for details. For the example function, this is declared:</p>

<pre> int guestfs_add_drive_opts_va (guestfs_h *g, const char *filename,
                                va_list args);
</pre> <h3>CONSTRUCTING OPTIONAL ARGUMENTS</h3>
<p>The third variant is useful where you need to construct these calls. You pass in a structure where you fill in the optional fields. The structure has a bitmask as the first element which you must set to indicate which fields you have filled in. For our example function the structure and call are declared:</p>

<pre> struct guestfs_add_drive_opts_argv {
   uint64_t bitmask;
   int readonly;
   const char *format;
   /* ... */
 };
 int guestfs_add_drive_opts_argv (guestfs_h *g, const char *filename,
              const struct guestfs_add_drive_opts_argv *optargs);
</pre>
<p>You could call it like this:</p>

<pre> struct guestfs_add_drive_opts_argv optargs = {
   .bitmask = GUESTFS_ADD_DRIVE_OPTS_READONLY_BITMASK |
              GUESTFS_ADD_DRIVE_OPTS_FORMAT_BITMASK,
   .readonly = 1,
   .format = &quot;qcow2&quot;
 };
 
 guestfs_add_drive_opts_argv (g, filename, &amp;optargs);
</pre>
<p>Notes:</p>
<ul> <li>The &quot;_BITMASK&quot; suffix on each option name when specifying the bitmask.</li> <li>You do not need to fill in all fields of the structure.</li> <li>There must be a one-to-one correspondence between fields of the structure that are filled in, and bits set in the bitmask.</li>
</ul> <h3>OPTIONAL ARGUMENTS IN OTHER LANGUAGES</h3>
<p>In other languages, optional arguments are expressed in the way that is natural for that language. We refer you to the language-specific documentation for more details on that.</p>
<p>For guestfish, see &quot;OPTIONAL ARGUMENTS&quot; in <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</p> <h2>EVENTS</h2> <h3>SETTING CALLBACKS TO HANDLE EVENTS</h3>
<p><b>Note:</b> This section documents the generic event mechanism introduced in libguestfs 1.10, which you should use in new code if possible. The old functions &quot;guestfs_set_log_message_callback&quot;, &quot;guestfs_set_subprocess_quit_callback&quot;, &quot;guestfs_set_launch_done_callback&quot;, &quot;guestfs_set_close_callback&quot; and &quot;guestfs_set_progress_callback&quot; are no longer documented in this manual page. Because of the ABI guarantee, the old functions continue to work.</p>
<p>Handles generate events when certain things happen, such as log messages being generated, progress messages during long-running operations, or the handle being closed. The API calls described below let you register a callback to be called when events happen. You can register multiple callbacks (for the same, different or overlapping sets of events), and individually remove callbacks. If callbacks are not removed, then they remain in force until the handle is closed.</p>
<p>In the current implementation, events are only generated synchronously: that means that events (and hence callbacks) can only happen while you are in the middle of making another libguestfs call. The callback is called in the same thread.</p>
<p>Events may contain a payload, usually nothing (void), an array of 64 bit unsigned integers, or a message buffer. Payloads are discussed later on.</p> <h3>CLASSES OF EVENTS</h3>
<dl> 
<dt>GUESTFS_EVENT_CLOSE (payload type: void)</dt> 
<dd>The callback function will be called while the handle is being closed (synchronously from &quot;guestfs_close&quot;). <p>Note that libguestfs installs an <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3) handler to try to clean up handles that are open when the program exits. This means that this callback might be called indirectly from <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3), which can cause unexpected problems in higher-level languages (eg. if your HLL interpreter has already been cleaned up by the time this is called, and if your callback then jumps into some HLL function).</p> <p>If no callback is registered: the handle is closed without any callback being invoked.</p> </dd> 
<dt>GUESTFS_EVENT_SUBPROCESS_QUIT (payload type: void)</dt> 
<dd>The callback function will be called when the child process quits, either asynchronously or if killed by &quot;guestfs_kill_subprocess&quot;. (This corresponds to a transition from any state to the CONFIG state). <p>If no callback is registered: the event is ignored.</p> </dd> 
<dt>GUESTFS_EVENT_LAUNCH_DONE (payload type: void)</dt> 
<dd>The callback function will be called when the child process becomes ready first time after it has been launched. (This corresponds to a transition from LAUNCHING to the READY state). <p>If no callback is registered: the event is ignored.</p> </dd> 
<dt>GUESTFS_EVENT_PROGRESS (payload type: array of 4 x uint64_t)</dt> 
<dd>Some long-running operations can generate progress messages. If this callback is registered, then it will be called each time a progress message is generated (usually two seconds after the operation started, and three times per second thereafter until it completes, although the frequency may change in future versions). <p>The callback receives in the payload four unsigned 64 bit numbers which are (in order): &quot;proc_nr&quot;, &quot;serial&quot;, &quot;position&quot;, &quot;total&quot;.</p> <p>The units of &quot;total&quot; are not defined, although for some operations &quot;total&quot; may relate in some way to the amount of data to be transferred (eg. in bytes or megabytes), and &quot;position&quot; may be the portion which has been transferred.</p> <p>The only defined and stable parts of the API are:</p> </dd>
</dl> <ul> <li>The callback can display to the user some type of progress bar or indicator which shows the ratio of &quot;position&quot;:&quot;total&quot;.</li> <li>0 &lt;= &quot;position&quot; &lt;= &quot;total&quot;</li> <li>If any progress notification is sent during a call, then a final progress notification is always sent when &quot;position&quot; = &quot;total&quot; (<i>unless</i> the call fails with an error). <p>This is to simplify caller code, so callers can easily set the progress indicator to &quot;100%&quot; at the end of the operation, without requiring special code to detect this case.</p> </li> <li>For some calls we are unable to estimate the progress of the call, but we can still generate progress messages to indicate activity. This is known as &quot;pulse mode&quot;, and is directly supported by certain progress bar implementations (eg. GtkProgressBar). <p>For these calls, zero or more progress messages are generated with &quot;position = 0&quot; and &quot;total = 1&quot;, followed by a final message with &quot;position = total = 1&quot;.</p> <p>As noted above, if the call fails with an error then the final message may not be generated.</p> </li>
</ul> <p>The callback also receives the procedure number (&quot;proc_nr&quot;) and serial number (&quot;serial&quot;) of the call. These are only useful for debugging protocol issues, and the callback can normally ignore them. The callback may want to print these numbers in error messages or debugging messages.</p>
<p>If no callback is registered: progress messages are discarded.</p> <dl> 
<dt>GUESTFS_EVENT_APPLIANCE (payload type: message buffer)</dt> 
<dd>The callback function is called whenever a log message is generated by qemu, the appliance kernel, guestfsd (daemon), or utility programs. <p>If the verbose flag (&quot;guestfs_set_verbose&quot;) is set before launch (&quot;guestfs_launch&quot;) then additional debug messages are generated.</p> <p>If no callback is registered: the messages are discarded unless the verbose flag is set in which case they are sent to stderr. You can override the printing of verbose messages to stderr by setting up a callback.</p> </dd> 
<dt>GUESTFS_EVENT_LIBRARY (payload type: message buffer)</dt> 
<dd>The callback function is called whenever a log message is generated by the library part of libguestfs. <p>If the verbose flag (&quot;guestfs_set_verbose&quot;) is set then additional debug messages are generated.</p> <p>If no callback is registered: the messages are discarded unless the verbose flag is set in which case they are sent to stderr. You can override the printing of verbose messages to stderr by setting up a callback.</p> </dd> 
<dt>GUESTFS_EVENT_WARNING (payload type: message buffer)</dt> 
<dd>The callback function is called whenever a warning message is generated by the library part of libguestfs. <p>If no callback is registered: the messages are printed to stderr. You can override the printing of warning messages to stderr by setting up a callback.</p> </dd> 
<dt>GUESTFS_EVENT_TRACE (payload type: message buffer)</dt> 
<dd>The callback function is called whenever a trace message is generated. This only applies if the trace flag (&quot;guestfs_set_trace&quot;) is set. <p>If no callback is registered: the messages are sent to stderr. You can override the printing of trace messages to stderr by setting up a callback.</p> </dd> 
<dt>GUESTFS_EVENT_ENTER (payload type: function name)</dt> 
<dd>The callback function is called whenever a libguestfs function is entered. <p>The payload is a string which contains the name of the function that we are entering (not including &quot;guestfs_&quot; prefix).</p> <p>Note that libguestfs functions can call themselves, so you may see many events from a single call. A few libguestfs functions do not generate this event.</p> <p>If no callback is registered: the event is ignored.</p> </dd> 
<dt>GUESTFS_EVENT_LIBVIRT_AUTH (payload type: libvirt URI)</dt> 
<dd>For any API function that opens a libvirt connection, this event may be generated to indicate that libvirt demands authentication information. See &quot;LIBVIRT AUTHENTICATION&quot; below. <p>If no callback is registered: &quot;virConnectAuthPtrDefault&quot; is used (suitable for command-line programs only).</p> </dd>
</dl> <h3>EVENT API</h3>
<p><i>guestfs_set_event_callback</i></p>

<pre> int guestfs_set_event_callback (guestfs_h *g,
                                 guestfs_event_callback cb,
                                 uint64_t event_bitmask,
                                 int flags,
                                 void *opaque);
</pre>
<p>This function registers a callback (&quot;cb&quot;) for all event classes in the &quot;event_bitmask&quot;.</p>
<p>For example, to register for all log message events, you could call this function with the bitmask &quot;GUESTFS_EVENT_APPLIANCE|GUESTFS_EVENT_LIBRARY|GUESTFS_EVENT_WARNING&quot;. To register a single callback for all possible classes of events, use &quot;GUESTFS_EVENT_ALL&quot;.</p>
<p>&quot;flags&quot; should always be passed as 0.</p>
<p>&quot;opaque&quot; is an opaque pointer which is passed to the callback. You can use it for any purpose.</p>
<p>The return value is the event handle (an integer) which you can use to delete the callback (see below).</p>
<p>If there is an error, this function returns -1, and sets the error in the handle in the usual way (see &quot;guestfs_last_error&quot; etc.)</p>
<p>Callbacks remain in effect until they are deleted, or until the handle is closed.</p>
<p>In the case where multiple callbacks are registered for a particular event class, all of the callbacks are called. The order in which multiple callbacks are called is not defined.</p>
<p><i>guestfs_delete_event_callback</i></p>

<pre> void guestfs_delete_event_callback (guestfs_h *g, int event_handle);
</pre>
<p>Delete a callback that was previously registered. &quot;event_handle&quot; should be the integer that was returned by a previous call to &quot;guestfs_set_event_callback&quot; on the same handle.</p>
<p><i>guestfs_event_to_string</i></p>

<pre> char *guestfs_event_to_string (uint64_t event);
</pre>
<p>&quot;event&quot; is either a single event or a bitmask of events. This returns a string representation (useful for debugging or printing events).</p>
<p>A single event is returned as the name in lower case, eg. &quot;close&quot;.</p>
<p>A bitmask of several events is returned as a comma-separated list, eg. &quot;close,progress&quot;.</p>
<p>If zero is passed, then the empty string &quot;&quot; is returned.</p>
<p>On success this returns a string. On error it returns NULL and sets &quot;errno&quot;.</p>
<p>The returned string must be freed by the caller.</p>
<p><i>guestfs_event_callback</i></p>

<pre> typedef void (*guestfs_event_callback) (
                  guestfs_h *g,
                  void *opaque,
                  uint64_t event,
                  int event_handle,
                  int flags,
                  const char *buf, size_t buf_len,
                  const uint64_t *array, size_t array_len);
</pre>
<p>This is the type of the event callback function that you have to provide.</p>
<p>The basic parameters are: the handle (&quot;g&quot;), the opaque user pointer (&quot;opaque&quot;), the event class (eg. &quot;GUESTFS_EVENT_PROGRESS&quot;), the event handle, and &quot;flags&quot; which in the current API you should ignore.</p>
<p>The remaining parameters contain the event payload (if any). Each event may contain a payload, which usually relates to the event class, but for future proofing your code should be written to handle any payload for any event class.</p>
<p>&quot;buf&quot; and &quot;buf_len&quot; contain a message buffer (if &quot;buf_len == 0&quot;, then there is no message buffer). Note that this message buffer can contain arbitrary 8 bit data, including NUL bytes.</p>
<p>&quot;array&quot; and &quot;array_len&quot; is an array of 64 bit unsigned integers. At the moment this is only used for progress messages.</p> <h3>EXAMPLE: CAPTURING LOG MESSAGES</h3>
<p>A working program demonstrating this can be found in <i>examples/debug-logging.c</i> in the source of libguestfs.</p>
<p>One motivation for the generic event API was to allow GUI programs to capture debug and other messages. In libguestfs ≤ 1.8 these were sent unconditionally to &quot;stderr&quot;.</p>
<p>Events associated with log messages are: &quot;GUESTFS_EVENT_LIBRARY&quot;, &quot;GUESTFS_EVENT_APPLIANCE&quot;, &quot;GUESTFS_EVENT_WARNING&quot; and &quot;GUESTFS_EVENT_TRACE&quot;. (Note that error messages are not events; you must capture error messages separately).</p>
<p>Programs have to set up a callback to capture the classes of events of interest:</p>

<pre> int eh =
   guestfs_set_event_callback
     (g, message_callback,
      GUESTFS_EVENT_LIBRARY | GUESTFS_EVENT_APPLIANCE |
      GUESTFS_EVENT_WARNING | GUESTFS_EVENT_TRACE,
      0, NULL) == -1)
 if (eh == -1) {
   // handle error in the usual way
 }
</pre>
<p>The callback can then direct messages to the appropriate place. In this example, messages are directed to syslog:</p>

<pre> static void
 message_callback (
         guestfs_h *g,
         void *opaque,
         uint64_t event,
         int event_handle,
         int flags,
         const char *buf, size_t buf_len,
         const uint64_t *array, size_t array_len)
 {
   const int priority = LOG_USER|LOG_INFO;
   if (buf_len &gt; 0)
     syslog (priority, &quot;event 0x%lx: %s&quot;, event, buf);
 }
</pre> <h3>LIBVIRT AUTHENTICATION</h3>
<p>Some libguestfs API calls can open libvirt connections. Currently the only ones are &quot;guestfs_add_domain&quot;; and &quot;guestfs_launch&quot; if the libvirt backend has been selected. Libvirt connections may require authentication, for example if they need to access a remote server or to access root services from non-root. Libvirt authentication happens via a callback mechanism, see http://libvirt.org/guide/html/Application_Development_Guide-Connections.html</p>
<p>You may provide libvirt authentication data by registering a callback for events of type &quot;GUESTFS_EVENT_LIBVIRT_AUTH&quot;.</p>
<p>If no such event is registered, then libguestfs uses a libvirt function that provides command-line prompts (&quot;virConnectAuthPtrDefault&quot;). This is only suitable for command-line libguestfs programs.</p>
<p>To provide authentication, first call &quot;guestfs_set_libvirt_supported_credentials&quot; with the list of credentials your program knows how to provide. Second, register a callback for the &quot;GUESTFS_EVENT_LIBVIRT_AUTH&quot; event. The event handler will be called when libvirt is requesting authentication information.</p>
<p>In the event handler, call &quot;guestfs_get_libvirt_requested_credentials&quot; to get a list of the credentials that libvirt is asking for. You then need to ask (eg. the user) for each credential, and call &quot;guestfs_set_libvirt_requested_credential&quot; with the answer. Note that for each credential, additional information may be available via the calls &quot;guestfs_get_libvirt_requested_credential_prompt&quot;, &quot;guestfs_get_libvirt_requested_credential_challenge&quot; or &quot;guestfs_get_libvirt_requested_credential_defresult&quot;.</p>
<p>The example program below should make this clearer.</p>
<p>There is also a more substantial working example program supplied with the libguestfs sources, called <i>libvirt-auth.c</i>.</p>

<pre> main ()
 {
   guestfs_h *g;
   char *creds[] = { &quot;authname&quot;, &quot;passphrase&quot;, NULL };
   int r, eh;
 
   g = guestfs_create ();
   if (!g) exit (EXIT_FAILURE);
 
   /* Tell libvirt what credentials the program supports. */
   r = guestfs_set_libvirt_supported_credentials (g, creds);
   if (r == -1)
     exit (EXIT_FAILURE);
 
   /* Set up the event handler. */
   eh = guestfs_set_event_callback (
       g, do_auth,
       GUESTFS_EVENT_LIBVIRT_AUTH, 0, NULL);
   if (eh == -1)
     exit (EXIT_FAILURE);
 
   /* An example of a call that may ask for credentials. */
   r = guestfs_add_domain (
       g, &quot;dom&quot;,
       GUESTFS_ADD_DOMAIN_LIBVIRTURI, &quot;qemu:///system&quot;,
       -1);
   if (r == -1)
     exit (EXIT_FAILURE);
 
   exit (EXIT_SUCCESS);
 }
 
 static void
 do_auth (guestfs_h *g,
          void *opaque,
          uint64_t event,
          int event_handle,
          int flags,
          const char *buf, size_t buf_len,
          const uint64_t *array, size_t array_len)
 {
   char **creds;
   size_t i;
   char *prompt;
   char *reply;
   size_t replylen;
   int r;
 
   // buf will be the libvirt URI.  buf_len may be ignored.
   printf (&quot;Authentication required for libvirt conn '%s'\n&quot;,
           buf);
 
   // Ask libguestfs what credentials libvirt is demanding.
   creds = guestfs_get_libvirt_requested_credentials (g);
   if (creds == NULL)
     exit (EXIT_FAILURE);
 
   // Now ask the user for answers.
   for (i = 0; creds[i] != NULL; ++i)
   {
     if (strcmp (creds[i], &quot;authname&quot;) == 0 ||
         strcmp (creds[i], &quot;passphrase&quot;) == 0)
     {
       prompt =
         guestfs_get_libvirt_requested_credential_prompt (g, i);
       if (prompt &amp;&amp; strcmp (prompt, &quot;&quot;) != 0)
         printf (&quot;%s: &quot;, prompt);
       free (prompt);
 
       // Some code here to ask for the credential.
       // ...
       // Put the reply in 'reply', length 'replylen' (bytes).
 
      r = guestfs_set_libvirt_requested_credential (g, i,
          reply, replylen);
      if (r == -1)
        exit (EXIT_FAILURE);
     }
 
     free (creds[i]);
   }
 
   free (creds);
 }
</pre> <h2>CANCELLING LONG TRANSFERS</h2>
<p>Some operations can be cancelled by the caller while they are in progress. Currently only operations that involve uploading or downloading data can be cancelled (technically: operations that have &quot;FileIn&quot; or &quot;FileOut&quot; parameters in the generator).</p>
<p>To cancel the transfer, call &quot;guestfs_user_cancel&quot;. For more information, read the description of &quot;guestfs_user_cancel&quot;.</p> <h2>PRIVATE DATA AREA</h2>
<p>You can attach named pieces of private data to the libguestfs handle, fetch them by name, and walk over them, for the lifetime of the handle. This is called the private data area and is only available from the C API.</p>
<p>To attach a named piece of data, use the following call:</p>

<pre> void guestfs_set_private (guestfs_h *g, const char *key, void *data);
</pre>
<p>&quot;key&quot; is the name to associate with this data, and &quot;data&quot; is an arbitrary pointer (which can be &quot;NULL&quot;). Any previous item with the same key is overwritten.</p>
<p>You can use any &quot;key&quot; string you want, but avoid keys beginning with an underscore character (libguestfs uses those for its own internal purposes, such as implementing language bindings). It is recommended that you prefix the key with some unique string to avoid collisions with other users.</p>
<p>To retrieve the pointer, use:</p>

<pre> void *guestfs_get_private (guestfs_h *g, const char *key);
</pre>
<p>This function returns &quot;NULL&quot; if either no data is found associated with &quot;key&quot;, or if the user previously set the &quot;key&quot;’s &quot;data&quot; pointer to &quot;NULL&quot;.</p>
<p>Libguestfs does not try to look at or interpret the &quot;data&quot; pointer in any way. As far as libguestfs is concerned, it need not be a valid pointer at all. In particular, libguestfs does <i>not</i> try to free the data when the handle is closed. If the data must be freed, then the caller must either free it before calling &quot;guestfs_close&quot; or must set up a close callback to do it (see &quot;GUESTFS_EVENT_CLOSE&quot;).</p>
<p>To walk over all entries, use these two functions:</p>

<pre> void *guestfs_first_private (guestfs_h *g, const char **key_rtn);
 void *guestfs_next_private (guestfs_h *g, const char **key_rtn);
</pre>
<p>&quot;guestfs_first_private&quot; returns the first key, pointer pair (&quot;first&quot; does not have any particular meaning -- keys are not returned in any defined order). A pointer to the key is returned in *key_rtn and the corresponding data pointer is returned from the function. &quot;NULL&quot; is returned if there are no keys stored in the handle.</p>
<p>&quot;guestfs_next_private&quot; returns the next key, pointer pair. The return value of this function is &quot;NULL&quot; if there are no further entries to return.</p>
<p>Notes about walking over entries:</p>
<ul> <li>You must not call &quot;guestfs_set_private&quot; while walking over the entries.</li> <li>The handle maintains an internal iterator which is reset when you call &quot;guestfs_first_private&quot;. This internal iterator is invalidated when you call &quot;guestfs_set_private&quot;.</li> <li>If you have set the data pointer associated with a key to &quot;NULL&quot;, ie:  <pre> guestfs_set_private (g, key, NULL);
    </pre> <p>then that &quot;key&quot; is not returned when walking.</p> </li> <li>*key_rtn is only valid until the next call to &quot;guestfs_first_private&quot;, &quot;guestfs_next_private&quot; or &quot;guestfs_set_private&quot;.</li>
</ul>
<p>The following example code shows how to print all keys and data pointers that are associated with the handle &quot;g&quot;:</p>

<pre> const char *key;
 void *data = guestfs_first_private (g, &amp;key);
 while (data != NULL)
   {
     printf (&quot;key = %s, data = %p\n&quot;, key, data);
     data = guestfs_next_private (g, &amp;key);
   }
</pre>
<p>More commonly you are only interested in keys that begin with an application-specific prefix &quot;foo_&quot;. Modify the loop like so:</p>

<pre> const char *key;
 void *data = guestfs_first_private (g, &amp;key);
 while (data != NULL)
   {
     if (strncmp (key, &quot;foo_&quot;, strlen (&quot;foo_&quot;)) == 0)
       printf (&quot;key = %s, data = %p\n&quot;, key, data);
     data = guestfs_next_private (g, &amp;key);
   }
</pre>
<p>If you need to modify keys while walking, then you have to jump back to the beginning of the loop. For example, to delete all keys prefixed with &quot;foo_&quot;:</p>

<pre>  const char *key;
  void *data;
 again:
  data = guestfs_first_private (g, &amp;key);
  while (data != NULL)
    {
      if (strncmp (key, &quot;foo_&quot;, strlen (&quot;foo_&quot;)) == 0)
        {
          guestfs_set_private (g, key, NULL);
          /* note that 'key' pointer is now invalid, and so is
             the internal iterator */
          goto again;
        }
      data = guestfs_next_private (g, &amp;key);
    }
</pre>
<p>Note that the above loop is guaranteed to terminate because the keys are being deleted, but other manipulations of keys within the loop might not terminate unless you also maintain an indication of which keys have been visited.</p> <h2>LIBGUESTFS VERSION NUMBERS</h2>
<p>Since April 2010, libguestfs has started to make separate development and stable releases, along with corresponding branches in our git repository. These separate releases can be identified by version number:</p>

<pre>                 even numbers for stable: 1.2.x, 1.4.x, ...
       .-------- odd numbers for development: 1.3.x, 1.5.x, ...
       |
       v
 1  .  3  .  5
 ^           ^
 |           |
 |           `-------- sub-version
 |
 `------ always '1' because we don't change the ABI
</pre>
<p>Thus &quot;1.3.5&quot; is the 5th update to the development branch &quot;1.3&quot;.</p>
<p>As time passes we cherry pick fixes from the development branch and backport those into the stable branch, the effect being that the stable branch should get more stable and less buggy over time. So the stable releases are ideal for people who don't need new features but would just like the software to work.</p>
<p>Our criteria for backporting changes are:</p>
<ul> <li>Documentation changes which don’t affect any code are backported unless the documentation refers to a future feature which is not in stable.</li> <li>Bug fixes which are not controversial, fix obvious problems, and have been well tested are backported.</li> <li>Simple rearrangements of code which shouldn't affect how it works get backported. This is so that the code in the two branches doesn't get too far out of step, allowing us to backport future fixes more easily.</li> <li>We <i>don’t</i> backport new features, new APIs, new tools etc, except in one exceptional case: the new feature is required in order to implement an important bug fix.</li>
</ul>
<p>A new stable branch starts when we think the new features in development are substantial and compelling enough over the current stable branch to warrant it. When that happens we create new stable and development versions 1.N.0 and 1.(N+1).0 [N is even]. The new dot-oh release won't necessarily be so stable at this point, but by backporting fixes from development, that branch will stabilize over time.</p> <h2>LIMITS</h2> <h3>PROTOCOL LIMITS</h3>
<p>Internally libguestfs uses a message-based protocol to pass API calls and their responses to and from a small &quot;appliance&quot; (see <b><a href="/docs/linux/man/1-guestfs-internals/">guestfs-internals</a></b>(1) for plenty more detail about this). The maximum message size used by the protocol is slightly less than 4 MB. For some API calls you may need to be aware of this limit. The API calls which may be affected are individually documented, with a link back to this section of the documentation.</p>
<p>In libguestfs &lt; 1.19.32, several calls had to encode either their entire argument list or their entire return value (or sometimes both) in a single protocol message, and this gave them an arbitrary limitation on how much data they could handle. For example, &quot;guestfs_cat&quot; could only download a file if it was less than around 4 MB in size. In later versions of libguestfs, some of these limits have been removed. The APIs which were previously limited but are now unlimited (except perhaps by available memory) are listed below. To find out if a specific API is subject to protocol limits, check for the warning in the API documentation which links to this section, and remember to check the version of the documentation that matches the version of libguestfs you are using.</p>
<p>&quot;guestfs_cat&quot;, &quot;guestfs_find&quot;, &quot;guestfs_read_file&quot;, &quot;guestfs_read_lines&quot;, &quot;guestfs_write&quot;, &quot;guestfs_write_append&quot;, &quot;guestfs_lstatlist&quot;, &quot;guestfs_lxattrlist&quot;, &quot;guestfs_readlinklist&quot;, &quot;guestfs_ls&quot;.</p>
<p>See also &quot;UPLOADING&quot; and &quot;DOWNLOADING&quot; for further information about copying large amounts of data into or out of a filesystem.</p> <h3>MAXIMUM NUMBER OF DISKS</h3>
<p>In libguestfs ≥ 1.19.7, you can query the maximum number of disks that may be added by calling &quot;guestfs_max_disks&quot;. In earlier versions of libguestfs (ie. where this call is not available) you should assume the maximum is 25.</p>
<p>The rest of this section covers implementation details, which could change in future.</p>
<p>When using virtio-scsi disks (the default if available in qemu) the current limit is <b>255</b> disks. When using virtio-blk (the old default) the limit is around <b>27</b> disks, but may vary according to implementation details and whether the network is enabled.</p>
<p>Virtio-scsi as used by libguestfs is configured to use one target per disk, and 256 targets are available.</p>
<p>Virtio-blk consumes 1 virtual PCI slot per disk, and PCI is limited to 31 slots, but some of these are used for other purposes.</p>
<p>One virtual disk is used by libguestfs internally.</p>
<p>Before libguestfs 1.19.7, disk names had to be a single character (eg. <i>/dev/sda</i> through <i>/dev/sdz</i>), and since one disk is reserved, that meant the limit was 25. This has been fixed in more recent versions.</p> <h3>MAXIMUM NUMBER OF PARTITIONS PER DISK</h3>
<p>Virtio limits the maximum number of partitions per disk to <b>15</b>.</p>
<p>This is because it reserves 4 bits for the minor device number (thus <i>/dev/vda</i>, and <i>/dev/vda1</i> through <i>/dev/vda15</i>).</p>
<p>If you attach a disk with more than 15 partitions, the extra partitions are ignored by libguestfs.</p> <h3>MAXIMUM SIZE OF A DISK</h3>
<p>Probably the limit is between 2**63-1 and 2**64-1 bytes.</p>
<p>We have tested block devices up to 1 exabyte (2**60 or 1,152,921,504,606,846,976 bytes) using sparse files backed by an XFS host filesystem.</p>
<p>Although libguestfs probably does not impose any limit, the underlying host storage will. If you store disk images on a host ext4 filesystem, then the maximum size will be limited by the maximum ext4 file size (currently 16 TB). If you store disk images as host logical volumes then you are limited by the maximum size of an LV.</p>
<p>For the hugest disk image files, we recommend using XFS on the host for storage.</p> <h3>MAXIMUM SIZE OF A PARTITION</h3>
<p>The MBR (ie. classic MS-DOS) partitioning scheme uses 32 bit sector numbers. Assuming a 512 byte sector size, this means that MBR cannot address a partition located beyond 2 TB on the disk.</p>
<p>It is recommended that you use GPT partitions on disks which are larger than this size. GPT uses 64 bit sector numbers and so can address partitions which are theoretically larger than the largest disk we could support.</p> <h3>MAXIMUM SIZE OF A FILESYSTEM, FILES, DIRECTORIES</h3>
<p>This depends on the filesystem type. libguestfs itself does not impose any known limit. Consult Wikipedia or the filesystem documentation to find out what these limits are.</p> <h3>MAXIMUM UPLOAD AND DOWNLOAD</h3>
<p>The API functions &quot;guestfs_upload&quot;, &quot;guestfs_download&quot;, &quot;guestfs_tar_in&quot;, &quot;guestfs_tar_out&quot; and the like allow unlimited sized uploads and downloads.</p> <h3>INSPECTION LIMITS</h3>
<p>The inspection code has several arbitrary limits on things like the size of Windows Registry hive it will read, and the length of product name. These are intended to stop a malicious guest from consuming arbitrary amounts of memory and disk space on the host, and should not be reached in practice. See the source code for more information.</p> <h2>ADVANCED MACHINE READABLE OUTPUT</h2>
<p>Some of the tools support a <i>--machine-readable</i> option, which is generally used to make the output more machine friendly, for easier parsing for example. By default, this output goes to stdout.</p>
<p>When using the <i>--machine-readable</i> option, the progress, information, warning, and error messages are also printed in JSON format for easier log tracking. Thus, it is highly recommended to redirect the machine-readable output to a different stream. The format of these JSON messages is like the following (actually printed within a single line, below it is indented for readability):</p>

<pre> {
   &quot;message&quot;: &quot;Finishing off&quot;,
   &quot;timestamp&quot;: &quot;2019-03-22T14:46:49.067294446+01:00&quot;,
   &quot;type&quot;: &quot;message&quot;
 }
</pre>
<p>&quot;type&quot; can be: &quot;message&quot; for progress messages, &quot;info&quot; for information messages, &quot;warning&quot; for warning messages, and &quot;error&quot; for error message. &quot;timestamp&quot; is the RFC 3339 timestamp of the message.</p>
<p>In addition to that, a subset of these tools support an extra string passed to the <i>--machine-readable</i> option: this string specifies where the machine-readable output will go.</p>
<p>The possible values are:</p>
<dl> 
<dt><b>fd:</b><i>fd</i></dt> 
<dd>The output goes to the specified <i>fd</i>, which is a file descriptor already opened for writing.</dd> 
<dt><b>file:</b><i>filename</i></dt> 
<dd>The output goes to the specified <i>filename</i>.</dd> 
<dt><b>stream:stdout</b></dt> 
<dd>The output goes to stdout. This is basically the same as the default behaviour of <i>--machine-readable</i> with no parameter, although stdout as output is specified explicitly.</dd> 
<dt><b>stream:stderr</b></dt> 
<dd>The output goes to stderr.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>LIBGUESTFS_APPEND</dt> 
<dd>Pass additional options to the guest kernel.</dd> 
<dt>LIBGUESTFS_ATTACH_METHOD</dt> 
<dd>This is the old way to set &quot;LIBGUESTFS_BACKEND&quot;.</dd> 
<dt>LIBGUESTFS_BACKEND</dt> 
<dd>Choose the default way to create the appliance. See &quot;guestfs_set_backend&quot; and &quot;BACKEND&quot;.</dd> 
<dt>LIBGUESTFS_BACKEND_SETTINGS</dt> 
<dd>A colon-separated list of backend-specific settings. See &quot;BACKEND&quot;, &quot;BACKEND SETTINGS&quot;.</dd> 
<dt>LIBGUESTFS_CACHEDIR</dt> 
<dd>The location where libguestfs will cache its appliance, when using a supermin appliance. The appliance is cached and shared between all handles which have the same effective user ID. <p>If &quot;LIBGUESTFS_CACHEDIR&quot; is not set, then &quot;TMPDIR&quot; is used. If &quot;TMPDIR&quot; is not set, then <i>/var/tmp</i> is used.</p> <p>See also &quot;LIBGUESTFS_TMPDIR&quot;, &quot;guestfs_set_cachedir&quot;.</p> </dd> 
<dt>LIBGUESTFS_DEBUG</dt> 
<dd>Set &quot;LIBGUESTFS_DEBUG=1&quot; to enable verbose messages. This has the same effect as calling &quot;guestfs_set_verbose (g, 1)&quot;.</dd> 
<dt>LIBGUESTFS_HV</dt> 
<dd>Set the default hypervisor (usually qemu) binary that libguestfs uses. If not set, then the qemu which was found at compile time by the configure script is used. <p>See also &quot;QEMU WRAPPERS&quot; above.</p> </dd> 
<dt>LIBGUESTFS_MEMSIZE</dt> 
<dd>Set the memory allocated to the qemu process, in megabytes. For example:  <pre> LIBGUESTFS_MEMSIZE=700
    </pre> </dd> 
<dt>LIBGUESTFS_PATH</dt> 
<dd>Set the path that libguestfs uses to search for a supermin appliance. See the discussion of paths in section &quot;PATH&quot; above.</dd> 
<dt>LIBGUESTFS_QEMU</dt> 
<dd>This is the old way to set &quot;LIBGUESTFS_HV&quot;.</dd> 
<dt>LIBGUESTFS_TMPDIR</dt> 
<dd>The location where libguestfs will store temporary files used by each handle. <p>If &quot;LIBGUESTFS_TMPDIR&quot; is not set, then &quot;TMPDIR&quot; is used. If &quot;TMPDIR&quot; is not set, then <i>/tmp</i> is used.</p> <p>See also &quot;LIBGUESTFS_CACHEDIR&quot;, &quot;guestfs_set_tmpdir&quot;.</p> </dd> 
<dt>LIBGUESTFS_TRACE</dt> 
<dd>Set &quot;LIBGUESTFS_TRACE=1&quot; to enable command traces. This has the same effect as calling &quot;guestfs_set_trace (g, 1)&quot;.</dd> 
<dt>PATH</dt> 
<dd>Libguestfs may run some external programs, and relies on $PATH being set to a reasonable value. If using the libvirt backend, libvirt will not work at all unless $PATH contains the path of qemu/KVM. Note that PHP by default removes $PATH from the environment which tends to break everything.</dd> 
<dt>SUPERMIN_KERNEL</dt> 
 
<dt>SUPERMIN_KERNEL_VERSION</dt> 
 
<dt>SUPERMIN_MODULES</dt> 
<dd>These three environment variables allow the kernel that libguestfs uses in the appliance to be selected. If $SUPERMIN_KERNEL is not set, then the most recent host kernel is chosen. For more information about kernel selection, see <b><a href="/docs/linux/man/1-supermin/">supermin</a></b>(1).</dd> 
<dt>TMPDIR</dt> 
<dd>See &quot;LIBGUESTFS_CACHEDIR&quot;, &quot;LIBGUESTFS_TMPDIR&quot;.</dd> 
<dt>XDG_RUNTIME_DIR</dt> 
<dd>This directory represents a user-specific directory for storing non-essential runtime files. <p>If it is set, then is used to store temporary sockets and PID files. Otherwise, <i>/tmp</i> is used.</p> <p>See also &quot;guestfs_get_sockdir&quot;, http://www.freedesktop.org/wiki/Specifications/basedir-spec/.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Examples written in C: <b>guestfs-examples</b>(3).</p>
<p>Language bindings: <b>guestfs-erlang</b>(3), <b>guestfs-golang</b>(3), <b>guestfs-java</b>(3), <b><a href="/docs/linux/man/3-guestfs-lua/">guestfs-lua</a></b>(3), <b><a href="/docs/linux/man/3-guestfs-ocaml/">guestfs-ocaml</a></b>(3), <b><a href="/docs/linux/man/3-guestfs-perl/">guestfs-perl</a></b>(3), <b><a href="/docs/linux/man/3-guestfs-python/">guestfs-python</a></b>(3), <b>guestfs-ruby</b>(3).</p>
<p>Tools: <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-guestmount/">guestmount</a></b>(1), <b><a href="/docs/linux/man/1-virt-alignment-scan/">virt-alignment-scan</a></b>(1), <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1), <b><a href="/docs/linux/man/1-virt-builder-repository/">virt-builder-repository</a></b>(1), <b><a href="/docs/linux/man/1-virt-cat/">virt-cat</a></b>(1), <b><a href="/docs/linux/man/1-virt-copy-in/">virt-copy-in</a></b>(1), <b><a href="/docs/linux/man/1-virt-copy-out/">virt-copy-out</a></b>(1), <b><a href="/docs/linux/man/1-virt-customize/">virt-customize</a></b>(1), <b><a href="/docs/linux/man/1-virt-df/">virt-df</a></b>(1), <b><a href="/docs/linux/man/1-virt-diff/">virt-diff</a></b>(1), <b><a href="/docs/linux/man/1-virt-edit/">virt-edit</a></b>(1), <b><a href="/docs/linux/man/1-virt-filesystems/">virt-filesystems</a></b>(1), <b><a href="/docs/linux/man/1-virt-format/">virt-format</a></b>(1), <b><a href="/docs/linux/man/1-virt-inspector/">virt-inspector</a></b>(1), <b><a href="/docs/linux/man/1-virt-list-filesystems/">virt-list-filesystems</a></b>(1), <b><a href="/docs/linux/man/1-virt-list-partitions/">virt-list-partitions</a></b>(1), <b><a href="/docs/linux/man/1-virt-log/">virt-log</a></b>(1), <b><a href="/docs/linux/man/1-virt-ls/">virt-ls</a></b>(1), <b><a href="/docs/linux/man/1-virt-make-fs/">virt-make-fs</a></b>(1), <b><a href="/docs/linux/man/1-virt-p2v/">virt-p2v</a></b>(1), <b><a href="/docs/linux/man/1-virt-rescue/">virt-rescue</a></b>(1), <b><a href="/docs/linux/man/1-virt-resize/">virt-resize</a></b>(1), <b><a href="/docs/linux/man/1-virt-sparsify/">virt-sparsify</a></b>(1), <b><a href="/docs/linux/man/1-virt-sysprep/">virt-sysprep</a></b>(1), <b><a href="/docs/linux/man/1-virt-tail/">virt-tail</a></b>(1), <b><a href="/docs/linux/man/1-virt-tar/">virt-tar</a></b>(1), <b><a href="/docs/linux/man/1-virt-tar-in/">virt-tar-in</a></b>(1), <b><a href="/docs/linux/man/1-virt-tar-out/">virt-tar-out</a></b>(1), <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1), <b><a href="/docs/linux/man/1-virt-win-reg/">virt-win-reg</a></b>(1).</p>
<p>Other libguestfs topics: <b><a href="/docs/linux/man/1-guestfs-building/">guestfs-building</a></b>(1), <b><a href="/docs/linux/man/1-guestfs-faq/">guestfs-faq</a></b>(1), <b><a href="/docs/linux/man/1-guestfs-hacking/">guestfs-hacking</a></b>(1), <b><a href="/docs/linux/man/1-guestfs-internals/">guestfs-internals</a></b>(1), <b><a href="/docs/linux/man/1-guestfs-performance/">guestfs-performance</a></b>(1), <b><a href="/docs/linux/man/1-guestfs-release-notes/">guestfs-release-notes</a></b>(1), <b><a href="/docs/linux/man/1-guestfs-security/">guestfs-security</a></b>(1), <b><a href="/docs/linux/man/1-guestfs-testing/">guestfs-testing</a></b>(1), <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1), <b><a href="/docs/linux/man/1-libguestfs-make-fixed-appliance/">libguestfs-make-fixed-appliance</a></b>(1).</p>
<p>Related manual pages: <b><a href="/docs/linux/man/1-supermin/">supermin</a></b>(1), <b><a href="/docs/linux/man/1-qemu/">qemu</a></b>(1), <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3), <b><a href="/docs/linux/man/1-stap/">stap</a></b>(1), <b><a href="/docs/linux/man/3-sd-journal/">sd-journal</a></b>(3).</p>
<p>Website: http://libguestfs.org/</p>
<p>Tools with a similar purpose: <b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8), <b><a href="/docs/linux/man/8-parted/">parted</a></b>(8), <b><a href="/docs/linux/man/8-kpartx/">kpartx</a></b>(8), <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8), <b><a href="/docs/linux/man/1-disktype/">disktype</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones (&quot;rjones at redhat dot com&quot;)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
