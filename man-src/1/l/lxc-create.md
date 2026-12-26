---

title: "lxc-create(1)"
name: "lxc-create"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxc-create/"
description: "lxc-create – creates a container"
---

<p>lxc-create – creates a container</p> <h2>SYNOPSIS</h2>
<pre><code>lxc-create
{-n name} [-f config_file] {-t template} [-B backingstore] [-- template-options]</code></pre><h2>DESCRIPTION</h2>
<p><b>lxc-create</b> creates a system object where is stored the configuration information and where can be stored user information. The identifier <i>name</i> is used to specify the container to be used with the different lxc commands.</p>
<p>The object is a directory created in <i>/var/lib/lxc</i> and identified by its name.</p>
<p>The object is the definition of the different resources an application can use or can see. The more the configuration file contains information, the more the container is isolated and the more the application is jailed.</p>
<p>If the configuration file <i>config_file</i> is not specified, the container will be created with the default isolation: processes, sysv ipc and mount points.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f, --config </b><i>config_file</i></dt> 
<dd>Specify the configuration file to configure the virtualization and isolation functionalities for the container.</dd> 
<dt><b>-t, --template </b><i>template</i></dt> 
<dd>'template' is the short name of an existing 'lxc-template' script that is called by lxc-create, eg. busybox, debian, fedora, ubuntu or sshd. Refer to the examples in <i>/usr/share/lxc/templates</i> for details of the expected script structure. Alternatively, the full path to an executable template script can also be passed as a parameter. &quot;none&quot; can be used to force lxc-create to skip rootfs creation.</dd> 
<dt><b>-B, --bdev </b><i>backingstore</i></dt> 
<dd>'backingstore' is one of 'dir', 'lvm', 'loop', 'btrfs', 'zfs', 'rbd', or 'best'. The default is 'dir', meaning that the container root filesystem will be a directory under <i>/var/lib/lxc/container/rootfs</i>. This backing store type allows the optional <i>--dir ROOTFS</i> to be specified, meaning that the container rootfs should be placed under the specified path, rather than the default. (The 'none' backingstore type is an alias for 'dir'.) If 'btrfs' is specified, then the target filesystem must be btrfs, and the container rootfs will be created as a new subvolume. This allows snapshotted clones to be created, but also causes rsync --one-filesystem to treat it as a separate filesystem. If backingstore is 'lvm', then an lvm block device will be used and the following further options are available: <i>--lvname lvname1</i> will create an LV named <i>lvname1</i> rather than the default, which is the container name. <i>--vgname vgname1</i> will create the LV in volume group <i>vgname1</i> rather than the default, <i>lxc</i>. <i>--thinpool thinpool1</i> will create the LV as a thin-provisioned volume in the pool named <i>thinpool1</i> rather than the default, <i>lxc</i>. <i>--fstype FSTYPE</i> will create an FSTYPE filesystem on the LV, rather than the default, which is ext4. <i>--fssize SIZE</i> will create a LV (and filesystem) of size SIZE rather than the default, which is 1G. <p>If backingstore is 'loop', you can use <i>--fstype FSTYPE</i> and <i>--fssize SIZE</i> as 'lvm'. The default values for these options are the same as 'lvm'.</p> <p>If backingstore is 'rbd', then you will need to have a valid configuration in <i>ceph.conf</i> and a <i>ceph.client.admin.keyring</i> defined. You can specify the following options : <i>--rbdname RBDNAME</i> will create a blockdevice named RBDNAME rather than the default, which is the container name. <i>--rbdpool POOL</i> will create the blockdevice in the pool named POOL, rather than the default, which is 'lxc'. <i>--rbduser RBDUSER</i> will specify the ceph user RBDUSER creating the blockdevice, rather than the default, which is 'admin'.</p> <p>If backingstore is 'best', then lxc will try, in order, btrfs, zfs, lvm, and finally a directory backing store.</p> </dd> 
<dt><b>-- </b><i>template-options</i></dt> 
<dd>This will pass <i>template-options</i> to the template as arguments. To see the list of options supported by the template, you can run <b>lxc-create -t TEMPLATE -h</b>.</dd>
</dl> <h2>COMMON OPTIONS</h2>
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
</dl> <h2>DIAGNOSTIC</h2>
<dl> 
<dt>The container already exists</dt> 
<dd>As the message mention it, you try to create a container but there is a container with the same name. You can use the <b>lxc-ls</b> command to list the available containers on the system.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-lxc/">lxc</a></b>(7), <b><a href="/docs/linux/man/1-lxc-create/">lxc-create</a></b>(1), <b>lxc-copy</b>(1), <b><a href="/docs/linux/man/1-lxc-destroy/">lxc-destroy</a></b>(1), <b><a href="/docs/linux/man/1-lxc-start/">lxc-start</a></b>(1), <b><a href="/docs/linux/man/1-lxc-stop/">lxc-stop</a></b>(1), <b><a href="/docs/linux/man/1-lxc-execute/">lxc-execute</a></b>(1), <b><a href="/docs/linux/man/1-lxc-console/">lxc-console</a></b>(1), <b><a href="/docs/linux/man/1-lxc-monitor/">lxc-monitor</a></b>(1), <b><a href="/docs/linux/man/1-lxc-wait/">lxc-wait</a></b>(1), <b><a href="/docs/linux/man/1-lxc-cgroup/">lxc-cgroup</a></b>(1), <b><a href="/docs/linux/man/1-lxc-ls/">lxc-ls</a></b>(1), <b><a href="/docs/linux/man/1-lxc-info/">lxc-info</a></b>(1), <b><a href="/docs/linux/man/1-lxc-freeze/">lxc-freeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-unfreeze/">lxc-unfreeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-attach/">lxc-attach</a></b>(1), <b><a href="/docs/linux/man/5-lxc-conf/">lxc.conf</a></b>(5)</p>
