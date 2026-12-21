---

title: "systemd-machine-id-setup(1)"
name: "systemd-machine-id-setup"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-machine-id-setup/"
description: "systemd-machine-id-setup – Initialize the machine ID in /etc/machine-id"
---

<p>systemd-machine-id-setup – Initialize the machine ID in /etc/machine-id</p> <h2>SYNOPSIS</h2>
<pre><code>systemd-machine-id-setup</code></pre><h2>DESCRIPTION</h2>
<p><b>systemd-machine-id-setup</b> may be used by system installer tools to initialize the machine ID stored in /etc/machine-id at install time, with a provisioned or randomly generated ID. See <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5) for more information about this file.</p>
<p>If the tool is invoked without the <b>--commit</b> switch, /etc/machine-id is initialized with a valid, new machine ID if it is missing or empty. The new machine ID will be acquired in the following fashion:</p>

<p>1.If a valid machine ID is stored in /run/machine-id, the machine ID is copied and used to initialize the machine ID in /etc/machine-id. This step is skipped if <b>--root=</b> is specified or running in a chroot environment.</p>

<p>2.If a valid D-Bus machine ID is already configured for the system, the D-Bus machine ID is copied and used to initialize the machine ID in /etc/machine-id.</p>

<p>3.If a valid machine ID is provided through <b>system.machine_id</b> credential, the machine ID is copied and used to initialize the machine ID in /etc/machine-id. This step is skipped if <b>--root=</b> is specified or running in a chroot environment.</p>

<p>4.If run inside a KVM virtual machine and a UUID is configured (via the <b>-uuid</b> option), this UUID is used to initialize the machine ID. The caller must ensure that the UUID passed is sufficiently unique and is different for every booted instance of the VM. This step is skipped if <b>--root=</b> is specified or running in a chroot environment.</p>

<p>5.Similarly, if run inside a Linux container environment and a UUID is configured for the container, this is used to initialize the machine ID. For details, see the documentation of the <b>Container Interface</b>[1]. This step is skipped if <b>--root=</b> is specified or running in a chroot environment.</p>

<p>6.Otherwise, a new ID is randomly generated.</p>
<p>The <b>--commit</b> switch may be used to commit a transient machined ID to disk, making it persistent. For details, see below.</p>
<p>Use <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1) to initialize the machine ID on mounted (but not booted) system images.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--root=</b><b></b><i>path</i></p>
<p>Takes a directory path as argument. All paths operated on will be prefixed with the given alternate <i>root</i> path, including the path for /etc/machine-id itself.</p><p>Added in version 212.</p> <p><b>--image=</b><b></b><i>path</i></p>
<p>Takes a path to a device node or regular file as argument. This is similar to <b>--root=</b> as described above, but operates on a disk image instead of a directory tree.</p><p>Added in version 249.</p> <p><b>--image-policy=</b><b></b><i>policy</i></p>
<p>Takes an image policy string as argument, as per <b>systemd.image-policy</b>(7). The policy is enforced when operating on the disk image specified via <b>--image=</b>, see above. If not specified, defaults to the &quot;*&quot; policy, i.e. all recognized file systems in the image are used.</p>
<p><b>--commit</b></p>
<p>Commit a transient machine ID to disk. This command may be used to convert a transient machine ID into a persistent one. A transient machine ID file is one that was bind mounted from a memory file system (usually &quot;tmpfs&quot;) to /etc/machine-id during the early phase of the boot process. This may happen because /etc/ is initially read-only and was missing a valid machine ID file at that point.</p><p>This command will execute no operation if /etc/machine-id is not mounted from a memory file system, or if /etc/ is read-only. The command will write the current transient machine ID to disk and unmount the /etc/machine-id mount point in a race-free manner to ensure that this file is always valid and accessible for other processes.</p>
<p>This command is primarily used by the <b>systemd-machine-id-commit.service</b>(8) early boot service.</p>
<p>Added in version 227.</p> <p><b>--print</b></p>
<p>Print the machine ID generated or committed after the operation is complete.</p><p>Added in version 231.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5), <b>systemd-machine-id-commit.service</b>(8), <b><a href="/docs/linux/man/1-dbus-uuidgen/">dbus-uuidgen</a></b>(1), <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Container Interface</dd>
</dl>
<p>https://systemd.io/CONTAINER_INTERFACE</p>
