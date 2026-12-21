---
title: "systemd-fstab-generator(8)"
name: "systemd-fstab-generator"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-fstab-generator/"
description: "systemd-fstab-generator – Unit generator for /etc/fstab"
---

<p>systemd-fstab-generator – Unit generator for /etc/fstab</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/systemd/system-generators/systemd-fstab-generator</code></pre><h2>DESCRIPTION</h2>
<p>systemd-fstab-generator is a generator that translates /etc/fstab (see <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5) for details) into native systemd units early at boot and when configuration of the system manager is reloaded. This will instantiate mount and swap units as necessary.</p>
<p>The <i>passno</i> field is treated like a simple boolean, and the ordering information is discarded. However, if the root file system is checked, it is checked before all the other file systems.</p>
<p>See <b>systemd.mount</b>(5) and <b>systemd.swap</b>(5) for more information about special /etc/fstab mount options this generator understands.</p>
<p>One special topic is handling of symbolic links. Historical init implementations supported symlinks in /etc/fstab. Because mount units will refuse mounts where the target is a symbolic link, this generator will resolve any symlinks as far as possible when processing /etc/fstab in order to enhance backwards compatibility. If a symlink target does not exist at the time that this generator runs, it is assumed that the symlink target is the final target of the mount.</p>
<p>systemd-fstab-generator implements <b>systemd.generator</b>(7).</p> <h2>KERNEL COMMAND LINE</h2>
<p>systemd-fstab-generator understands the following kernel command line parameters:</p>
<p><i>fstab=</i>, <i>rd.fstab=</i></p>
<p>Takes a boolean argument. Defaults to &quot;yes&quot;. If &quot;no&quot;, causes the generator to ignore any mounts or swap devices configured in /etc/fstab. <i>rd.fstab=</i> is honored only in the initrd, while <i>fstab=</i> is honored by both the main system and the initrd.</p><p>Added in version 186.</p> <p><i>root=</i></p>
<p>Configures the operating system's root filesystem to mount when running in the initrd. This accepts a device node path (usually /dev/disk/by-uuid/... or /dev/disk/by-label/... or similar), or the special values &quot;gpt-auto&quot;, &quot;gpt-auto-force&quot;, &quot;dissect&quot;, &quot;dissect-force&quot;, &quot;fstab&quot;, &quot;tmpfs&quot;, &quot;bind:...&quot;, and &quot;off&quot;.</p><p>Set to &quot;gpt-auto&quot;, &quot;gpt-auto-force&quot;, &quot;dissect&quot;, &quot;dissect-force&quot; to explicitly request automatic root file system discovery, implemented in <b><a href="/docs/linux/man/8-systemd-gpt-auto-generator/">systemd-gpt-auto-generator</a></b>(8).</p>
<p>Use &quot;fstab&quot; to explicitly request automatic root file system discovery via the initrd /etc/fstab rather than via kernel command line.</p>
<p>Use &quot;tmpfs&quot; in order to mount a <b>tmpfs</b>(5) file system as root file system of the OS. This is useful in combination with <i>mount.usr=</i> (see below) in order to combine a volatile root file system with a separate, immutable /usr/ file system. Also see <i>systemd.volatile=</i> below.</p>
<p>Use &quot;bind:...&quot; to bind mount another directory as operating system root filesystems (added in v258). Expects an absolute path name referencing an existing directory within the initrd's file hierarchy to boot into. Since the resulting root file system is supposed to behave like a regular OS root, the bind mount is established with the <b>dev</b>, <b>suid</b> and <b>exec</b> options (i.e. the <b>nodev</b>, <b>nosuid</b> and <b>noexec</b> flags that would otherwise be inherited from the file system the source directory resides on, such as /run/, are cleared), unless overridden via <i>rootflags=</i>.</p>
<p>Set to &quot;off&quot; to turn off mounting of a root file system.</p>
<p>Note that further <i>root=</i> values may be supported, implemented in additional packages.</p>
<p>Added in version 217.</p> <p><i>rootfstype=</i></p>
<p>Takes the root filesystem type that will be passed to the mount command. <i>rootfstype=</i> is honored by the initrd.</p><p>Added in version 217.</p> <p><i>rootflags=</i></p>
<p>Takes the root filesystem mount options to use. <i>rootflags=</i> is honored by the initrd.</p><p>Note that unlike most kernel command line options this setting does not override settings made in configuration files (specifically: the mount option string in /etc/fstab). See <b>systemd-remount-fs.service</b>(8).</p>
<p>Added in version 217.</p> <p><i>mount.usr=</i></p>
<p>Takes the /usr/ filesystem to be mounted by the initrd. If <i>mount.usrfstype=</i> or <i>mount.usrflags=</i> is set, then the mount configured via <i>mount.usr=</i> will default to the same value set in <i>root=</i>.</p><p>Set to &quot;dissect&quot; to explicitly request automatic /usr/ file system discovery, implemented in <b><a href="/docs/linux/man/8-systemd-gpt-auto-generator/">systemd-gpt-auto-generator</a></b>(8).</p>
<p>Set to &quot;off&quot; to turn off mounting of a separate /usr/ file system.</p>
<p><i>mount.usr=</i> is honored by the initrd.</p>
<p>Added in version 217.</p> <p><i>mount.usrfstype=</i></p>
<p>Takes the /usr/ filesystem type that will be passed to the mount command. If <i>mount.usr=</i> or <i>mount.usrflags=</i> is set, then <i>mount.usrfstype=</i> will default to the value set in <i>rootfstype=</i>.</p><p>Otherwise, this value will be read from the /usr/ entry in /etc/fstab on the root filesystem.</p>
<p><i>mount.usrfstype=</i> is honored by the initrd.</p>
<p>Added in version 217.</p> <p><i>mount.usrflags=</i></p>
<p>Takes the /usr/ filesystem mount options to use. If <i>mount.usr=</i> or <i>mount.usrfstype=</i> is set, then <i>mount.usrflags=</i> will default to the value set in <i>rootflags=</i>.</p><p>Otherwise, this value will be read from the /usr/ entry in /etc/fstab on the root filesystem.</p>
<p><i>mount.usrflags=</i> is honored by the initrd.</p>
<p>Added in version 217.</p> <p><i>roothash=</i>, <i>usrhash=</i></p>
<p>These options are primarily read by <b><a href="/docs/linux/man/8-systemd-veritysetup-generator/">systemd-veritysetup-generator</a></b>(8). When set this indicates that the root file system (or /usr/) shall be mounted from Verity volumes with the specified hashes. If these kernel command line options are set the root (or /usr/) file system is thus mounted from a device mapper volume /dev/mapper/root (or /dev/mapper/usr).</p><p>Added in version 251.</p> <p><i>systemd.volatile=</i></p>
<p>Controls whether the system shall boot up in volatile mode. Takes a boolean argument or the special values &quot;state&quot; and &quot;overlay&quot;.</p><p>If &quot;no&quot; (the default), this generator makes no changes to the mount tree and the system is booted up in normal mode.</p>
<p>If &quot;yes&quot; the generator ensures <b>systemd-volatile-root.service</b>(8) is run in the initrd. This service changes the mount table before transitioning to the host system, so that a volatile memory file system (&quot;tmpfs&quot;) is used as root directory, with only /usr/ mounted into it from the configured root file system, in read-only mode. This way the system operates in fully stateless mode, with all configuration and state reset at boot and lost at shutdown, as /etc/ and /var/ will be served from the (initially unpopulated) volatile memory file system.</p>
<p>If set to &quot;state&quot; the generator will leave the root directory mount point unaltered, however will mount a &quot;tmpfs&quot; file system to /var/. In this mode the normal system configuration (i.e. the contents of &quot;/etc/&quot;) is in effect (and may be modified during system runtime), however the system state (i.e. the contents of &quot;/var/&quot;) is reset at boot and lost at shutdown.</p>
<p>If this setting is set to &quot;overlay&quot; the root file system is set up as &quot;overlayfs&quot; mount combining the read-only root directory with a writable &quot;tmpfs&quot;, so that no modifications are made to disk, but the file system may be modified nonetheless with all changes being lost at reboot.</p>
<p>Note that in none of these modes the root directory, /etc/, /var/ or any other resources stored in the root file system are physically removed. It's thus safe to boot a system that is normally operated in non-volatile mode temporarily into volatile mode, without losing data.</p>
<p>Note that with the exception of &quot;overlay&quot; mode, enabling this setting will only work correctly on operating systems that can boot up with only /usr/ mounted, and are able to automatically populate /etc/, and also /var/ in case of &quot;systemd.volatile=yes&quot;.</p>
<p>Also see <i>root=tmpfs</i> above, for a method to combine a &quot;tmpfs&quot; file system with a regular /usr/ file system (as configured via <i>mount.usr=</i>). The main distinction between <i>systemd.volatile=yes</i>, and <i>root=tmpfs</i> in combination <i>mount.usr=</i> is that the former operates on top of a regular root file system and temporarily obstructs the files and directories above its /usr/ subdirectory, while the latter does not hide any files, but simply mounts a unpopulated tmpfs as root file system and combines it with a user picked /usr/ file system.</p>
<p>Added in version 233.</p> <p><i>systemd.swap=</i></p>
<p>Takes a boolean argument or enables the option if specified without an argument. If disabled, causes the generator to ignore any swap devices configured in /etc/fstab. Defaults to enabled.</p><p>Added in version 246.</p> <p><i>systemd.mount-extra=</i><i></i><i>WHAT</i><i>:</i><i></i><i>WHERE</i><i>[:</i><i></i><i>FSTYPE</i><i>[:</i><i></i><i>OPTIONS</i><i>]]</i>, <i>rd.systemd.mount-extra=</i><i></i><i>WHAT</i><i>:</i><i></i><i>WHERE</i><i>[:</i><i></i><i>FSTYPE</i><i>[:</i><i></i><i>OPTIONS</i><i>]]</i></p>
<p>Specifies the mount unit. Takes at least two and at most four fields separated with a colon (&quot;:&quot;). Each field is handled as the corresponding fstab field. This option can be specified multiple times. <i>rd.systemd.mount-extra=</i> is honored only in the initrd, while <i>systemd.mount-extra=</i> is honored by both the main system and the initrd. In the initrd, the mount point (and also source path if the mount is bind mount) specified in <i>systemd.mount-extra=</i> is prefixed with /sysroot/.</p><p>Example:</p>
 <pre>systemd.mount-extra=/dev/sda1:/mount-point:ext4:rw,noatime</pre> <p>Added in version 254.</p> <p><i>systemd.swap-extra=</i><i></i><i>WHAT</i><i>[:</i><i></i><i>OPTIONS</i><i>]</i>, <i>rd.systemd.swap-extra=</i><i></i><i>WHAT</i><i>[:</i><i></i><i>OPTIONS</i><i>]</i></p>
<p>Specifies the swap unit. Takes the block device to be used as a swap device, and optionally takes mount options followed by a colon (&quot;:&quot;). This option can be specified multiple times. <i>rd.systemd.swap-extra=</i> is honored only in the initrd, while <i>systemd.swap-extra=</i> is honored by both the main system and the initrd.</p><p>Example:</p>
 <pre>systemd.swap-extra=/dev/sda2:x-systemd.makefs</pre> <p>Added in version 254.</p> <h2>SYSTEM CREDENTIALS</h2>
<p><i>fstab.extra</i></p>
<p>This credential may contain addition mounts to establish, in the same format as <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5), with one mount per line. It is read in addition to /etc/fstab.</p><p>Added in version 254.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5), <b>systemd.mount</b>(5), <b>systemd.swap</b>(5), <b><a href="/docs/linux/man/8-systemd-cryptsetup-generator/">systemd-cryptsetup-generator</a></b>(8), <b><a href="/docs/linux/man/8-systemd-gpt-auto-generator/">systemd-gpt-auto-generator</a></b>(8), <b><a href="/docs/linux/man/7-kernel-command-line/">kernel-command-line</a></b>(7), <b>Known Environment Variables</b>[1]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Known Environment Variables</dd>
</dl>
<p>https://systemd.io/ENVIRONMENT/</p>
