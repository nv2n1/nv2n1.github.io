---
title: "runc-restore(8)"
name: "runc-restore"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runc-restore/"
description: "runc-restore – restore a container from a previous checkpoint"
---

<p><b>runc-restore</b> - restore a container from a previous checkpoint</p>

 <h2>SYNOPSIS</h2>
<pre><code>runc restore [option ...] container-id</code></pre><h2>DESCRIPTION</h2>
<p>Restores the container instance from a previously performed <b>runc checkpoint</b>.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--console-socket</b> <i>path</i></dt> 
<dd>Path to an <b>AF_UNIX</b> socket which will receive a file descriptor referencing the master end of the console's pseudoterminal. See docs/terminals ⟨https://github.com/opencontainers/runc/blob/master/docs/terminals.md⟩.  </dd> 
<dt><b>--image-path</b> <i>path</i></dt> 
<dd>Set path to get criu image files to restore from.  </dd> 
<dt><b>--work-path</b> <i>path</i></dt> 
<dd>Set path for saving criu work files and logs. The default is to reuse the image files directory.  </dd> 
<dt><b>--tcp-established</b></dt> 
<dd>Allow checkpoint/restore of established TCP connections. See criu --tcp-establised option ⟨https://criu.org/CLI/opt/--tcp-established⟩.  </dd> 
<dt><b>--ext-unix-sk</b></dt> 
<dd>Allow checkpoint/restore of external unix sockets. See criu --ext-unix-sk option ⟨https://criu.org/CLI/opt/--ext-unix-sk⟩.  </dd> 
<dt><b>--shell-job</b></dt> 
<dd>Allow checkpoint/restore of shell jobs.  </dd> 
<dt><b>--file-locks</b></dt> 
<dd>Allow checkpoint/restore of file locks. See criu --file-locks option ⟨https://criu.org/CLI/opt/--file-locks⟩.  </dd> 
<dt><b>--manage-cgroups-mode</b> <b>soft</b>|<b>full</b>|<b>strict</b>|<b>ignore</b>.</dt> 
<dd>Cgroups mode. Default is <b>soft</b>. See criu --manage-cgroups option ⟨https://criu.org/CLI/opt/--manage-cgroups⟩. <p>In particular, to restore the container into a different cgroup, <b>--manage-cgroups-mode ignore</b> must be used during both <b>checkpoint</b> and <b>restore</b>, and the _container<i>id</i> (or <b>cgroupsPath</b> property in OCI config, if set) must be changed.</p>  </dd> 
<dt><b>--bundle</b>|<b>-b</b> <i>path</i></dt> 
<dd>Path to the root of the bundle directory. Default is current directory.  </dd> 
<dt><b>--detach</b>|<b>-d</b></dt> 
<dd>Detach from the container's process.  </dd> 
<dt><b>--pid-file</b> <i>path</i></dt> 
<dd>Specify the file to write the initial container process' PID to.  </dd> 
<dt><b>--no-subreaper</b></dt> 
<dd>Disable the use of the subreaper used to reap reparented processes.  </dd> 
<dt><b>--no-pivot</b></dt> 
<dd>Do not use pivot root to jail process inside rootfs. This should not be used except in exceptional circumstances, and may be unsafe from the security standpoint.  </dd> 
<dt><b>--empty-ns</b> <i>namespace</i></dt> 
<dd>Create a <i>namespace</i>, but don't restore its properties. See criu --empty-ns option ⟨https://criu.org/CLI/opt/--empty-ns⟩.  </dd> 
<dt><b>--auto-dedup</b></dt> 
<dd>Enable auto deduplication of memory images. See criu --auto-dedup option ⟨https://criu.org/CLI/opt/--auto-dedup⟩.  </dd> 
<dt><b>--lazy-pages</b></dt> 
<dd>Use lazy migration mechanism. This requires a running <b>criu lazy-pages</b> daemon. See criu --lazy-pages option ⟨https://criu.org/CLI/opt/--lazy-pages⟩.  </dd> 
<dt><b>--lsm-profile</b> <i>type</i>:<i>label</i></dt> 
<dd>Specify an LSM profile to be used during restore. Here <i>type</i> can either be <b>apparamor</b> or <b>selinux</b>, and <i>label</i> is a valid LSM label. For example, <b>--lsm-profile &quot;selinux:system_u:system_r:container_t:s0:c82,c137&quot;</b>. By default, the checkpointed LSM profile is used upon restore.  </dd> 
<dt><b>--lsm-mount-context</b> <i>context</i></dt> 
<dd>Specify an LSM mount context to be used during restore. Only mounts with an existing context will have their context replaced. With this option it is possible to change SELinux mount options. Instead of mounting with the checkpointed context, the specified <i>context</i> will be used. For example, <b>--lsm-mount-context &quot;system_u:object_r:container_file_t:s0:c82,c137&quot;</b>.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-criu/">criu</a></b>(8), <b><a href="/docs/linux/man/8-runc-checkpoint/">runc-checkpoint</a></b>(8), <b><a href="/docs/linux/man/8-runc/">runc</a></b>(8).</p>
