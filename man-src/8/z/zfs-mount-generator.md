---
title: "zfs-mount-generator(8)"
name: "zfs-mount-generator"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs-mount-generator/"
description: "zfs-mount-generator – generates systemd mount units for ZFS"
---

<p>zfs-mount-generator – generates systemd mount units for ZFS</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/systemd/system-generators/zfs-mount-generator</code></pre><h2>DESCRIPTION</h2>
<p>zfs-mount-generator implements the <b>Generators Specification</b> of <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), and is called during early boot to generate <b><a href="/docs/linux/man/5-systemd-mount/">systemd.mount</a></b>(5) units for automatically mounted datasets. Mount ordering and dependencies are created for all tracked pools (see below).</p>
 <h3>ENCRYPTION KEYS</h3>
<p>If the dataset is an encryption root, a service that loads the associated key (either from file or through a <b><a href="/docs/linux/man/1-systemd-ask-password/">systemd-ask-password</a></b>(1) prompt) will be created. This service <b>RequiresMountsFor</b> the path of the key (if file-based) and also copies the mount unit's <b>After</b>, <b>Before</b> and Additionally, unless the logical flag is set, the mount unit gains a reverse-dependency for of strength Because ZFS pools may not be available very early in the boot process, information on ZFS mountpoints must be stored separately. The output of the command</p>

<p>zfs list -H -o name,mountpoint,canmount,atime,relatime,devices,exec,readonly,setuid,nbmand,encroot,keylocation,org.openzfs.systemd:requires,org.openzfs.systemd:requires-mounts-for,org.openzfs.systemd:before,org.openzfs.systemd:after,org.openzfs.systemd:wanted-by,org.openzfs.systemd:required-by,org.openzfs.systemd:nofail,org.openzfs.systemd:ignore</p> <p>for datasets that should be mounted by systemd, should be kept separate from the pool, at</p>

<p>/etc/zfs/zfs-list.cache/<i>POOLNAME</i></p>
<p>The cache file, if writeable, will be kept synchronized with the pool state by the ZEDLET</p>

<p>history_event-zfs-list-cacher.sh .</p> <h3>PROPERTIES</h3>
<p>The behavior of the generator script can be influenced by the following dataset properties:</p>

<dl> 
<dt><b>canmount</b>=<b>on</b>|<b>off</b>|<b>noauto</b></dt> 
<dd>If a dataset has <b>mountpoint</b> set and <b>canmount</b> is not <b>off</b>, a mount unit will be generated. Additionally, if <b>canmount</b> is <b>on</b>, <b>local-fs.target</b> will gain a dependency on the mount unit. <p>This behavior is equal to the <b>auto</b> and <b>noauto</b> legacy mount options, see <b><a href="/docs/linux/man/5-systemd-mount/">systemd.mount</a></b>(5).</p> <p>Encryption roots always generate a key-load service, even for <b>canmount=off</b>.</p> </dd> 
<dt><b>org.openzfs.systemd:requires-mounts-for</b>=<b><i>path</i>...</b></dt> 
<dd>Space-separated list of mountpoints to require to be mounted for this mount unit</dd> 
<dt><b>org.openzfs.systemd:before</b>=<b><i>unit</i>...</b></dt> 
<dd>The mount unit and associated key-load service will be ordered before this space-separated list of units.</dd> 
<dt><b>org.openzfs.systemd:after</b>=<b><i>unit</i>...</b></dt> 
<dd>The mount unit and associated key-load service will be ordered after this space-separated list of units.</dd> 
<dt><b>org.openzfs.systemd:wanted-by</b>=<b><i>unit</i>...</b></dt> 
<dd>Space-separated list of units that will gain a <b>Wants</b> dependency on this mount unit. Setting this property implies <b>noauto</b>.</dd> 
<dt><b>org.openzfs.systemd:required-by</b>=<b><i>unit</i>...</b></dt> 
<dd>Space-separated list of units that will gain a <b>Requires</b> dependency on this mount unit. Setting this property implies <b>noauto</b>.</dd> 
<dt><b>org.openzfs.systemd:nofail</b>=<b>unset</b>|<b>on</b>|<b>off</b></dt> 
<dd>Toggles between a <b>Wants</b> and <b>Requires</b> type of dependency between the mount unit and <b>local-fs.target</b>, if <b>noauto</b> isn't set or implied. <p><b>on</b>: Mount will be <b>WantedBy</b> local-fs.target</p> <p><b>off</b>: Mount will be <b>Before</b> and <b>RequiredBy</b> local-fs.target</p> <p><b>unset</b>: Mount will be <b>Before</b> and <b>WantedBy</b> local-fs.target</p> </dd> 
<dt><b>org.openzfs.systemd:ignore</b>=<b>on</b>|<b>off</b></dt> 
<dd>If set to <b>on</b>, do not generate a mount unit for this dataset. <p>See also <b><a href="/docs/linux/man/5-systemd-mount/">systemd.mount</a></b>(5)</p>  </dd>
</dl> <h2>EXAMPLE</h2>
<p>To begin, enable tracking for the pool:</p>

<p>touch /etc/zfs/zfs-list.cache/<i>POOLNAME</i></p>
<p>Then, enable the tracking ZEDLET:</p>

<p>ln -s &quot;/usr/lib/zfs-linux/zed.d/history_event-zfs-list-cacher.sh&quot; &quot;/etc/zfs/zed.d&quot;</p><p>systemctl enable zfs-zed.service</p>
<p>systemctl restart zfs-zed.service</p> <p>Force the running of the ZEDLET by setting a monitored property, e.g. <b>canmount</b>, for at least one dataset in the pool:</p>

<p>zfs set canmount=on <i>DATASET</i></p>
<p>This forces an update to the stale cache file.</p>
<p>To test the generator output, run</p>

<p>/usr/lib/systemd/system-generators/zfs-mount-generator /tmp/zfs-mount-generator . .</p>
<p>This will generate units and dependencies in <i>/tmp/zfs-mount-generator</i> for you to inspect them. The second and third argument are ignored.</p>
<p>If you're satisfied with the generated units, instruct systemd to re-run all generators:</p>

<p>systemctl daemon-reload</p>

 <h2>SEE ALSO</h2>
<p><b>zfs</b>(5) <b>zfs-events</b>(5) <b>zed</b>(8) <b>zpool</b>(5) <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) <b><a href="/docs/linux/man/5-systemd-target/">systemd.target</a></b>(5) <b><a href="/docs/linux/man/7-systemd-special/">systemd.special</a></b>(7) <b>systemd.mount</b>(7)</p>
