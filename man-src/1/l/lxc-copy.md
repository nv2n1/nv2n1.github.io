---
title: "lxc-copy(1)"
name: "lxc-copy"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxc-copy/"
description: "lxc-copy – copy an existing container."
---

<p>lxc-copy – copy an existing container.</p> <h2>SYNOPSIS</h2>
<pre><code>lxc-copy
{-n, --name name} [-P, --lxcpath path] {-N, --newname newname} [-p, --newpath newpath] [-B, --backingstorage backingstorage] [-s, --snapshot] [-a, --allowrunning] [-K, --keepname] [-D, --keepdata] [-M, --keepmac] [-L, --fssize size [unit]] [-- hook arguments]
lxc-copy
{-n, --name name} [-P, --lxcpath path] [-N, --newname newname] [-p, --newpath newpath] {-e, --ephemeral} [-B, --backingstorage backingstorage] [-s, --snapshot] [-a, --allowrunning] [-K, --keepname] [-D, --keepdata] [-M, --keepmac] [-L, --fssize size [unit]] [-- hook arguments]
lxc-copy
{-n, --name name} [-P, --lxcpath path] [-N, --newname newname] [-p, --newpath newpath] {-e, --ephemeral} [-B, --backingstorage backingstorage] [-s, --snapshot] [-t, --tmpfs] [-K, --keepname] [-M, --keepmac] [-- hook arguments]
lxc-copy
{-n, --name name} [-P, --lxcpath path] {-N, --newname newname} [-p, --newpath newpath] {-R, --rename}</code></pre><h2>DESCRIPTION</h2>
<p><b>lxc-copy</b> creates and optionally starts (ephemeral or non-ephemeral) copies of existing containers.</p>
<p><b>lxc-copy</b> creates copies of existing containers. Copies can be complete clones of the original container. In this case the whole root filesystem of the container is simply copied to the new container. Or they can be snapshots, i.e. small copy-on-write copies of the original container. In this case the specified backing storage for the copy must support snapshots. This currently includes btrfs, lvm (lvm devices do not support snapshots of snapshots.), overlay, and zfs.</p>
<p>The copy's backing storage will be of the same type as the original container. overlay snapshots of directory backed containers are exempted from this rule.</p>
<p>When the <i>-e</i> flag is specified an ephemeral snapshot of the original container is created and started. Ephemeral containers will have <b>lxc.ephemeral = 1</b> set in their config file and will be destroyed on shutdown. When <i>-e</i> is used in combination with <i>-D</i> a non-ephemeral snapshot of the original container is created and started. Ephemeral containers can also be placed on a tmpfs with <i>-t</i> flag. NOTE: If an ephemeral container that is placed on a tmpfs is rebooted all changes made to it will currently be lost!</p>
<p>When <i>-e</i> is specified and no newname is given via <i>-N</i> a random name for the snapshot will be chosen.</p>
<p>Containers created and started with <i>-e</i> can have custom mounts. These are specified with the <i>-m</i> flag. Currently two types of mounts are supported: <i>bind</i>, and <i>overlay</i>. Mount types are specified as suboptions to the <i>-m</i> flag and can be specified multiple times separated by commas. <i>overlay</i> mounts are currently specified in the format <i>-m</i> <i>overlay=/src:/dest</i>. When no destination <i>dest</i> is specified <i>dest</i> will be identical to <i>src</i>. Read-only <i>bind</i> mounts are specified <i>-m bind=/src:/dest:ro</i> and read-write <i>bind</i> mounts <i>-m</i> <i>bind=/src:/dest:rw</i>. Read-write <i>bind</i> mounts are the default and <i>rw</i> can be missing when a read-write mount is wanted. When <i>dest</i> is missing <i>dest</i> will be identical to <i>src</i>. An example for multiple mounts would be <i>-m</i> <i>bind=/src1:/dest1:ro,bind=/src2:ro,overlay=/src3:/dest3</i>.</p>
<p>The mounts, their options, and formats supported via the <i>-m</i> flag are subject to change.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-N,--newname </b><i>newname</i></dt> 
<dd>The name for the copy.</dd> 
<dt><b>-p,--newpath </b><i>newpath</i></dt> 
<dd>The path for the copy.</dd> 
<dt><b>-R,--rename </b></dt> 
<dd>Rename the original container.</dd> 
<dt><b>-s,--snapshot </b></dt> 
<dd>Create a snapshot of the original container. The backing storage for the copy must support snapshots. This currently includes btrfs, lvm, overlay, and zfs.</dd> 
<dt><b>-a,--allowrunning </b></dt> 
<dd>Allow the creation of a Snapshot of an already running container. This may cause data corruption or data loss depending on the used filesystem and applications. Use with care.</dd> 
<dt><b>-F,--foreground</b></dt> 
<dd>Run the snapshot in the foreground. The snapshots console will be attached to the current tty. (This option can only be specified in conjunction with <i>-e</i>.)</dd> 
<dt><b>-d, --daemon</b></dt> 
<dd>Run the snapshot as a daemon (This is the default mode for ephemeral containers.). As the container has no more tty, if an error occurs nothing will be displayed, the log file can be used to check the error. (This option can only be specified in conjunction with <i>-e</i>.)</dd> 
<dt><b>-m, --mount </b><i>mounttype</i></dt> 
<dd>Specify a mount for a snapshot The <i>opts</i> argument for the mount type can by of type {bind, overlay}. For example <b>-m</b> <b>bind=/src:/dest:ro,overlay=/src:/dest</b> (This option can currently only be specified in conjunction with <i>-e</i>.).</dd> 
<dt><b>-t, --tmpfs </b></dt> 
<dd>When this option is specified the ephemeral container will be placed on a tmpfs. NOTE: Rebooting an ephemeral container that is located on a tmpfs will currently cause all changes made to it to be lost. This flag will only work for ephemeral containers created with the <i>-e</i> flag. The original container, from which the ephemeral snapshot is created, must be stored as a simple directory.</dd> 
<dt><b>-B, --backingstorage </b><i>backingstorage</i></dt> 
<dd>Specify the backing storage type to be used for the copy where 'backingstorage' is of type 'btrfs', 'dir', 'lvm', 'loop', 'overlay', or 'zfs'.</dd> 
<dt><b>-L, --fssize </b><i>size [unit]</i></dt> 
<dd>Specify the size for an 'lvm' filesystem.</dd> 
<dt><b>-K, --keepname </b></dt> 
<dd>When this option is specified the hostname of the original container will be kept for the copy.</dd> 
<dt><b>-D, --keepdata </b></dt> 
<dd>When this option is specified with <i>-e</i> a non-ephemeral container is created and started.</dd> 
<dt><b>-M, --keepmac </b></dt> 
<dd>When this option is specified the MAC address of the original container will be kept for the copy.</dd>
</dl> <h2>COPY HOOK</h2>
<p>If the container being copied has one or more <i>lxc.hook.clone</i> specified, then the specified hooks will be called for the new container. The first 3 arguments passed to the clone hook will be the container name, a section ('lxc'), and the hook type ('clone'). Extra arguments passed to <b>lxc-copy</b> will be passed to the hook program starting at argument 4. The <i>LXC_ROOTFS_MOUNT</i> environment variable gives the path under which the container's root filesystem is mounted. The configuration file pathname is stored in <i>LXC_CONFIG_FILE</i>, the new container name in <i>LXC_NAME</i>, the old container name in <i>LXC_SRC_NAME</i>, and the path or device on which the rootfs is located is in <i>LXC_ROOTFS_PATH</i>.</p> <h2>COMMON OPTIONS</h2>
<p>These options are common to most of lxc commands.</p>
<dl> 
<dt><b>-?, -h, --help</b></dt> 
<dd>Print a longer usage message than normal.</dd> 
<dt><b>--usage</b></dt> 
<dd>Give the usage message</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>mute on</dd> 
<dt><b>-P, --lxcpath=</b><i>PATH</i></dt> 
<dd>Use an alternate container path. The default is /var/lib/lxc.</dd> 
<dt><b>-o, --logfile=</b><i>FILE</i></dt> 
<dd>Output to an alternate log <i>FILE</i>. The default is no log.</dd> 
<dt><b>-l, --logpriority=</b><i>LEVEL</i></dt> 
<dd>Set log priority to <i>LEVEL</i>. The default log priority is ERROR. Possible values are : FATAL, ALERT, CRIT, WARN, ERROR, NOTICE, INFO, DEBUG, TRACE. <p>Note that this option is setting the priority of the events log in the alternate log file. It do not have effect on the ERROR events log on stderr.</p> </dd> 
<dt><b>-n, --name=</b><i>NAME</i></dt> 
<dd>Use container identifier <i>NAME</i>. The container identifier format is an alphanumeric string.</dd> 
<dt><b>--rcfile=</b><i>FILE</i></dt> 
<dd>Specify the configuration file to configure the virtualization and isolation functionalities for the container. <p>This configuration file if present will be used even if there is already a configuration file present in the previously created container (via lxc-create).</p> </dd> 
<dt><b>--version</b></dt> 
<dd>Show the version number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-lxc/">lxc</a></b>(7), <b><a href="/docs/linux/man/1-lxc-create/">lxc-create</a></b>(1), <b>lxc-copy</b>(1), <b><a href="/docs/linux/man/1-lxc-destroy/">lxc-destroy</a></b>(1), <b><a href="/docs/linux/man/1-lxc-start/">lxc-start</a></b>(1), <b><a href="/docs/linux/man/1-lxc-stop/">lxc-stop</a></b>(1), <b><a href="/docs/linux/man/1-lxc-execute/">lxc-execute</a></b>(1), <b><a href="/docs/linux/man/1-lxc-console/">lxc-console</a></b>(1), <b><a href="/docs/linux/man/1-lxc-monitor/">lxc-monitor</a></b>(1), <b><a href="/docs/linux/man/1-lxc-wait/">lxc-wait</a></b>(1), <b><a href="/docs/linux/man/1-lxc-cgroup/">lxc-cgroup</a></b>(1), <b><a href="/docs/linux/man/1-lxc-ls/">lxc-ls</a></b>(1), <b><a href="/docs/linux/man/1-lxc-info/">lxc-info</a></b>(1), <b><a href="/docs/linux/man/1-lxc-freeze/">lxc-freeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-unfreeze/">lxc-unfreeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-attach/">lxc-attach</a></b>(1), <b><a href="/docs/linux/man/5-lxc-conf/">lxc.conf</a></b>(5)</p>
