---
title: "live-boot(7)"
name: "live-boot"
section: "7"
letter: "l"
url: "/docs/linux/man/7-live-boot/"
description: "live-boot – System Boot Components"
---

<p><b>live-boot</b> - System Boot Components</p>
 <h2>DESCRIPTION</h2>
<p><b>live-boot</b> contains the components that configure a live system during the boot process (early userspace).</p>
<p>live-boot is a hook for the initramfs-tools, used to generate a initramfs capable to boot live systems, such as those created by <i>live-helper</i>(7). This includes the Live systems ISOs, netboot tarballs, and usb stick images.</p>
<p>At boot time it will look for a (read-only) medium containing a &quot;/live&quot; directory where a root filesystems (often a compressed filesystem image like squashfs) is stored. If found, it will create a writable environment, using aufs, to boot the system from.</p>
 <h2>CONFIGURATION</h2>
<p><b>live-boot</b> can be configured through a boot parameter or a configuration file.</p>
<p>To configure the live-boot parameters used by default in a live image, see the --bootappend-live option in the <i>lb_config</i>(1) manual page.</p>
 <h3>Kernel Parameters</h3>
<p><b>live-boot</b> is only activated if 'boot=live' was used as a kernel parameter.</p>
<p>In addition, there are some more boot parameters to influence the behaviour, see below.</p>
 <h3>Configuration Files</h3>
<p><b>live-boot</b> can be configured (but not activated) through configuration files. Those files can be placed either in the root filesystem itself (/etc/live/boot.conf, /etc/live/boot/*), or on the live media (live/boot.conf, live/boot/*). These environment variables can only be set in the configuration files:</p>

<dl> 
<dt><b>DISABLE_CDROM</b>=[<i>true</i>|<i>false</i>]</dt> 
<dd>Disable support for booting from CD-ROMs. If set to '<i>true</i>' mkinitramfs will build an initramfs without the kernel modules for reading CD-ROMs.  </dd> 
<dt><b>DISABLE_DM_VERITY</b>=[<i>true</i>|<i>false</i>]</dt> 
<dd>Disable support for dm-verity. If set to true <i>true</i>' mkinitramfs will build an initramfs without the kernel module dm-verity and some other dm modules. Also the default mount binary is used instead of the util-linux one.  </dd> 
<dt><b>DISABLE_FAT</b>=[<i>true</i>|<i>false</i>]</dt> 
<dd>Disable support for booting from FAT file systems. If set to '<i>true</i>' mkinitramfs will build an initramfs without the kernel module vfat and some nls_* modules.  </dd> 
<dt><b>DISABLE_EXFAT</b>=[<i>true</i>|<i>false</i>]</dt> 
<dd>Disable support for booting from exFAT file systems. If set to '<i>true</i>' mkinitramfs will build an initramfs without the kernel module exfat.  </dd> 
<dt><b>DISABLE_FUSE</b>=[<i>true</i>|<i>false</i>]</dt> 
<dd>Disable support for booting from FUSE-based file systems. If set to '<i>true</i>' mkinitramfs will build an initramfs without the kernel module fuse and file systems that depend on it (like curlftpfs and httpfs2).  </dd> 
<dt><b>DISABLE_NTFS</b>=[<i>true</i>|<i>false</i>]</dt> 
<dd>Disable support for booting from NTFS file systems. If set to '<i>true</i>' mkinitramfs will build an initramfs without the kernel module ntfs.  </dd> 
<dt><b>DISABLE_USB</b>=[<i>true</i>|<i>false</i>]</dt> 
<dd>Disable support for booting from USB devices. If set to '<i>true</i>' mkinitramfs will build an initramfs without the kernel module sd_mod.  </dd> 
<dt><b>MINIMAL</b>=[<i>true</i>|<i>false</i>]</dt> 
<dd>Build a minimal initramfs. If set to '<i>true</i>' mkinitramfs will build an initramfs without some udev scripts and without rsync.  </dd> 
<dt><b>PERSISTENCE_FSCK</b>=[<i>true</i>|<i>false</i>]</dt> 
<dd>Run fsck on persistence filesystem on boot. Will attempt to repair errors. The execution log will be saved in /var/log/live/fsck.log.  </dd> 
<dt><b>FSCKFIX</b>=[<i>true</i>|<i>false</i>]</dt> 
<dd>If PERSISTENCE_FSCK or forcefsck are set, will pass -y to fsck to stop it from asking questions interactively and assume yes to all queries.  </dd>
</dl> <h2>OPTIONS</h2>
<p><b>live-boot</b> currently features the following parameters.</p>
<dl> 
<dt><b>access</b>=<i>ACCESS</i></dt> 
<dd>Set the accessibility level for physically or visually impaired users. ACCESS must be one of v1, v2, v3, m1, or m2. v1=lesser visual impairment, v2=moderate visual impairment, v3=blindness, m1=minor motor difficulties, m2=moderate motor difficulties.</dd> 
<dt><b>console</b>=<i>TTY,SPEED</i></dt> 
<dd>Set the default console to be used with the &quot;live-getty&quot; option. Example: &quot;console=ttyS0,115200&quot;</dd> 
<dt><b>debug</b></dt> 
<dd>Makes initramfs boot process more verbose. <br/> Use: debug=1 <br/> Without setting debug to a value the messages may not be shown.</dd> 
<dt><b>fetch</b>=<i>URL</i></dt> 
 
<dt><b>httpfs</b>=<i>URL</i></dt> 
<dd>Another form of netboot by downloading a squashfs image from a given URL. The fetch method copies the image to RAM and the httpfs method uses FUSE and httpfs2 to mount the image in place. Copying to RAM requires more memory and might take a long time for large images. However, it is more likely to work correctly because it does not require networking afterwards and the system operates faster once booted because it does not require to contact the server anymore. <br/> Due to current limitations in busybox's wget and DNS resolution, an URL can not contain a hostname but an IP address only. <br/> Not working: http://example.com/path/to/your_filesystem.squashfs <br/> Working: http://1.2.3.4/path/to/your_filesystem.squashfs <br/> Also note that therefore it's currently not possible to fetch an image from a name-based virtualhost of an httpd if it is sharing the IP address with the main httpd instance. <br/> You may also use the live ISO image in place of the squashfs image.</dd> 
<dt><b>iscsi</b>=<i>server-ip[,server-port];target-name</i></dt> 
<dd>Boot from an iSCSI target that has an ISO or disk live image as one of its LUNs. The specified target is searched for a LUN which looks like a live medium. If you use the <b>iscsitarget</b> software iSCSI target solution your ietd.conf might look like this: <br/> # The target-name you specify in the iscsi= parameter <br/> Target &lt;target-name&gt; <br/> Lun 0 Path=&lt;path-to-your-live-image.iso&gt;,Type=fileio,IOMode=ro <br/> # If you want to boot multiple machines you might want to look at tuning some parameters like <br/> # Wthreads or MaxConnections</dd> 
<dt><b>findiso</b>=<i>/PATH/TO/IMAGE</i><i></i></dt> 
<dd>Look for the specified ISO file on all disks where it usually looks for the .squashfs file (so you don't have to know the device name as in fromiso=....).</dd> 
<dt><b>forcefsck</b></dt> 
<dd>Run fsck on persistence filesystem on boot. Will attempt to repair errors. The execution log will be saved in /var/log/live/fsck.log.</dd> 
<dt><b>fromiso</b>=<i>/PATH/TO/IMAGE</i><i></i></dt> 
<dd>Use a filesystem from within an ISO image that's available on live-media. The first part of the argument should be the block device where the image is stored, followed by the path and filename (e.g. fromiso=/dev/sda1/live/image.iso). <br/> Alternatively, it can be used to boot from an ISO embedded into an initrd (e.g. fromiso=/live/image.iso).</dd> 
<dt><b>ignore_uuid</b></dt> 
<dd>Do not check that any UUID embedded in the initramfs matches the discovered medium. live-boot may be told to generate a UUID by setting LIVE_GENERATE_UUID=1 when building the initramfs.</dd> 
<dt><b>verify-checksums</b></dt> 
<dd>If specified, an MD5 sum is calculated on the live media during boot and compared to the value found in md5sum.txt found in the root directory of the live media.</dd> 
<dt><b>ip</b>=[<i>DEVICE</i>]:[<i>CLIENT_IP</i>]:[<i>NETMASK</i>]:[<i>GATEWAY_IP</i>]:[<i>NAMESERVER</i>] [,[<i>DEVICE</i>]:[<i>CLIENT_IP</i>]:[<i>NETMASK</i>]:[<i>GATEWAY_IP</i>]:[<i>NAMESERVER</i>]]</dt> 
<dd>Let you specify the name(s) and the options of the interface(s) that should be configured at boot time. Do not specify this if you want to use dhcp (default). It will be changed in a future release to mimic official kernel boot param specification (e.g. ip=10.0.0.1::10.0.0.254:255.255.255.0::eth0,:::::eth1:dhcp).</dd> 
<dt><b>ip</b>=[<i>frommedia</i>]</dt> 
<dd>If this variable is set, dhcp and static configuration are just skipped and the system will use the (must be) media-preconfigured /etc/network/interfaces instead.</dd> 
<dt>{<b>live-media</b>|<b>bootfrom</b>}=<i>DEVICE</i></dt> 
<dd>If you specify one of this two equivalent forms, live-boot will first try to find this device for the &quot;/live&quot; directory where the read-only root filesystem should reside. If it did not find something usable, the normal scan for block devices is performed. <br/> Instead of specifying an actual device name, the keyword 'removable' can be used to limit the search of acceptable live media to removable type only. Note that if you want to further restrict the media to usb mass storage only, you can use the 'removable-usb' keyword.</dd> 
<dt><b>live-media-offset</b>=<i>BYTES</i></dt> 
<dd>This way you could tell live-boot that your image starts at offset BYTES in the above specified or autodiscovered device, this could be useful to hide the live system ISO or image inside another ISO or image, to create &quot;clean&quot; images.</dd> 
<dt><b>live-media-path</b>=<i>PATH</i></dt> 
<dd>Sets the path to the live filesystem on the medium. By default, it is set to '/live' and you should not change that unless you have customized your media accordingly.</dd> 
<dt><b>live-media-timeout</b>=<i>SECONDS</i><i></i></dt> 
<dd>Set the timeout in seconds for the device specified by &quot;live-media=&quot; to become ready before giving up.</dd> 
<dt><b>module</b>=<i>NAME</i></dt> 
<dd>Instead of using the default optional file &quot;filesystem.module&quot; (see below) another file could be specified without the extension &quot;.module&quot;; it should be placed on &quot;/live&quot; directory of the live medium.</dd> 
<dt><b>netboot</b>[=nfs|cifs]</dt> 
<dd>This tells live-boot to perform a network mount. The parameter &quot;nfsroot=&quot; (with optional &quot;nfsopts=&quot;), should specify where is the location of the root filesystem. With no args, will try cifs first, and if it fails nfs.</dd> 
<dt><b>nfsopts</b>=</dt> 
<dd>This lets you specify custom nfs options.</dd> 
<dt><b>nofastboot</b></dt> 
<dd>This parameter disables the default disabling of filesystem checks in /etc/fstab. If you have static filesystems on your harddisk and you want them to be checked at boot time, use this parameter, otherwise they are skipped.</dd> 
<dt><b>nopersistence</b></dt> 
<dd>disables the &quot;persistence&quot; feature, useful if the bootloader (like syslinux) has been installed with persistence enabled.</dd> 
<dt><b>noeject</b></dt> 
<dd>Do not prompt to eject the live medium.</dd> 
<dt><b>ramdisk-size</b></dt> 
<dd>This parameter defines a custom ramdisk size (it's the '-o size' option of tmpfs mount). By default, there is no ramdisk size set, so the default of mount applies (currently 50% of available RAM). Note that this option has currently no effect when booting with toram.</dd> 
<dt><b>overlay-size</b>=<i>SIZE</i></dt> 
<dd>The size of the tmpfs mount (used for the upperdir union root mount) in bytes, and rounded up to entire pages. This option accepts a suffix % to limit the instance to that percentage of your physical RAM or a suffix k, m or g for Ki, Mi, Gi (binary kilo (kibi), binary mega (mebi) and binary giga (gibi)). By default, 50% of available RAM will be used.</dd> 
<dt><b>swap=true</b></dt> 
<dd>This parameter enables usage of local swap partitions.</dd> 
<dt><b>persistence</b></dt> 
<dd>live-boot will probe devices for persistence media. These can be partitions (with the correct GPT name), filesystems (with the correct label) or image files (with the correct file name). Overlays are labeled/named &quot;persistence&quot; (see <i>persistence.conf</i>(5)). Overlay image files are named &quot;persistence&quot;.</dd> 
<dt><b>persistence-encryption</b>=<i>TYPE1</i>,<i>TYPE2</i> ... <i>TYPEn</i></dt> 
<dd>This option determines which types of encryption that are allowed to be used when probing devices for persistence media. If &quot;none&quot; is in the list, we allow unencrypted media; if &quot;luks&quot; is in the list, we allow LUKS-encrypted media and if &quot;lukslabel&quot; is in the list we check if the container contains the label &quot;persistence&quot; before trying to open it. Whenever a device containing encrypted media is probed the user will be prompted for the passphrase. The default value is &quot;none&quot;.</dd> 
<dt><b>persistence-media</b>={<i>removable</i>|<i>removable-usb</i>}</dt> 
<dd>If you specify the keyword 'removable', live-boot will try to find persistence partitions on removable media only. Note that if you want to further restrict the media to usb mass storage only, you can use the 'removable-usb' keyword.</dd> 
<dt><b>persistence-method</b>=<i>TYPE1</i>,<i>TYPE2</i> ... <i>TYPEn</i></dt> 
<dd>This option determines which types of persistence media we allow. If &quot;overlay&quot; is in the list, we consider overlays (i.e. &quot;live-rw&quot; and &quot;home-rw&quot;). The default is &quot;overlay&quot;.</dd> 
<dt><b>persistence-path</b>=<i>PATH</i></dt> 
<dd>live-boot will look for persistency files in the root directory of a partition, with this parameter, the path can be configured so that you can have multiple directories on the same partition to store persistency files.</dd> 
<dt><b>persistence-read-only</b></dt> 
<dd>Filesystem changes are not saved back to persistence media. In particular, overlays and netboot NFS mounts are mounted read-only.</dd> 
<dt><b>persistence-storage</b>=<i>TYPE1</i>,<i>TYPE2</i> ... <i>TYPEn</i></dt> 
<dd>This option determines which types of persistence storage to consider when probing for persistence media. If &quot;filesystem&quot; is in the list, filesystems with matching labels will be used; if &quot;file&quot; is in the list, all filesystems will be probed for archives and image files with matching filenames. The default is &quot;file,filesystem&quot;.</dd> 
<dt><b>persistence-label</b>=<i>LABEL1</i>,<i>LABEL2</i> ... <i>LABELn</i></dt> 
<dd>live-boot will use the names in this list (instead of &quot;persistence&quot;) when searching for persistent storage. Each LABEL can be a valid filename, partition label, or GPT name. The default is &quot;persistence&quot;.</dd> 
<dt><b>noeject</b></dt> 
<dd>This option causes live-boot to reboot without attempting to eject the media and without asking the user to remove the boot media.</dd> 
<dt><b>showmounts</b></dt> 
<dd>This parameter will make live-boot to show on &quot;/&quot; the ro filesystems (mostly compressed) on &quot;/lib/live&quot;. This is not enabled by default because could lead to problems by applications like &quot;mono&quot; which store binary paths on installation.</dd> 
<dt><b>silent</b></dt> 
<dd>If you boot with the normal quiet parameter, live-boot hides most messages of its own. When adding silent, it hides all.</dd> 
<dt><b>todisk</b>=<i>DEVICE</i></dt> 
<dd>Adding this parameter, live-boot will try to copy the entire read-only media to the specified device before mounting the root filesystem. It probably needs a lot of free space. Subsequent boots should then skip this step and just specify the &quot;live-media=DEVICE&quot; boot parameter with the same DEVICE used this time.</dd> 
<dt><b>toram</b></dt> 
<dd>Adding this parameter, live-boot will try to copy the whole read-only media to the computer's RAM before mounting the root filesystem. This could need a lot of ram, according to the space used by the read-only media.</dd> 
<dt><b>union</b>=overlay|aufs</dt> 
<dd>By default, live-boot uses overlay. With this parameter, you can switch to aufs.</dd> 
<dt><b>dm-verity-root-hash</b>=<i>IMAGE:ROOTHASH</i>,<i>IMAGE2:ROOTHASH2</i> ... <i>IMAGEn:ROOTHASHn</i></dt> 
<dd>Explicitly specify a dm-verity root hash for a <i>IMAGE</i>. Full path needs to be specified. Hashes for multiple images can be comma separated specified.</dd> 
<dt><b>dm-verity-enforce-roothash-signature</b></dt> 
<dd>Enforces that the root hash has to be checked against a signature.</dd> 
<dt><b>dm-verity-oncorruption</b>=ignore|panic|restart</dt> 
<dd>Sets the regarding action for the kernel if corruption occurs on a dm-verity device.  </dd>
</dl> <h2>dm-verity Support</h2>
<p>live-boot has support for dm-verity backed root file systems. Which allows for error detection (and correction) in the underlying image. <br/> If for an image a file ending with <i>.verity</i> in the same directory as the image is found live-boot attempts to mount that image with dm-vertiy support. For a given device with dm-vertiy support a root hash must be specified. Either in a file ending with <i>.roothash</i> or with the kernel command-line option <b>dm-verity-root-hash</b>. If a file ending with <i>.roothash.p7s</i> is found it is used for signature checking in dm-verity. If signature checking should be enforced the kernel command-line option <b>dm-verity-enforce-roothash-signature</b> must be set. <br/> Forward error detection gets enabled if a file ending with <i>.fec</i> and one with <i>.fec.roots</i> containing the number of roots are found.</p>
<dl> 
<dt>Example file structure:</dt> 
<dd>/live/filesystem.squashfs <br/> /live/filesystem.squashfs.verity <br/> /live/filesystem.squashfs.fec <br/> /live/filesystem.squashfs.fec.roots <br/> /live/filesystem.squashfs.roothash <br/> /live/filesystem.squashfs.roothash.p7s   </dd>
</dl> <h2>FILES (old)</h2>
<dl> 
<dt><b>/etc/live.conf</b></dt> 
<dd>Some variables can be configured via this config file (inside the live system).</dd> 
<dt><b>live/filesystem.module</b></dt> 
<dd>This optional file (inside the live media) contains a list of white-space or carriage-return-separated file names corresponding to disk images in the &quot;/live&quot; directory. If this file exists, only images listed here will be merged into the root aufs, and they will be loaded in the order listed here. The first entry in this file will be the &quot;lowest&quot; point in the aufs, and the last file in this list will be on the &quot;top&quot; of the aufs, directly below /overlay. Without this file, any images in the &quot;/live&quot; directory are loaded in alphanumeric order.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/live/boot.conf</b></dt> 
 
<dt><b>/etc/live/boot/*</b></dt> 
 
<dt><b>live/boot.conf</b></dt> 
 
<dt><b>live/boot/*</b></dt> 
 
<dt><b>persistence.conf</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p><i>persistence.conf</i>(5)</p>
<p><i>live-build</i>(7)</p>
<p><i>live-config</i>(7)</p>
<p><i>live-tools</i>(7)</p>
 <h2>HOMEPAGE</h2>
<p>More information about live-boot and the Debian Live project can be found on the homepage at &lt;<i>https://wiki.debian.org/DebianLive</i>&gt; and in the manual at &lt;<i>https://live-team.pages.debian.net/live-manual/</i>&gt;.</p>
 <h2>BUGS</h2>
<p>Bugs can be reported by submitting a bugreport for the live-boot package in the Bug Tracking System at &lt;<i>http://bugs.debian.org/</i>&gt; or by writing a mail to the Debian Live mailing list at &lt;<i>debian-live@lists.debian.org</i>&gt;.</p>
 <h2>AUTHOR</h2>
<p>live-boot was originally written by Daniel Baumann &lt;<i>mail@daniel-baumann.ch</i>&gt;. Since 2016 development has been continued by the Debian Live team.</p>
