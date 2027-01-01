---

title: "udisksctl(1)"
name: "udisksctl"
section: "1"
letter: "u"
url: "/docs/linux/man/1-udisksctl/"
description: "udisksctl – The udisks command line tool"
---

<p>udisksctl – The udisks command line tool</p> <h2>SYNOPSIS</h2>
<p>udisksctl status</p><p>udisksctl info {--object-path OBJECT | --block-device DEVICE | --drive DRIVE}</p><p>udisksctl mount {--object-path OBJECT | --block-device DEVICE} [--filesystem-type TYPE] [--options OPTIONS...] [--no-user-interaction]</p><p>udisksctl unmount {--object-path OBJECT | --block-device DEVICE} [--force] [--no-user-interaction]</p><p>udisksctl unlock {--object-path OBJECT | --block-device DEVICE} [--no-user-interaction] [--key-file PATH] [--read-only]</p><p>udisksctl lock {--object-path OBJECT | --block-device DEVICE} [--no-user-interaction]</p><p>udisksctl loop-setup --file PATH [--read-only] [--offset OFFSET] [--size SIZE] [--no-user-interaction]</p><p>udisksctl loop-delete {--object-path OBJECT | --block-device DEVICE} [--no-user-interaction]</p><p>udisksctl power-off {--object-path OBJECT | --block-device DEVICE} [--no-user-interaction]</p><p>udisksctl smart-simulate --file PATH {--object-path OBJECT | --block-device DEVICE} [--no-user-interaction]</p><p>udisksctl monitor</p><p>udisksctl dump</p><p>udisksctl help</p><h2>DESCRIPTION</h2>
<p><b>udisksctl</b> is a command-line program used to interact with the <b><a href="/docs/linux/man/8-udisksd/">udisksd</a></b>(8) daemon process.</p> <h2>COMMANDS</h2>
<p><b>status</b></p>
<p>Shows high-level information about disk drives and block devices.</p>
<p><b>info</b></p>
<p>Shows detailed information about <i>OBJECT</i>, <i>DEVICE</i> or <i>DRIVE</i>.</p>
<p><b>mount</b></p>
<p>Mounts a device. The device will be mounted in a subdirectory in the /run/media hierarchy - upon successful completion, the mount point will be printed to standard output.</p><p><b>-t</b>, <b>--filesystem-type</b></p>
<p>Filesystem type to use. If not specified, autodetected filesystem type will be used.</p>
<p><b>-o</b>, <b>--options</b></p>
<p>The device will be mounted with a safe set of default options. You can influence the options passed to the <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) command using this option. Note that only safe options are allowed - requests with inherently unsafe options such as <i>suid</i> or <i>dev</i> that would allow the caller to gain additional privileges, are rejected.</p> <p><b>unmount</b></p>
<p>Unmounts a device. This only works if the device is mounted. The option <b>--force</b> can be used to request that the device is unmounted even if active references exists.</p><p><b>-f</b>, <b>--force</b></p>
<p>Lazy unmount. Detach the filesystem from the file hierarchy now, and clean up all references to this filesystem as soon as it is not busy anymore.</p> <p><b>unlock</b></p>
<p>Unlocks an encrypted device. The passphrase will be requested from the controlling terminal and upon successful completion, the cleartext device will be printed to standard output.</p><p><b>--key-file=</b><b></b><i>PATH</i></p>
<p>Read passphrase from the given file.</p> <p><b>lock</b></p>
<p>Locks a device. This only works if the device is a cleartext device backed by a cryptotext device.</p>
<p><b>loop-setup</b></p>
<p>Sets up a loop device backed by <i>FILE</i>.</p><p><b>-f</b>, <b>--file=</b><b></b><i>FILE</i></p>
<p>File to set up a loop device for.</p>
<p><b>-r</b>, <b>--read-only</b></p>
<p>Set up a read-only loop device.</p>
<p><b>-o</b>, <b>--offset=</b><b></b><i>OFFSET</i></p>
<p>The data start is moved <i>OFFSET</i> bytes into the specified file.</p>
<p><b>-s</b>, <b>--size=</b><b></b><i>SIZE</i></p>
<p>The data end is set to no more than <i>SIZE</i> bytes after the data start.</p> <p><b>loop-delete</b></p>
<p>Tears down a loop device.</p>
<p><b>power-off</b></p>
<p>Arranges for the drive to be safely removed and powered off. On the OS side this includes ensuring that no process is using the drive, then requesting that in-flight buffers and caches are committed to stable storage. The exact steps for powering off the drive depends on the drive itself and the interconnect used. For drives connected through USB, the effect is that the USB device will be deconfigured followed by disabling the upstream hub port it is connected to.</p><p>Note that as some physical devices contain multiple drives (for example 4-in-1 flash card reader USB devices) powering off one drive may affect other drives. As such there are not a lot of guarantees associated with performing this action. Usually the effect is that the drive disappears as if it was unplugged.</p> <p><b>smart-simulate</b></p>
<p>Sets SMART data from the libatasmart blob given by <i>FILE</i> - see /usr/share/doc/libatasmart-devel-VERSION/ for blobs shipped with libatasmart. This is a debugging feature used to check that applications act correctly when a disk is failing.</p><p><b>-f</b>, <b>--file=</b><b></b><i>FILE</i></p>
<p>File with the libatasmart blob.</p> <p><b>monitor</b></p>
<p>Monitors the daemon for events.</p>
<p><b>dump</b></p>
<p>Prints the current state of the daemon.</p>
<p><b>help</b></p>
<p>Prints help and exit.</p> <h2>DEVICE SPECIFICATION</h2>
<p>For commands that require a device as an argument following options can be used to specify it.</p>
<p><b>-b</b>, <b>--block-device=</b><b></b><i>DEVICE</i></p>
<p>Specify a device by its device file path. For example <i>/dev/sda</i>.</p>
<p><b>-p</b>, <b>--object-path=</b><b></b><i>OBJECT</i></p>
<p>Specify a device by the UDisks internal object path without the /org/freedesktop/UDisks2 prefix. For example <i>block_devices/sda</i> for the /dev/sda disk.</p>
<p><b>-d</b>, <b>--drive=</b><b></b><i>DRIVE</i></p>
<p>Specify a drive by name, for example <i>VirtIO_Disk</i>. This can be currently used only together with the <b>info</b> command.</p> <h2>COMMON OPTIONS</h2>
<p>The option <b>--no-user-interaction</b> can be used to request that no interaction (such as the user being presented with an authentication dialog) must occur when checking with <b><a href="/docs/linux/man/8-polkit/">polkit</a></b>(8) whether the caller is authorized to perform the requested action.</p> <h2>AUDIENCE</h2>
<p>This program does not assume that the caller is the super user - it is intended to be used by unprivileged users and authorizations are checked by the udisks daemon using <b><a href="/docs/linux/man/8-polkit/">polkit</a></b>(8). Additionally, this program is not intended to be used by scripts or other programs - options/commands may change in incompatible ways in the future even in maintenance releases. See the “API STABILITY” section of <b><a href="/docs/linux/man/8-udisks/">udisks</a></b>(8) for more information.</p> <h2>BASH COMPLETION</h2>
<p><b>udisksctl</b> ships with a bash completion script to complete commands, objects, block devices and some options.</p> <h2>AUTHOR</h2>
<p>This man page was originally written for UDisks2 by David Zeuthen &lt;zeuthen@gmail.com&gt; with a lot of help from many others.</p> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution bug tracker or the upstream bug tracker at <b>https://github.com/storaged-project/udisks/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-udisks/">udisks</a></b>(8), <b><a href="/docs/linux/man/8-udisksd/">udisksd</a></b>(8), <b><a href="/docs/linux/man/8-umount-udisks2/">umount.udisks2</a></b>(8), <b><a href="/docs/linux/man/8-polkit/">polkit</a></b>(8)</p>
