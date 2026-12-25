---
title: "rbdmap(8)"
name: "rbdmap"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rbdmap/"
description: "rbdmap – map RBD devices at boot time"
---

<p>rbdmap – map RBD devices at boot time</p> <h2>SYNOPSIS</h2>
<pre><code>rbdmap map
rbdmap unmap</code></pre><h2>DESCRIPTION</h2>
<p><b>rbdmap</b> is a shell script that automates <b>rbd map</b> and <b>rbd unmap</b> operations on one or more RBD (RADOS Block Device) images. While the script can be run manually by the system administrator at any time, the principal use case is automatic mapping/mounting of RBD images at boot time (and unmounting/unmapping at shutdown), as triggered by the init system (a systemd unit file, <b>rbdmap.service</b> is included with the ceph-common package for this purpose).</p>
<p>The script takes a single argument, which can be either &quot;map&quot; or &quot;unmap&quot;. In either case, the script parses a configuration file (defaults to <b>/etc/ceph/rbdmap</b>, but can be overridden via an environment variable <b>RBDMAPFILE</b>). Each line of the configuration file corresponds to an RBD image which is to be mapped, or unmapped.</p>
<p>The configuration file format is:</p> 
<pre>IMAGESPEC RBDOPTS
</pre>
<p>where <b>IMAGESPEC</b> should be specified as <b>POOLNAME/IMAGENAME</b> (the pool name, a forward slash, and the image name), or merely <b>IMAGENAME</b>, in which case the <b>POOLNAME</b> defaults to &quot;rbd&quot;. <b>RBDOPTS</b> is an optional list of parameters to be passed to the underlying <b>rbd map</b> command. These parameters and their values should be specified as a comma-separated string:</p> 
<pre>PARAM1=VAL1,PARAM2=VAL2,...,PARAMN=VALN
</pre>
<p>This will cause the script to issue an <b>rbd map</b> command like the following:</p> 
<pre>rbd map POOLNAME/IMAGENAME --PARAM1 VAL1 --PARAM2 VAL2
</pre>
<p>(See the <b>rbd</b> manpage for a full list of possible options.) For parameters and values which contain commas or equality signs, a simple apostrophe can be used to prevent replacing them.</p>
<p>When run as <b>rbdmap map</b>, the script parses the configuration file, and for each RBD image specified attempts to first map the image (using the <b>rbd map</b> command) and, second, to mount the image.</p>
<p>When run as <b>rbdmap unmap</b>, images listed in the configuration file will be unmounted and unmapped.</p>
<p><b>rbdmap unmap-all</b> attempts to unmount and subsequently unmap all currently mapped RBD images, regardless of whether or not they are listed in the configuration file.</p>
<p>If successful, the <b>rbd map</b> operation maps the image to a <b>/dev/rbdX</b> device, at which point a udev rule is triggered to create a friendly device name symlink, <b>/dev/rbd/POOLNAME/IMAGENAME</b>, pointing to the real mapped device.</p>
<p>In order for mounting/unmounting to succeed, the friendly device name must have a corresponding entry in <b>/etc/fstab</b>.</p>
<p>When writing <b>/etc/fstab</b> entries for RBD images, it's a good idea to specify the &quot;noauto&quot; (or &quot;nofail&quot;) mount option. This prevents the init system from trying to mount the device too early - before the device in question even exists. (Since <b>rbdmap.service</b> executes a shell script, it is typically triggered quite late in the boot sequence.)</p> <h2>EXAMPLES</h2>
<p>Example <b>/etc/ceph/rbdmap</b> for three RBD images called &quot;bar1&quot;, &quot;bar2&quot; and &quot;bar3&quot;, which are in pool &quot;foopool&quot;:</p> 
<pre>foopool/bar1    id=admin,keyring=/etc/ceph/ceph.client.admin.keyring
foopool/bar2    id=admin,keyring=/etc/ceph/ceph.client.admin.keyring
foopool/bar3    id=admin,keyring=/etc/ceph/ceph.client.admin.keyring,options='lock_on_read,queue_depth=1024'
</pre>
<p>Each line in the file contains two strings: the image spec and the options to be passed to <b>rbd map</b>. These two lines get transformed into the following commands:</p> 
<pre>rbd map foopool/bar1 --id admin --keyring /etc/ceph/ceph.client.admin.keyring
rbd map foopool/bar2 --id admin --keyring /etc/ceph/ceph.client.admin.keyring
rbd map foopool/bar2 --id admin --keyring /etc/ceph/ceph.client.admin.keyring --options lock_on_read,queue_depth=1024
</pre>
<p>If the images had XFS file systems on them, the corresponding <b>/etc/fstab</b> entries might look like this:</p> 
<pre>/dev/rbd/foopool/bar1 /mnt/bar1 xfs noauto 0 0
/dev/rbd/foopool/bar2 /mnt/bar2 xfs noauto 0 0
/dev/rbd/foopool/bar3 /mnt/bar3 xfs noauto 0 0
</pre>
<p>After creating the images and populating the <b>/etc/ceph/rbdmap</b> file, making the images get automatically mapped and mounted at boot is just a matter of enabling that unit:</p> 
<pre>systemctl enable rbdmap.service
</pre>
<h2>OPTIONS</h2>
<p>None</p> <h2>AVAILABILITY</h2>
<p><b>rbdmap</b> is part of Ceph, a massively scalable, open-source, distributed storage system. Please refer to the Ceph documentation at &lt;https://docs.ceph.com&gt; for more information.</p> <h2>SEE ALSO</h2>
<p>rbd &lt;&gt;(8),</p> <h2>Copyright</h2>
<p>2010-2014, Inktank Storage, Inc. and contributors. Licensed under Creative Commons Attribution Share Alike 3.0 (CC-BY-SA-3.0)</p>
