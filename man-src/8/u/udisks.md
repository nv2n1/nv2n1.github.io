---
title: "udisks(8)"
name: "udisks"
section: "8"
letter: "u"
url: "/docs/linux/man/8-udisks/"
description: "udisks – Disk Manager"
---

<p>udisks – Disk Manager</p> <h2>DESCRIPTION</h2>
<p>udisks provides interfaces to enumerate and perform operations on disks and storage devices. Any application (including unprivileged ones) can access the <b><a href="/docs/linux/man/8-udisksd/">udisksd</a></b>(8) daemon via the name <i>org.freedesktop.UDisks2</i> on the <b>system message bus</b>[1]. In addition to the D-Bus API, a library, libudisks2 is also provided. This library can be used from C/C++ and any high-level language with <b>GObjectIntrospection</b>[2] support such as Javascript and Python. udisks is only indirectly involved in what devices and objects are shown in the user interface.</p> <h2>ACCESS CONTROL</h2>
<p>By default, logged-in users in active log-in sessions are permitted to perform operations (for example, mounting, unlocking or modifying) on devices attached to the seat their session is on. Access-control is fine-grained and based on <b><a href="/docs/linux/man/8-polkit/">polkit</a></b>(8), see the “Authorization Checks” chapter in the udisks documentation for more information. Note that the x-udisks-auth option can be used in the /etc/fstab and /etc/crypttab files to specify that additional authorization is required to mount resp. unlock the device (typically requiring the user to authenticate as an administrator).</p> <h2>DRIVE CONFIGURATION</h2>
<p>At start-up and when a drive is connected, <b><a href="/docs/linux/man/8-udisksd/">udisksd</a></b>(8) will apply configuration stored in the file /etc/udisks2/IDENTIFIER.conf where <i>IDENTIFIER</i> is the value of the Drive:Id property for the drive. If the file changes on disk its new contents will also be applied to the drive. Typically, users or administrators will never need to edit drive configuration files as they are effectively managed through graphical applications such as <b><a href="/docs/linux/man/1-gnome-disks/">gnome-disks</a></b>(1). Manually editing configuration files is however supported — the file format is a simple <i>.ini-like format</i> (see the <b>Desktop Entry Specification</b>[3] for the exact syntax). New groups and keys may be added in the future.</p> <h3>ATA group</h3>
<p>The ATA group is for settings that apply to drives using the ATA command-set. The following keys are supported:</p>
<p><b>StandbyTimeout</b></p>
<p>The standby timeout. A value of zero means &quot;timeouts are disabled&quot;: the device will not automatically enter standby mode. Values from 1 to 240 specify multiples of 5 seconds, yielding timeouts from 5 seconds to 20 minutes. Values from 241 to 251 specify from 1 to 11 units of 30 minutes, yielding timeouts from 30 minutes to 5.5 hours. A value of 252 signifies a timeout of 21 minutes. A value of 253 sets a vendor-defined timeout period between 8 and 12 hours, and the value 254 is reserved. 255 is interpreted as 21 minutes plus 15 seconds. Note that some older drives may have very different interpretations of these values. This is similar to the <b>-S</b> option in <b><a href="/docs/linux/man/8-hdparm/">hdparm</a></b>(8).</p>
<p><b>APMLevel</b></p>
<p>The Advanced Power Management level. A low value means aggressive power management and a high value means better performance. Possible settings range from values 1 through 127 (which permit spin-down), and values 128 through 254 (which do not permit spin-down). The highest degree of power management is attained with a setting of 1, and the highest I/O performance with a setting of 254. A value of 255 can be used to disable Advanced Power Management altogether on the drive (not all drives support disabling it, but most do). This is similar to the <b>-B</b> option in <b><a href="/docs/linux/man/8-hdparm/">hdparm</a></b>(8).</p>
<p><b>AAMLevel</b></p>
<p>The Automatic Acoustic Management level. Most modern harddisk drives have the ability to speed down the head movements to reduce their noise output. The possible values are between 0 and 254. 128 is the most quiet (and therefore slowest) setting and 254 the fastest (and loudest). Some drives have only two levels (quiet / fast), while others may have different levels between 128 and 254. At the moment, most drives only support 3 options, off, quiet, and fast. These have been assigned the values 0, 128, and 254 at present, respectively, but integer space has been incorporated for future expansion, should this change. This is similar to the <b>-M</b> option in <b><a href="/docs/linux/man/8-hdparm/">hdparm</a></b>(8).</p>
<p><b>WriteCacheEnabled</b></p>
<p>A boolean specifying whether to enable or disable the Write Cache. Valid values for this key are “true” and “false”. This is similar to the <b>-W</b> option in <b><a href="/docs/linux/man/8-hdparm/">hdparm</a></b>(8). This key was added in 2.1.</p>
<p><b>ReadLookaheadEnabled</b></p>
<p>A boolean specifying whether to enable or disable the Read Look-ahead. Valid values for this key are “true” and “false”. This is similar to the <b>-A</b> option in <b><a href="/docs/linux/man/8-hdparm/">hdparm</a></b>(8). This key was added in 2.6.0.</p> <h2>DEVICE INFORMATION</h2>
<p>udisks relies on recent versions of <b><a href="/docs/linux/man/7-udev/">udev</a></b>(7) and the Linux kernel. Influential device properties in the udev database include:</p>
<p><b>UDISKS_SYSTEM</b></p>
<p>If set, this overrides the value of the HintSystem property.</p>
<p><b>UDISKS_IGNORE</b></p>
<p>If set, this overrides the value of the HintIgnore property.</p>
<p><b>UDISKS_AUTO</b></p>
<p>If set, this overrides the value of the HintAuto property.</p>
<p><b>UDISKS_CAN_POWER_OFF</b></p>
<p>If set, this overrides the value of the CanPowerOff property.</p>
<p><b>UDISKS_NAME</b></p>
<p>The name to use for the device when presenting it in an user interface. This corresponds to the HintName property.</p>
<p><b>UDISKS_ICON_NAME</b></p>
<p>The icon to use for the device when presenting it in an user interface. If set, the name must adhere to the <b>freedesktop.org icon theme specification</b>[4]. This corresponds to the HintIconName property.</p>
<p><b>UDISKS_SYMBOLIC_ICON_NAME</b></p>
<p>The icon to use for the device when presenting it in an user interface using a symbolic icon. If set, the name must adhere to the <b>freedesktop.org icon theme specification</b>[4]. This corresponds to the HintSymbolicIconName property.</p>
<p><b>UDISKS_FILESYSTEM_SHARED</b></p>
<p>If set to 1, the filesystem on the device will be mounted in a shared directory (e.g. /media/VolumeName) instead of a private directory (e.g. /run/media/$USER/VolumeName) when the Filesystem.Mount() method is handled.</p>
<p><b>ID_SEAT</b></p>
<p>The physical seat the device is attached to. If unset or set to the empty string, “seat0” (the first seat) is assumed.</p>
<p><b>ID_ATA_SMART_ACCESS</b></p>
<p>Override the access method for SMART data retrieval. Valid values include: sat16, sat12, linux-ide, sunplus, jmicron, none and auto (default). Specify none to avoid any I/O, in such a case the SmartUpdated property will always equal to “0”.</p> <h2>API STABILITY</h2>
<p>udisks guarantees a stable D-Bus API within the same major version and this guarantee also extends to the client-side library libudisks2. Additionally, several major versions of udisks can be installed and operate at the same time although interoperability may be limited - for example, a device mounted using the udisks N.x API may require additional authorization if attempting to unmount it through the the (N-1).x API.</p>
<p>The udisks developers do not anticipate breaking API but does reserve the right to do so and if it happens, promises to bump the major version and ensure the new major version of udisks is parallel-installable with any older major version. However, note that programs, man pages and other artifacts may change name (for example, adopt a “2” suffix) to make room for the next major version. Therefore, applications can not rely on tools like e.g. <b><a href="/docs/linux/man/1-udisksctl/">udisksctl</a></b>(1) to be available. Additionally, there is no guarantee that the options, command-line switches etc. of command-line tools or similar will remain stable.</p>
<p>Instead, applications should only use the D-Bus API, the libudisks2 library or tools such as <b><a href="/docs/linux/man/1-dbus-send/">dbus-send</a></b>(1) or <b><a href="/docs/linux/man/1-gdbus/">gdbus</a></b>(1) to interact with <b><a href="/docs/linux/man/8-udisksd/">udisksd</a></b>(8).</p> <h2>AUDIENCE</h2>
<p>The intended audience of udisks include operating system developers working on the higher-level parts of the operating system, for example the desktop shell (such as <b>GNOME</b>[5]) and disk management applications (e.g. GNOME's <b>Disks</b>[6] application). Software on this level typically depend on a specific (major) version of udisks and may even have support for previous versions of udisks or alternative interfaces performing the same role as udisks.</p>
<p>While udisks indeed provides a stable API and a clear upgrade path, it may not be an appropriate dependency for third party applications. For example, if the operating system switches to udisks version N.x and an application is still using the udisks (N-1).x API, the application will not work unless udisks (N-1).x is installed. While this situation is still workable (since both udisks N.x and udisks (N-1).x can be installed) it may not be desirable to ask the user to install the old version - in fact, the operating system vendor may not even provide a packaged version of the old version. Hence, if an application does not want to tie itself to a specific version of the operating system, it should not use udisks.</p>
<p>Viable alternatives to udisks are APIs that are guaranteed to be around for longer time-frames, including:</p>

<p>•Low-level APIs and commands such as e.g. <b>sysfs</b>[7], <b>libudev</b>[8], <b>/proc/self/mountinfo</b>[9] and <b>util-linux</b>[10].</p>

<p>•High-level APIs such as <b>GVolumeMonitor</b>[11].</p>
<p>In particular, for desktop applications it is a much better idea to use something like GVolumeMonitor since it will make the application show the same devices as the desktop shell (e.g. file manager, file chooser and so on) is showing.</p> <h2>AUTHOR</h2>
<p>This man page was originally written for UDisks2 by David Zeuthen &lt;zeuthen@gmail.com&gt; with a lot of help from many others.</p> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution bug tracker or the upstream bug tracker at <b>https://github.com/storaged-project/udisks/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-udev/">udev</a></b>(7), <b><a href="/docs/linux/man/8-polkit/">polkit</a></b>(8), <b><a href="/docs/linux/man/8-udisksd/">udisksd</a></b>(8), <b><a href="/docs/linux/man/1-udisksctl/">udisksctl</a></b>(1), <b><a href="/docs/linux/man/8-umount-udisks2/">umount.udisks2</a></b>(8), <b><a href="/docs/linux/man/1-gnome-disks/">gnome-disks</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>system message bus</dd>
</dl>
<p>http://www.freedesktop.org/wiki/Software/dbus</p>
<dl> 
<dt> 2.</dt> 
<dd>GObjectIntrospection</dd>
</dl>
<p>https://live.gnome.org/GObjectIntrospection</p>
<dl> 
<dt> 3.</dt> 
<dd>Desktop Entry Specification</dd>
</dl>
<p>http://freedesktop.org/wiki/Specifications/desktop-entry-spec</p>
<dl> 
<dt> 4.</dt> 
<dd>freedesktop.org icon theme specification</dd>
</dl>
<p>http://www.freedesktop.org/wiki/Specifications/icon-theme-spec</p>
<dl> 
<dt> 5.</dt> 
<dd>GNOME</dd>
</dl>
<p>http://www.gnome.org</p>
<dl> 
<dt> 6.</dt> 
<dd>Disks</dd>
</dl>
<p>https://live.gnome.org/Design/Apps/Disks</p>
<dl> 
<dt> 7.</dt> 
<dd>sysfs</dd>
</dl>
<p>http://en.wikipedia.org/wiki/Sysfs</p>
<dl> 
<dt> 8.</dt> 
<dd>libudev</dd>
</dl>
<p>https://www.freedesktop.org/software/systemd/man/libudev.html</p>
<dl> 
<dt> 9.</dt> 
<dd>/proc/self/mountinfo</dd>
</dl>
<p>http://www.kernel.org/doc/Documentation/filesystems/proc.txt</p>
<dl> 
<dt>10.</dt> 
<dd>util-linux</dd>
</dl>
<p>http://en.wikipedia.org/wiki/Util-linux</p>
<dl> 
<dt>11.</dt> 
<dd>GVolumeMonitor</dd>
</dl>
<p>http://developer.gnome.org/gio/stable/volume_mon.html</p>
