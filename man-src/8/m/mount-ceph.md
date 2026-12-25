---
title: "mount.ceph(8)"
name: "mount-ceph"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mount-ceph/"
description: "mount.ceph – mount a Ceph file system"
---

<p>mount.ceph – mount a Ceph file system</p> <h2>SYNOPSIS</h2>
<pre><code>mount.ceph name*@*fsid.*fs_name*=/[subdir] dir [-o options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>mount.ceph</b> is a helper for mounting the Ceph file system on a Linux host. It serves to resolve monitor hostname(s) into IP addresses and read authentication keys from disk; the Linux kernel client component does most of the real work. To mount a Ceph file system use:</p> 
<pre>mount.ceph name@07fe3187-00d9-42a3-814b-72a4d5e7d5be.fs_name=/ /mnt/mycephfs -o mon_addr=1.2.3.4
</pre>
<p>where &quot;name&quot; is the RADOS client name (referred to hereafter as &quot;RADOS user&quot;, and meaning any individual or system actor such as an application).</p>
<p>Mount helper can fill in the cluster FSID by reading the ceph configuration file. Its recommended to call the mount helper via <a href="/docs/linux/man/8-mount/">mount</a>(8) as per:</p> 
<pre>mount -t ceph name@.fs_name=/ /mnt/mycephfs -o mon_addr=1.2.3.4
</pre>
<p>Note that the dot <b>.</b> still needs to be a part of the device string in this case.</p>
<p>The first argument is the device part of the mount command. It includes the RADOS user for authentication, the file system name and a path within CephFS that will be mounted at the mount point.</p>
<p>Monitor addresses can be passed using <b>mon_addr</b> mount option. Multiple monitor addresses can be passed by separating addresses with a slash (<i>/</i>). Only one monitor is needed to mount successfully; the client will learn about all monitors from any responsive monitor. However, it is a good idea to specify more than one in case the one happens to be down at the time of mount. Monitor addresses takes the form ip_address[:port]. If the port is not specified, the Ceph default of 6789 is assumed.</p>
<p>If monitor addresses are not specified, then <b>mount.ceph</b> will attempt to determine monitor addresses using local configuration files and/or DNS SRV records. In similar way, if authentication is enabled on Ceph cluster (which is done using CephX) and options <b>secret</b> and <b>secretfile</b> are not specified in the command, the mount helper will spawn a child process that will use the standard Ceph library routines to find a keyring and fetch the secret from it (including the monitor address and FSID if those not specified).</p>
<p>A sub-directory of the file system can be mounted by specifying the (absolute) path to the sub-directory right after &quot;=&quot; in the device part of the mount command.</p>
<p>Mount helper application conventions dictate that the first two options are device to be mounted and the mount point for that device. Options must be passed only after these fixed arguments.</p> <h2>OPTIONS</h2> <h3>Basic</h3> <dl> 
<dt><b>conf</b></dt> 
<dd>Path to a ceph.conf file. This is used to initialize the Ceph context for autodiscovery of monitor addresses and auth secrets. The default is to use the standard search path for ceph.conf files.</dd> 
<dt><b>mount_timeout</b></dt> 
<dd>int (seconds), Default: 60</dd> 
<dt><b>ms_mode=&lt;legacy|crc|secure|prefer-crc|prefer-secure&gt;</b></dt> 
<dd>Set the connection mode that the client uses for transport. The available modes are:</dd>
</dl> <ul> <li><b>legacy</b>: use messenger v1 protocol to talk to the cluster</li> <li><b>crc</b>: use messenger v2, without on-the-wire encryption</li> <li><b>secure</b>: use messenger v2, with on-the-wire encryption</li> <li><b>prefer-crc</b>: crc mode, if denied agree to secure mode</li> <li><b>prefer-secure</b>: secure mode, if denied agree to crc mode</li>
</ul>
<dl> 
<dt><b>mon_addr</b></dt> 
<dd>Monitor address of the cluster in the form of ip_address[:port]</dd> 
<dt><b>fsid</b></dt> 
<dd>Cluster FSID. This can be found using <i>ceph fsid</i> command.</dd> 
<dt><b>secret</b></dt> 
<dd>secret key for use with CephX. This option is insecure because it exposes the secret on the command line. To avoid this, use the secretfile option.</dd> 
<dt><b>secretfile</b></dt> 
<dd>path to file containing the secret key to use with CephX</dd> 
<dt><b>recover_session=&lt;no|clean&gt;</b></dt> 
<dd>Set auto reconnect mode in the case where the client is blocklisted. The available modes are <b>no</b> and <b>clean</b>. The default is <b>no</b>.</dd>
</dl> <ul> <li><b>no</b>: never attempt to reconnect when client detects that it has been blocklisted. Blocklisted clients will not attempt to reconnect and their operations will fail too.</li> <li><b>clean</b>: client reconnects to the Ceph cluster automatically when it detects that it has been blocklisted. During reconnect, client drops dirty data/metadata, invalidates page caches and writable file handles. After reconnect, file locks become stale because the MDS loses track of them. If an inode contains any stale file locks, read/write on the inode is not allowed until applications release all stale file locks.</li>
</ul>
<dl> 
<dt><b>command</b></dt> 
<dd><i>fs=&lt;fs-name&gt;</i> Specify the non-default file system to be mounted, when using the old syntax.</dd> 
<dt><b>command</b></dt> 
<dd><i>mds_namespace=&lt;fs-name&gt;</i> A synonym of &quot;fs=&quot; (Deprecated).</dd>
</dl><h3>Advanced</h3> <dl> 
<dt><b>cap_release_safety</b></dt> 
<dd>int, Default: calculated</dd> 
<dt><b>caps_wanted_delay_max</b></dt> 
<dd>int, cap release delay, Default: 60</dd> 
<dt><b>caps_wanted_delay_min</b></dt> 
<dd>int, cap release delay, Default: 5</dd> 
<dt><b>dirstat</b></dt> 
<dd>enable reporting of file stats for a directory by running <i>cat dirname</i>. Note that these stats are updated lazily and thus may be outdated for a time after changes to the directory. Default: off</dd> 
<dt><b>nodirstat</b></dt> 
<dd>disable reporting of file stats for a directory by running <i>cat dirname</i>.</dd> 
<dt><b>ip</b></dt> 
<dd>my ip</dd> 
<dt><b>noasyncreaddir</b></dt> 
<dd>no dcache readdir</dd> 
<dt><b>nocrc</b></dt> 
<dd>no data crc on writes</dd> 
<dt><b>noshare</b></dt> 
<dd>create a new client instance, instead of sharing an existing instance of a client mounting the same cluster</dd> 
<dt><b>osdkeepalive</b></dt> 
<dd>int, Default: 5</dd> 
<dt><b>osd_idle_ttl</b></dt> 
<dd>int (seconds), Default: 60</dd> 
<dt><b>rasize</b></dt> 
<dd>int (bytes), max readahead. Default: 8388608 (8192*1024)</dd> 
<dt><b>rbytes</b></dt> 
<dd>Report the recursive size of the directory contents for st_size on directories. Default: off</dd> 
<dt><b>norbytes</b></dt> 
<dd>Do not report the recursive size of the directory contents for st_size on directories.</dd> 
<dt><b>readdir_max_bytes</b></dt> 
<dd>int, Default: 524288 (512*1024)</dd> 
<dt><b>readdir_max_entries</b></dt> 
<dd>int, Default: 1024</dd> 
<dt><b>rsize</b></dt> 
<dd>int (bytes), max read size. Default: 16777216 (16*1024*1024)</dd> 
<dt><b>snapdirname</b></dt> 
<dd>string, set the name of the hidden snapdir. Default: .snap</dd> 
<dt><b>write_congestion_kb</b></dt> 
<dd>int (kb), max writeback in flight. scale with available memory. Default: calculated from available memory</dd> 
<dt><b>wsize</b></dt> 
<dd>int (bytes), max write size. Default: 16777216 (16*1024*1024) (writeback uses smaller of wsize and stripe unit)</dd> 
<dt><b>wsync</b></dt> 
<dd>Execute all namespace operations synchronously. This ensures that the namespace operation will only complete after receiving a reply from the MDS.</dd> 
<dt><b>nowsync</b></dt> 
<dd>Allow the client to do namespace operations asynchronously. When this option is enabled, a namespace operation may complete before the MDS replies, if it has sufficient capabilities to do so. This has been the default since kernel version 5.16.</dd> 
<dt><b>crush_location=x</b></dt> 
<dd>Specify the location of the client in terms of CRUSH hierarchy (since 5.8). This is a set of key-value pairs separated from each other by '|', with keys separated from values by ':'. Note that '|' may need to be quoted or escaped to avoid it being interpreted as a pipe by the shell. The key is the bucket type name (e.g. rack, datacenter or region with default bucket types) and the value is the bucket name. For example, to indicate that the client is local to rack &quot;myrack&quot;, data center &quot;mydc&quot; and region &quot;myregion&quot;:</dd>
</dl> 
<pre>crush_location=rack:myrack|datacenter:mydc|region:myregion
</pre>
<p>Each key-value pair stands on its own: &quot;myrack&quot; doesn't need to reside in &quot;mydc&quot;, which in turn doesn't need to reside in &quot;myregion&quot;. The location is not a path to the root of the hierarchy but rather a set of nodes that are matched independently. &quot;Multipath&quot; locations are supported, so it is possible to indicate locality for multiple parallel hierarchies:</p> 
<pre>crush_location=rack:myrack1|rack:myrack2|datacenter:mydc
</pre>
<dl> 
<dt><b>read_from_replica=&lt;no|balance|localize&gt;</b></dt> 

</dl> <ul> <li><b>no</b>: Disable replica reads, always pick the primary OSD (since 5.8, default).</li> <li><b>balance</b>: When a replicated pool receives a read request, pick a random OSD from the PG's acting set to serve it (since 5.8). <p>This mode is safe for general use only since Octopus (i.e. after &quot;ceph osd require-osd-release octopus&quot;). Otherwise it should be limited to read-only workloads such as snapshots.</p> </li> <li><b>localize</b>: When a replicated pool receives a read request, pick the most local OSD to serve it (since 5.8). The locality metric is calculated against the location of the client given with crush_location; a match with the lowest-valued bucket type wins. For example, an OSD in a matching rack is closer than an OSD in a matching data center, which in turn is closer than an OSD in a matching region. <p>This mode is safe for general use only since Octopus (i.e. after &quot;ceph osd require-osd-release octopus&quot;). Otherwise it should be limited to read-only workloads such as snapshots.</p> </li>
</ul>
<h2>EXAMPLES</h2>
<p>Mount the full file system:</p> 
<pre>mount -t ceph fs_user@.mycephfs2=/ /mnt/mycephfs
</pre>
<p>Mount only part of the namespace/file system:</p> 
<pre>mount.ceph fs_user@.mycephfs2=/some/directory/in/cephfs /mnt/mycephfs
</pre>
<p>Pass the monitor host's IP address, optionally:</p> 
<pre>mount.ceph fs_user@.mycephfs2=/ /mnt/mycephfs -o mon_addr=192.168.0.1
</pre>
<p>Pass the port along with IP address if it's running on a non-standard port:</p> 
<pre>mount.ceph fs_user@.mycephfs2=/ /mnt/mycephfs -o mon_addr=192.168.0.1:7000
</pre>
<p>If there are multiple monitors, pass each address separated by a <i>/</i>:</p> 
<pre>mount.ceph fs_user@.mycephfs2=/ /mnt/mycephfs -o mon_addr=192.168.0.1/192.168.0.2/192.168.0.3
</pre>
<p>Pass secret key for CephX user optionally:</p> 
<pre>mount.ceph fs_user@.mycephfs2=/ /mnt/mycephfs -o secret=AQATSKdNGBnwLhAAnNDKnH65FmVKpXZJVasUeQ==
</pre>
<p>Pass file containing secret key to avoid leaving secret key in shell's command history:</p> 
<pre>mount.ceph fs_user@.mycephfs2=/ /mnt/mycephfs -o secretfile=/etc/ceph/fs_username.secret
</pre>
<p>If authentication is disabled on Ceph cluster, omit the credential related option:</p> 
<pre>mount.ceph fs_user@.mycephfs2=/ /mnt/mycephfs
</pre>
<p>To mount using the old syntax:</p> 
<pre>mount -t ceph 192.168.0.1:/ /mnt/mycephfs
</pre>
<h2>AVAILABILITY</h2>
<p><b>mount.ceph</b> is part of Ceph, a massively scalable, open-source, distributed storage system. Please refer to the Ceph documentation at &lt;https://docs.ceph.com&gt; for more information.</p> <h2>FEATURE AVAILABILITY</h2>
<p>The <b>recover_session=</b> option was added to mainline Linux kernels in v5.4. <b>wsync</b> and <b>nowsync</b> were added in v5.7.</p> <h2>SEE ALSO</h2>
<p>ceph-fuse &lt;&gt;(8), ceph &lt;&gt;(8)</p> <h2>Copyright</h2>
<p>2010-2014, Inktank Storage, Inc. and contributors. Licensed under Creative Commons Attribution Share Alike 3.0 (CC-BY-SA-3.0)</p>
