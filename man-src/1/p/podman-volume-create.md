---
title: "podman-volume-create(1)"
name: "podman-volume-create"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-volume-create/"
description: "podman-volume-create – Create a new volume"
---

<p>podman-volume-create – Create a new volume</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman volume create [options] [name]</code></pre><h2>DESCRIPTION</h2>
<p>Creates an empty volume and prepares it to be used by containers. The volume can be created with a specific name, if a name is not given a random name is generated. You can add metadata to the volume by using the <b>--label</b> flag and driver options can be set using the <b>--opt</b> flag.</p>
 <h2>OPTIONS</h2> <h3><b>--driver</b>, <b>-d</b>=<i>driver</i></h3>
<p>Specify the volume driver name (default <b>local</b>). There are two drivers supported by Podman itself: <b>local</b> and <b>image</b>.</p>

<p>The <b>local</b> driver uses a directory on disk as the backend by default, but can also use the <b><a href="/docs/linux/man/8-mount/">mount</a>(8)</b> command to mount a filesystem as the volume if <b>--opt</b> is specified.</p>

<p>The <b>image</b> driver uses an image as the backing store of for the volume. An overlay filesystem is created, which allows changes to the volume to be committed as a new layer on top of the image.</p>

<p>Using a value other than <b>local</b> or <b>image</b>, Podman attempts to create the volume using a volume plugin with the given name. Such plugins must be defined in the <b>volume_plugins</b> section of the <b>containers.conf(5)</b> configuration file.</p>
 <h3><b>--gid</b>=<i>gid</i></h3>
<p>Set the GID that the volume will be created as. Differently than <b>--opt o=gid=*gid*</b>, the specified value is not passed to the mount operation. The specified GID will own the volume's mount point directory and affects the volume chown operation.</p>
 <h3><b>--help</b></h3>
<p>Print usage statement</p>
 <h3><b>--ignore</b></h3>
<p>Don't fail if the named volume already exists, instead just print the name. Note that the new options are not applied to the existing volume.</p>
 <h3><b>--label</b>, <b>-l</b>=<i>label</i></h3>
<p>Set metadata for a volume (e.g., --label mykey=value).</p>
 <h3><b>--opt</b>, <b>-o</b>=<i>option</i></h3>
<p>Set driver specific options. For the default driver, <b>local</b>, this allows a volume to be configured to mount a filesystem on the host.</p>

<p>For the <b>local</b> driver the following options are supported: <b>type</b>, <b>device</b>, <b>o</b>, and <b>[no]copy</b>.</p>
<ul> <li>The <b>type</b> option sets the type of the filesystem to be mounted, and is equivalent to the <b>-t</b> flag to <b><a href="/docs/linux/man/8-mount/">mount</a>(8)</b>.</li> <li>The <b>device</b> option sets the device to be mounted, and is equivalent to the <b>device</b> argument to <b><a href="/docs/linux/man/8-mount/">mount</a>(8)</b>.</li> <li>The <b>copy</b> option enables copying files from the container image path where the mount is created to the newly created volume on the first run. <b>copy</b> is the default.  </li>
</ul>
<p>The <b>o</b> option sets options for the mount, and is equivalent to the filesystem options (also <b>-o</b>) passed to <b><a href="/docs/linux/man/8-mount/">mount</a>(8)</b> with the following exceptions:</p>
<ul> <li>The <b>o</b> option supports <b>uid</b> and <b>gid</b> options to set the UID and GID of the created volume that are not normally supported by <b><a href="/docs/linux/man/8-mount/">mount</a>(8)</b>.</li> <li>The <b>o</b> option supports the <b>size</b> option to set the maximum size of the created volume, the <b>inodes</b> option to set the maximum number of inodes for the volume, and <b>noquota</b> to completely disable quota support even for tracking of disk usage. The <b>size</b> option is supported on the &quot;tmpfs&quot; and &quot;xfs[note]&quot; file systems. The <b>inodes</b> option is supported on the &quot;xfs[note]&quot; file systems. Note: xfs filesystems must be mounted with the <b>prjquota</b> flag described in the <b><a href="/docs/linux/man/8-xfs_quota/">xfs_quota</a>(8)</b> man page. Podman will throw an error if they're not.</li> <li>The <b>o</b> option supports using volume options other than the UID/GID options with the <b>local</b> driver and requires root privileges.</li> <li>The <b>o</b> options supports the <b>timeout</b> option which allows users to set a driver specific timeout in seconds before volume creation fails. For example, <b>--opt=o=timeout=10</b> sets a driver timeout of 10 seconds.  </li>
</ul>
<p><b></b><i>Note</i><b></b><i> Do not confuse the </i><b>--opt,-o</b> create option with the <b>-o</b> mount option. For example, with <b>podman volume create</b>, use <b>-o=o=uid=1000</b> <i>not</i> <b>-o=uid=1000</b>.</p>

<p>For the <b>image</b> driver, the only supported option is <b>image</b>, which specifies the image the volume is based on. This option is mandatory when using the <b>image</b> driver.</p>

<p>When not using the <b>local</b> and <b>image</b> drivers, the given options are passed directly to the volume plugin. In this case, supported options are dictated by the plugin in question, not Podman.</p>
 <h3><b>--uid</b>=<i>uid</i></h3>
<p>Set the UID that the volume will be created as. Differently than <b>--opt o=uid=*uid*</b>, the specified value is not passed to the mount operation. The specified UID will own the volume's mount point directory and affects the volume chown operation.</p>
 <h2>QUOTAS</h2>
<p><b>podman volume create</b> uses <b>XFS project quota controls</b> for controlling the size and the number of inodes of builtin volumes. The directory used to store the volumes must be an <b>XFS</b> file system and be mounted with the <b>pquota</b> option.</p>

<p>Example /etc/fstab entry:</p>

<pre>/dev/podman/podman-var /var xfs defaults,x-systemd.device-timeout=0,pquota 1 2
</pre>

<p>Podman generates project IDs for each builtin volume, but these project IDs need to be unique for the XFS file system. These project IDs by default are generated randomly, with a potential for overlap with other quotas on the same file system.</p>

<p>The xfs_quota tool can be used to assign a project ID to the storage driver directory, e.g.:</p>

<pre>echo 100000:/var/lib/containers/storage/overlay &gt;&gt; /etc/projects
echo 200000:/var/lib/containers/storage/volumes &gt;&gt; /etc/projects
echo storage:100000 &gt;&gt; /etc/projid
echo volumes:200000 &gt;&gt; /etc/projid
xfs_quota -x -c 'project -s storage volumes' /&lt;xfs mount point&gt;
</pre>

<p>In the example above we are configuring the overlay storage driver for newly created containers as well as volumes to use project IDs with a <b>start offset</b>. All containers are assigned larger project IDs (e.g. &gt;= 100000). All volume assigned project IDs larger project IDs starting with 200000. This prevents xfs_quota management conflicts with containers/storage.</p>
 <h2>EXAMPLES</h2>
<p>Create empty volume.</p>

<pre>$ podman volume create
</pre>

<p>Create empty named volume.</p>

<pre>$ podman volume create myvol
</pre>

<p>Create empty named volume with specified label.</p>

<pre>$ podman volume create --label foo=bar myvol
</pre>

<p>Create tmpfs named volume with specified size and mount options.</p>

<pre># podman volume create --opt device=tmpfs --opt type=tmpfs --opt o=size=2M,nodev,noexec myvol
</pre>

<p>Create tmpfs named volume testvol with specified options.</p>

<pre># podman volume create --opt device=tmpfs --opt type=tmpfs --opt o=uid=1000,gid=1000 testvol
</pre>

<p>Create volume overriding the owner UID and GID.</p>

<pre># podman volume create --uid 1000 --gid 1000 myvol
</pre>

<p>Create image named volume using the specified local image in containers/storage.</p>

<pre># podman volume create --driver image --opt image=fedora:latest fedoraVol
</pre>
 <h2>MOUNT EXAMPLES</h2>
<p><b>podman volume create</b> allows the <b>type</b>, <b>device</b>, and <b>o</b> options to be passed to <b><a href="/docs/linux/man/8-mount/">mount</a>(8)</b> when using the <b>local</b> driver.</p>
 <h2>s3fs-fuse</h2>
<p>s3fs-fuse or just <b>s3fs</b>, is a fuse filesystem that allows s3 prefixes to be mounted as filesystem mounts.</p>

<p><b>Installing:</b></p>

<pre>$ doas dnf install s3fs-fuse
</pre>

<p><b>Simple usage:</b></p>

<pre>$ s3fs --help
$ s3fs -o use_xattr,endpoint=aq-central-1 bucket:/prefix /mnt
</pre>

<p><b>Equivalent through </b><b><a href="/docs/linux/man/8-mount/">mount</a>(8)</b><b></b></p>

<pre>$ mount -t fuse.s3fs -o use_xattr,endpoint=aq-central-1 bucket:/prefix /mnt
</pre>

<p><b>Equivalent through </b><b>podman volume create</b><b></b></p>

<pre>$ podman volume create s3fs-fuse-volume -o type=fuse.s3fs -o device=bucket:/prefix -o o=use_xattr,endpoint=aq-central-1
</pre>

<p><b>The volume can then be mounted in a container with</b></p>

<pre>$ podman run -v s3fs-fuse-volume:/s3:z --rm -it fedora:latest
</pre>

<p>Please see the available options on their wiki.</p>
 <h3>Using with other container users</h3>
<p>The above example works because the volume is mounted as the host user and inside the container <b>root</b> is mapped to the user in the host.</p>

<p>If the mount is accessed by a different user inside the container, a &quot;Permission denied&quot; error will be raised.</p>

<pre>$ podman run --user bin:bin -v s3fs-fuse-volume:/s3:z,U --rm -it fedora:latest
$ ls /s3
# ls: /s3: Permission denied
</pre>

<p>In FUSE-land, mounts are protected for the user who mounted them; specify the <b>allow_other</b> mount option if other users need access. &gt; Note: This will remove the normal fuse security measures on the mount point, after which, the normal filesystem permissions will have to protect it</p>

<pre>$ podman volume create s3fs-fuse-other-volume -o type=fuse.s3fs -o device=bucket:/prefix -o o=allow_other,use_xattr,endpoint=aq-central-1
$ podman run --user bin:bin -v s3fs-fuse-volume:/s3:z,U --rm -it fedora:latest
$ ls /s3
</pre>
 <h3>The Prefix must exist</h3>
<p><b>s3fs</b> will fail to mount if the prefix does not exist in the bucket.</p>

<p>Create a s3-directory by putting an empty object at the desired <b>prefix/</b> key</p>

<pre>$ aws s3api put-object --bucket bucket --key prefix/
</pre>

<p>If performance is the priority, please check out the more performant goofys.</p>

 
<p>FUSE filesystems exist for Google Cloud Storage and Azure Blob Storage</p>
  <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>containers.conf(5)</b>, <b>podman-volume(1)</b>, <b><a href="/docs/linux/man/8-mount/">mount</a>(8)</b>, <b><a href="/docs/linux/man/8-xfs_quota/">xfs_quota</a>(8)</b>, <b><a href="/docs/linux/man/8-xfs_quota/">xfs_quota</a>(8)</b>, <b><a href="/docs/linux/man/5-projects/">projects</a>(5)</b>, <b><a href="/docs/linux/man/5-projid/">projid</a>(5)</b></p>
 <h2>HISTORY</h2>
<p>January 2020, updated with information on volume plugins by Matthew Heon mheon@redhat.com ⟨mailto:mheon@redhat.com⟩ November 2018, Originally compiled by Urvashi Mohnani umohnani@redhat.com ⟨mailto:umohnani@redhat.com⟩</p>
