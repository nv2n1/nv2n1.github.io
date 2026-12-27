---
title: "systemd-mstack(1)"
name: "systemd-mstack"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-mstack/"
description: "systemd-mstack, mount.mstack – Mstack Discoverable Disk Images (DDIs)"
---

<p>systemd-mstack, mount.mstack – Mstack Discoverable Disk Images (DDIs)</p> <h2>SYNOPSIS</h2>
<p>systemd-mstack [OPTIONS...] IMAGE</p><p>systemd-mstack [OPTIONS...] [--mount] IMAGE PATH</p><p>systemd-mstack [OPTIONS...] [--umount] PATH</p><h2>DESCRIPTION</h2>
<p><b>systemd-mstack</b> is a tool for introspecting and interacting with .mstack/ mount stack directories, as described in <b>systemd.mstack</b>(7). It supports three different operations:</p>

<p>1.Show general mount stack information, including all described &quot;overlayfs&quot; layers and bind mounts.</p>

<p>2.Mount a mount stack to a local directory.</p>

<p>3.Unmount a mount stack from a local directory.</p>
<p>The <b>systemd-mstack</b> command may be invoked as <b>mount.mstack</b> in which case it implements the <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) &quot;external helper&quot; interface. This ensures mount stack directories compatible with <b>systemd-mstack</b> can be mounted directly by <b>mount</b> and <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5). For details see below.</p>
<p>In place of the image path a &quot;.v/&quot; versioned directory may be specified, see <b><a href="/docs/linux/man/7-systemd-v/">systemd.v</a></b>(7) for details.</p> <h2>COMMANDS</h2>
<p>If neither of the command switches listed below are passed the specified mount stack is opened and general information about it is shown, including a list of all defined layers.</p>
<p><b>--mount</b>, <b>-m</b></p>
<p>Mount the specified mount stack to the specified directory.</p><p>To unmount a mount stack directory mounted like this use the <b>--umount</b> operation.</p>
<p>Note that this functionality is also available in <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) via a command such as <b>mount -t mstack mystack.mstack targetdir/</b>, as well as in <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5). For details, see below.</p>
<p>Added in version 260.</p> <p><b>-M</b></p>
<p>This is a shortcut for <b>--mount --mkdir</b>.</p><p>Added in version 260.</p> <p><b>--umount</b>, <b>-u</b></p>
<p>Unmount a mount stack from the specified directory. This command expects one argument: a directory where mount stack was mounted.</p><p>All mounted mounts will be recursively unmounted</p>
<p>Added in version 260.</p> <p><b>-U</b></p>
<p>This is a shortcut for <b>--umount --rmdir</b>.</p><p>Added in version 260.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--read-only</b>, <b>-r</b></p>
<p>Operate in read-only mode. By default, <b>--mount</b> will establish writable mount points. If this option is specified they are established in read-only mode instead.</p><p>Added in version 260.</p> <p><b>--mkdir</b></p>
<p>If combined with <b>--mount</b> the directory to mount the mount stack to is created if it is missing. Note that the directory is not automatically removed when the mount stack is unmounted again.</p><p>Added in version 260.</p> <p><b>--rmdir</b></p>
<p>If combined with <b>--umount</b> the specified directory where the mount stack is mounted is removed after unmounting it.</p><p>Added in version 260.</p> <p><b>--image-policy=</b><b></b><i>policy</i></p>
<p>Takes an image policy string as argument, as per <b><a href="/docs/linux/man/7-systemd-image-policy/">systemd.image-policy</a></b>(7). The policy is enforced when operating on the disk image specified via <b>--image=</b>, see above. If not specified, defaults to the &quot;*&quot; policy, i.e. all recognized file systems in the image are used.</p>
<p><b>--image-filter=</b><b></b><i>filter</i></p>
<p>Takes an image filter string as argument, as per <b><a href="/docs/linux/man/7-systemd-image-filter/">systemd.image-filter</a></b>(7). The filter is taken into consideration when operating on the disk image specified via <b>--image=</b>, see above. If not specified no filtering is applied.</p>
<p><b>--no-pager</b></p>
<p>Do not pipe output into a pager.</p>
<p><b>--no-legend</b></p>
<p>Do not print the legend, i.e. column headers and the footer with hints.</p>
<p><b>--json=</b><b></b><i>MODE</i></p>
<p>Shows output formatted as JSON. Expects one of &quot;short&quot; (for the shortest possible output without any redundant whitespace or line breaks), &quot;pretty&quot; (for a pretty version of the same, with indentation and line breaks) or &quot;off&quot; (to turn off JSON output, the default).</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>INVOCATION AS /SBIN/MOUNT.MSTACK</h2>
<p>The <b>systemd-mstack</b> executable may be symlinked to /sbin/mount.mstack. If invoked through that it implements <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)'s &quot;external helper&quot; interface for the (pseudo) file system type &quot;mstack&quot;. This means conformant mount stack directories may be mounted directly via</p>
 <pre># mount -t mstack mystack.mstack targetdir/</pre> <p>in a fashion mostly equivalent to:</p>
 <pre># systemd-mstack --mount mystack.mstack targetdir/</pre> <p>Note that since a single mount stack may contain multiple mount points it should later be unmounted with <b>umount -R targetdir/</b>, for recursive operation.</p>
<p>This functionality is particularly useful to mount mount stacks automatically at boot via simple /etc/fstab entries. For example:</p>
 <pre>/path/to/mystack.nspawn /images/mystack/ mstack defaults 0 0</pre> <p>When invoked this way the mount options &quot;ro&quot;, &quot;rw&quot; map to the corresponding options listed above (i.e. <b>--read-only</b>).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd.mstack</b>(7), <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1), <b><a href="/docs/linux/man/5-systemd-exec/">systemd.exec</a></b>(5), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), <b><a href="/docs/linux/man/8-umount/">umount</a></b>(8)</p>
