---
title: "containers-storage.conf(5)"
name: "containers-storage-conf"
section: "5"
letter: "c"
url: "/docs/linux/man/5-containers-storage-conf/"
description: "containers-storage.conf – Syntax of Container Storage configuration file"
---

<p>containers-storage.conf – Syntax of Container Storage configuration file</p>
 <h2>DESCRIPTION</h2>
<p>The STORAGE configuration file specifies all of the available container storage options for tools using shared container storage, but in a TOML format that can be more easily modified and versioned.</p>
 <h2>FORMAT</h2>
<p>The [TOML format][toml] is used as the encoding of the configuration file. Every option and subtable listed here is nested under a global &quot;storage&quot; table. No bare options are used. The format of TOML can be simplified to:</p>

<pre>[table]
option = value
[table.subtable1]
option = value
[table.subtable2]
option = value
</pre>
 <h2>STORAGE TABLE</h2>
<p>The <b>storage</b> table supports the following options:</p>

<p><b>driver</b>=&quot;&quot; <br/> Copy On Write (COW) container storage driver. Valid drivers are &quot;overlay&quot;, &quot;vfs&quot;, &quot;btrfs&quot;, and &quot;zfs&quot;. Some drivers (for example, &quot;zfs&quot; and &quot;btrfs&quot;) may not work if your kernel lacks support for the filesystem. Valid rootless drivers are &quot;btrfs&quot;, &quot;overlay&quot;, and &quot;vfs&quot;.</p>

<p><b>graphroot</b>=&quot;&quot; <br/> container storage graph dir (default: <b>/var/lib/containers/storage</b> or as rootless <b>$XDG_DATA_HOME/containers/storage</b>/<b>$HOME/.local/share/containers/storage</b> depending on if <b>$XDG_DATA_HOME</b> is set) Default directory to store all writable content created by container storage programs. The graphroot path supports environment variable substitutions (ie. <b>$HOME/containers/storage</b>). When changing the graphroot location on an SELINUX system, ensure the labeling matches the default locations labels with the following commands:</p>

<pre># semanage fcontext -a -e /var/lib/containers/storage /NEWSTORAGEPATH
# restorecon -R -v /NEWSTORAGEPATH
</pre>

<p>In rootless mode you would set</p>

<pre># semanage fcontext -a -e $HOME/.local/share/containers NEWSTORAGEPATH
$ restorecon -R -v /NEWSTORAGEPATH
</pre>

<p><b>rootless_storage_path</b>=&quot;&quot; <br/> Deprecated, use <b>graphroot</b> instead. To switch the paths for all the rootless users, put the config file with <b>graphroot</b> under the <b>storage.rootless.conf.d/</b> directory.</p>

<p><b>imagestore</b>=&quot;&quot; <br/> The image storage path (the default is assumed to be the same as <b>graphroot</b>). Path of the imagestore, which is different from <b>graphroot</b>. By default, images in the storage library are stored in the <b>graphroot</b>. If <b>imagestore</b> is provided, newly pulled images will be stored in the <b>imagestore</b> location. All other storage continues to be stored in the <b>graphroot</b>. When using the <b>overlay</b> driver, images previously stored in the <b>graphroot</b> remain accessible. Internally, the storage library mounts <b>graphroot</b> as an <b>additionalImageStore</b> to allow this behavior.</p>

<p>A common use case for the <b>imagestore</b> field is users who need to split filesystems in different partitions. The <b>imagestore</b> partition stores images and the <b>graphroot</b> partition stores container content created from the images.</p>

<p>Imagestore, if set, must be different from <b>graphroot</b>.</p>

<p><b>runroot</b>=&quot;&quot; <br/> container storage run dir (default: <b>/run/containers/storage</b> or as rootless <b>$XDG_RUNTIME_DIR/containers</b>/<b>/tmp/storage-run-$UID/containers</b> depending on if $XDG_RUNTIME_DIR is set) Default directory to store all temporary writable content created by container storage programs. This path should be on a tmpfs. The path supports environment variable substitutions (ie. <b>$HOME/containers/storage</b>).</p>

<p><b>driver_priority</b>=[] <br/> Priority list for the storage drivers that will be tested one after the other to pick the storage driver if it is not defined. The first storage driver in this list that can be used, will be picked as the new one and all subsequent ones will not be tried. If all drivers in this list are not viable, then <b>all</b> known drivers will be tried and the first working one will be picked. By default, the storage driver is set via the <b>driver</b> option. If it is not defined, then the best driver will be picked according to the current platform. This option allows you to override this internal priority list with a custom one to prefer certain drivers. Setting this option only has an effect if the local storage has not been initialized yet and the driver name is not set.</p>

<p><b>transient_store</b> = &quot;false&quot;|&quot;true&quot;</p>

<p>Transient store mode makes all container metadata be saved in temporary storage (i.e. runroot above). This is faster, but doesn't persist across reboots. Additional garbage collection must also be performed at boot-time, so this option should remain disabled in most configurations. (default: false)</p>
 <h3>STORAGE OPTIONS TABLE</h3>
<p>The <b>storage.options</b> table supports the following options:</p>

<p><b>additionalimagestores</b>=[] <br/> Paths to additional container image stores. Usually these are read/only and stored on remote network shares.</p>

<p><b>root-auto-userns-user</b>=&quot;&quot; <br/> Root-auto-userns-user is a user name which can be used to look up one or more UID/GID ranges in the /etc/subuid and /etc/subgid file. These ranges will be partitioned to containers configured to create automatically a user namespace. Containers configured to automatically create a user namespace can still overlap with containers having an explicit mapping set. This setting is ignored when running as rootless.</p>

<p><b>auto-userns-min-size</b>=1024 <br/> Auto-userns-min-size is the minimum size for a user namespace created automatically.</p>

<p><b>auto-userns-max-size</b>=65536 <br/> Auto-userns-max-size is the maximum size for a user namespace created automatically.</p>

<p><b>disable-volatile</b>=true <br/> If disable-volatile is set, then the &quot;volatile&quot; mount optimization is disabled for all the containers.</p>
 <h3>STORAGE PULL OPTIONS TABLE</h3>
<p>The <b>storage.options.pull_options</b> table supports the following keys:</p>

<p><b>enable_partial_images=&quot;true&quot;|&quot;false&quot;</b> <br/> Enable the &quot;zstd:chunked&quot; feature, which allows partial pulls, reusing <br/> content that already exists on the system. This is disabled by default, <br/> and must be explicitly enabled to be used. For more on zstd:chunked, see</p>
<p>⟨https://github.com/containers/storage/blob/main/docs/containers-storage-zstd-chunked.md⟩. <br/> This is a &quot;string bool&quot;: &quot;false&quot;|&quot;true&quot; (cannot be native TOML boolean)</p>

<p><b>use_hard_links=&quot;false&quot;|&quot;true&quot;</b> <br/> Tells containers/storage to use hard links rather then create new files in <br/> the image, if an identical file already existed in storage. <br/> This is a &quot;string bool&quot;: &quot;false&quot;|&quot;true&quot; (cannot be native TOML boolean)</p>

<p><b>ostree_repos=&quot;&quot;</b> <br/> Path to an ostree repository that might have <br/> previously pulled content which can be used when attempting to avoid <br/> pulling content from the container registry.</p>

<p><b>convert_images=&quot;false&quot;|&quot;true&quot;</b> <br/> If set to &quot;true&quot;, containers/storage will convert images that are <br/> not already in zstd:chunked format to that format before processing <br/> in order to take advantage of local deduplication and hard linking. <br/> It is an expensive operation so it is not enabled by default. <br/> This is a &quot;string bool&quot;: &quot;false&quot;|&quot;true&quot; (cannot be native TOML boolean)</p>

<p><b>insecure_allow_unpredictable_image_contents=&quot;false&quot;|&quot;true&quot;</b> <br/> This should <i>almost never</i> be set. <br/> It allows partial pulls of images without guaranteeing that &quot;partial <br/> pulls&quot; and non-partial pulls both result in consistent image contents. <br/> This allows pulling estargz images and early versions of zstd:chunked images; <br/> otherwise, these layers always use the traditional non-partial pull path.</p>

<p>This option should be enabled <i>extremely</i> rarely, only if <i>all</i> images that could <br/> EVER be conceivably pulled on this system are <i>guaranteed</i> (e.g. using a signature policy) <br/> to come from a build system trusted to never attack image integrity.</p>

<p>If this consistency enforcement were disabled, malicious images could be built <br/> in a way designed to evade other audit mechanisms, so presence of most other audit <br/> mechanisms is not a replacement for the above-mentioned need for all images to come <br/> from a trusted build system.</p>

<p>As a side effect, enabling this option will also make image IDs unpredictable <br/> (usually not equal to the traditional value matching the config digest).</p>

<p>This is a &quot;string bool&quot;: &quot;false&quot;|&quot;true&quot; (cannot be native TOML boolean)</p>
 <h3>STORAGE OPTIONS FOR BTRFS TABLE</h3>
<p>The <b>storage.options.btrfs</b> table supports the following options:</p>

<p><b>min_space</b>=&quot;&quot; <br/> Specifies the min space in a btrfs volume.</p>

<p><b>size</b>=&quot;&quot; <br/> Maximum size of a container image. This flag can be used to set quota on the size of container images. (format: [], where unit = b (bytes), k (kilobytes), m (megabytes), or g (gigabytes))</p>
 <h3>STORAGE OPTIONS FOR OVERLAY TABLE</h3>
<p>The <b>storage.options.overlay</b> table supports the following options:</p>

<p><b>ignore_chown_errors</b> = &quot;false&quot; <br/> ignore_chown_errors can be set to allow a non privileged user running with a single UID within a user namespace to run containers. The user can pull and use any image even those with multiple uids. Note multiple UIDs will be squashed down to the default uid in the container. These images will have no separation between the users in the container. (default: &quot;false&quot;) <br/> This is a &quot;string bool&quot;: &quot;false&quot;|&quot;true&quot; (cannot be native TOML boolean)</p>

<p><b>inodes</b>=&quot;&quot; <br/> Maximum inodes in a read/write layer. This flag can be used to set a quota on the inodes allocated for a read/write layer of a container.</p>

<p><b>force_mask</b> = &quot;0000|shared|private&quot; <br/> ForceMask specifies the permissions mask that is used for new files and directories. The values &quot;shared&quot; and &quot;private&quot; are accepted. (default: &quot;&quot;). Octal permission masks are also accepted.</p>
<ul> <li>``: Not set All files/directories, get set with the permissions identified within the image.</li> <li><b>private</b>: it is equivalent to 0700. All files/directories get set with 0700 permissions. The owner has rwx access to the files. No other users on the system can access the files. This setting could be used with networked based home directories.</li> <li><b>shared</b>: it is equivalent to 0755. The owner has rwx access to the files and everyone else can read, access and execute them. This setting is useful for sharing containers storage with other users. For instance, a storage owned by root could be shared to rootless users as an additional store. NOTE: All files within the image are made readable and executable by any user on the system. Even /etc/shadow within your image is now readable by any user.  </li>
</ul>
<p><b>OCTAL</b>: Users can experiment with other OCTAL Permissions.</p>

<p>Note: The force_mask Flag is an experimental feature, it could change in the future. When &quot;force_mask&quot; is set the original permission mask is stored in the &quot;user.containers.override_stat&quot; xattr and the &quot;mount_program&quot; option must be specified. Mount programs like &quot;/usr/bin/fuse-overlayfs&quot; present the extended attribute permissions to processes within containers rather than the &quot;force_mask&quot; permissions.</p>

<p><b>mount_program</b>=&quot;&quot; <br/> Specifies the path to a custom program to use instead of using kernel defaults for mounting the file system. In rootless mode, without the CAP_SYS_ADMIN capability, many kernels prevent mounting of overlay file systems, requiring you to specify a mount_program. The mount_program option is also required on systems where the underlying storage is btrfs, zfs, overlay, or ecryptfs based file systems. <br/> mount_program = &quot;/usr/bin/fuse-overlayfs&quot;</p>

<p><b>mountopt</b>=&quot;&quot; <br/> Comma separated list of default options to be used to mount container images. Suggested value &quot;nodev&quot;. Mount options are documented in the <a href="/docs/linux/man/8-mount/">mount</a>(8) man page.</p>

<p><b>skip_mount_home=&quot;false&quot;</b> <br/> Tell storage drivers to not create a PRIVATE bind mount on their home directory. <br/> This is a &quot;string bool&quot;: &quot;false&quot;|&quot;true&quot; (cannot be native TOML boolean)</p>

<p><b>size</b>=&quot;&quot; <br/> Maximum size of a read/write layer. This flag can be used to set quota on the size of a read/write layer of a container. (format: [], where unit = b (bytes), k (kilobytes), m (megabytes), or g (gigabytes))</p>

<p><b>use_composefs</b> = &quot;false&quot; <br/> Use ComposeFS to mount the data layers image. ComposeFS support is experimental and not recommended for production use. <br/> This is a &quot;string bool&quot;: &quot;false&quot;|&quot;true&quot; (cannot be native TOML boolean)</p>

<p><b>sync</b>=&quot;none|filesystem&quot; <br/> Filesystem synchronization mode for layer creation. (default: &quot;none&quot;)</p>
<ul> <li><b>none</b>: No synchronization. Layer operations complete without calling syncfs().</li> <li><b>filesystem</b>: Sync before completion. Flush all pending writes to the file system before marking the layer as present. This helps prevent data corruption if the system crashes or loses power during layer operations.  </li>
</ul> <h3>STORAGE OPTIONS FOR VFS TABLE</h3>
<p>The <b>storage.options.vfs</b> table supports the following options:</p>

<p><b>ignore_chown_errors</b> = &quot;false&quot; <br/> ignore_chown_errors can be set to allow a non privileged user running with a single UID within a user namespace to run containers. The user can pull and use any image even those with multiple uids. Note multiple UIDs will be squashed down to the default uid in the container. These images will have no separation between the users in the container. <br/> This is a &quot;string bool&quot;: &quot;false&quot;|&quot;true&quot; (cannot be native TOML boolean)</p>

<p><b>sync</b>=&quot;none|filesystem&quot; <br/> Filesystem synchronization mode for layer creation. (default: &quot;none&quot;)</p>
<ul> <li><b>none</b>: No synchronization. Layer operations complete without calling syncfs().</li> <li><b>filesystem</b>: Sync before completion. Flush all pending writes to the file system before marking the layer as present. This helps prevent data corruption if the system crashes or loses power during layer operations.  </li>
</ul> <h3>STORAGE OPTIONS FOR ZFS TABLE</h3>
<p>The <b>storage.options.zfs</b> table supports the following options:</p>

<p><b>fsname</b>=&quot;&quot; <br/> File System name for the zfs driver</p>

<p><b>mountopt</b>=&quot;&quot; <br/> Comma separated list of default options to be used to mount container images. Suggested value &quot;nodev&quot;. Mount options are documented in the <a href="/docs/linux/man/8-mount/">mount</a>(8) man page.</p>

<p><b>size</b>=&quot;&quot; <br/> Maximum size of a container image. This flag can be used to set quota on the size of container images. (format: [], where unit = b (bytes), k (kilobytes), m (megabytes), or g (gigabytes))</p>
 <h2>SELINUX LABELING</h2>
<p>When running on an SELinux system, if you move the containers storage graphroot directory, you must make sure the labeling is correct.</p>

<p>Tell SELinux about the new containers storage by setting up an equivalence record. This tells SELinux to label content under the new path, as if it was stored under <b>/var/lib/containers/storage</b>.</p>

<pre>semanage fcontext -a -e /var/lib/containers NEWSTORAGEPATH
restorecon -R -v NEWSTORAGEPATH
</pre>

<p>In rootless mode, you would set</p>

<pre>semanage fcontext -a -e $HOME/.local/share/containers NEWSTORAGEPATH
restorecon -R -v NEWSTORAGEPATH
</pre>

<p>The semanage command above tells SELinux to setup the default labeling of <b>NEWSTORAGEPATH</b> to match <b>/var/lib/containers</b>. The <b>restorecon</b> command tells SELinux to apply the labels to the actual content.</p>

<p>Now all new content created in these directories will automatically be created with the correct label.</p>
 <h2>QUOTAS</h2>
<p>Container storage implements <b>XFS project quota controls</b> for overlay storage containers and volumes. The directory used to store the containers must be an <b>XFS</b> file system and be mounted with the <b>pquota</b> option.</p>

<p>Example /etc/fstab entry:</p>

<pre>/dev/podman/podman-var /var xfs defaults,x-systemd.device-timeout=0,pquota 1 2
</pre>

<p>Container storage generates project ids for each container and builtin volume, but these project ids need to be unique for the XFS file system.</p>

<p>The xfs_quota tool can be used to assign a project id to the storage driver directory, e.g.:</p>

<pre>echo 100000:/var/lib/containers/storage/overlay &gt;&gt; /etc/projects
echo 200000:/var/lib/containers/storage/volumes &gt;&gt; /etc/projects
echo storage:100000 &gt;&gt; /etc/projid
echo volumes:200000 &gt;&gt; /etc/projid
xfs_quota -x -c 'project -s storage volumes' /&lt;xfs mount point&gt;
</pre>

<p>In the example above, the storage directory project id will be used as a &quot;start offset&quot; and all containers will be assigned larger project ids (e.g. &gt;= 100000). Then the volumes directory project id will be used as a &quot;start offset&quot; and all volumes will be assigned larger project ids (e.g. &gt;= 200000). This is a way to prevent xfs_quota management from conflicting with containers/storage.</p>
 <h2>FILES</h2>
<p>The following search locations are used:</p>
<ul> <li><b>/usr/share/containers/storage.conf</b></li> <li><b>/usr/share/containers/storage.conf.d/</b></li> <li><b>/usr/share/containers/storage.rootful.conf.d/</b> (only when UID == 0)</li> <li><b>/usr/share/containers/storage.rootless.conf.d/</b> (only when UID &gt; 0)</li> <li><b>/usr/share/containers/storage.rootless.conf.d/&lt;UID&gt;/</b> (only when UID &gt; 0)</li> <li><b>/etc/containers/storage.conf</b></li> <li><b>/etc/containers/storage.conf.d/</b></li> <li><b>/etc/containers/storage.rootful.conf.d/</b> (only when UID == 0)</li> <li><b>/etc/containers/storage.rootless.conf.d/</b> (only when UID &gt; 0)</li> <li><b>/etc/containers/storage.rootless.conf.d/&lt;UID&gt;/</b> (only when UID &gt; 0)</li> <li><b>$XDG_CONFIG_HOME/containers/storage.conf</b> or if <b>$XDG_CONFIG_HOME</b> is unset then <b>$HOME/.config/containers/storage.conf</b></li> <li><b>$XDG_CONFIG_HOME/containers/storage.conf.d/</b> or if <b>$XDG_CONFIG_HOME</b> is unset then <b>$HOME/.config/containers/storage.conf.d/</b>  </li>
</ul>
<p>See <b>containers-config(5)</b> for a more detailed description on how the files are loaded.</p>

<p>/etc/projects - XFS persistent project root definition /etc/projid - XFS project name mapping file</p>
 <h2>SEE ALSO</h2>
<p><b>containers-config(5)</b>, <b><a href="/docs/linux/man/8-semanage/">semanage</a>(8)</b>, <b><a href="/docs/linux/man/8-restorecon/">restorecon</a>(8)</b>, <b><a href="/docs/linux/man/8-mount/">mount</a>(8)</b>, <b>fuse-overlayfs(1)</b>, <b><a href="/docs/linux/man/8-xfs_quota/">xfs_quota</a>(8)</b>, <b><a href="/docs/linux/man/5-projects/">projects</a>(5)</b>, <b><a href="/docs/linux/man/5-projid/">projid</a>(5)</b></p>
 <h2>HISTORY</h2>
<p>May 2017, Originally compiled by Dan Walsh dwalsh@redhat.com ⟨mailto:dwalsh@redhat.com⟩ Format copied from crio.conf man page created by Aleksa Sarai asarai@suse.de ⟨mailto:asarai@suse.de⟩</p>
