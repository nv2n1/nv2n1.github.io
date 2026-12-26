---

title: "lxc-snapshot(1)"
name: "lxc-snapshot"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxc-snapshot/"
description: "lxc-snapshot – Snapshot an existing container."
---

<p>lxc-snapshot – Snapshot an existing container.</p> <h2>SYNOPSIS</h2>
<pre><code>lxc-snapshot
{-n, --name name} [-c, --comment file]
lxc-snapshot
{-n, --name name} {-d, -destroy snapshot-name}
lxc-snapshot
{-n, --name name} {-L, --list } [-C, --showcomments ]
lxc-snapshot
{-n, --name name} {-r, -restore snapshot-name} [-N, --newname newname]</code></pre><h2>DESCRIPTION</h2>
<p><b>lxc-snapshot</b> creates, lists, and restores container snapshots.</p>
<p>Snapshots are stored as snapshotted containers under the container's configuration path. For instance, if the container's configuration path is <i>/var/lib/lxc</i> and the container is <i>c1</i>, then the first snapshot will be stored as container <i>snap0</i> under the path <i>/var/lib/lxc/c1/snaps</i>. If <i>/var/lib/lxcsnaps</i>, as used by LXC 1.0, already exists, then it will continue to be used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c,--comment </b><i>comment_file</i></dt> 
<dd>Associate the comment in <i>comment_file</i> with the newly created snapshot.</dd> 
<dt><b>-d,--destroy snapshot-name</b></dt> 
<dd>Destroy the named snapshot. If the named snapshot is ALL, then all snapshots will be destroyed.</dd> 
<dt><b>-L,--list </b></dt> 
<dd>List existing snapshots.</dd> 
<dt><b>-C,--showcomments </b></dt> 
<dd>Show snapshot comments in the snapshots listings.</dd> 
<dt><b>-r,--restore snapshot-name</b></dt> 
<dd>Restore the named snapshot, meaning a full new container is created which is a copy of the snapshot.</dd> 
<dt><b>-N, --newname</b></dt> 
<dd>When restoring a snapshot, the last optional argument if not given explicitly via <b>--newname</b> is the name to use for the restored container. If the newname is identical to the original name of the container, then the original container will be destroyed and the restored container will take its place. Note that deleting the original snapshot is not possible in the case of overlayfs or zfs backed snapshots.</dd>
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
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-lxc/">lxc</a></b>(7), <b><a href="/docs/linux/man/1-lxc-create/">lxc-create</a></b>(1), <b>lxc-copy</b>(1), <b><a href="/docs/linux/man/1-lxc-destroy/">lxc-destroy</a></b>(1), <b><a href="/docs/linux/man/1-lxc-start/">lxc-start</a></b>(1), <b><a href="/docs/linux/man/1-lxc-stop/">lxc-stop</a></b>(1), <b><a href="/docs/linux/man/1-lxc-execute/">lxc-execute</a></b>(1), <b><a href="/docs/linux/man/1-lxc-console/">lxc-console</a></b>(1), <b><a href="/docs/linux/man/1-lxc-monitor/">lxc-monitor</a></b>(1), <b><a href="/docs/linux/man/1-lxc-wait/">lxc-wait</a></b>(1), <b><a href="/docs/linux/man/1-lxc-cgroup/">lxc-cgroup</a></b>(1), <b><a href="/docs/linux/man/1-lxc-ls/">lxc-ls</a></b>(1), <b><a href="/docs/linux/man/1-lxc-info/">lxc-info</a></b>(1), <b><a href="/docs/linux/man/1-lxc-freeze/">lxc-freeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-unfreeze/">lxc-unfreeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-attach/">lxc-attach</a></b>(1), <b><a href="/docs/linux/man/5-lxc-conf/">lxc.conf</a></b>(5)</p>
