---
title: "ldev(8)"
name: "ldev"
section: "8"
letter: "l"
url: "/docs/linux/man/8-ldev/"
description: "ldev – lustre device utility"
---

<p>ldev – lustre device utility</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ldev</code></td> <td>[<i>OPTIONS</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>ldev</b> can be used to query information about lustre devices configured in /etc/ldev.conf. It is used by the lustre init script.</p> <h2>OPTIONS</h2>
<p><b>ldev</b> accepts the following options:</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help message.</dd> 
<dt><b>-c</b>, <b>--config</b> <i>FILE</i></dt> 
<dd>Set path to config file.</dd> 
<dt><b>-H</b>, <b>--hostname</b> <i>NAME</i></dt> 
<dd>Use NAME instead of local hostname for queries.</dd> 
<dt><b>-p</b>, <b>--partner</b></dt> 
<dd>Print hostname of failover partner.</dd> 
<dt><b>-l</b>, <b>--local</b></dt> 
<dd>Print labels for local devices.</dd> 
<dt><b>-f</b>, <b>--foreign</b></dt> 
<dd>Print labels for foreign devices.</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Print labels for local and foreign devices.</dd> 
<dt><b>-F</b>, <b>--filesys</b> <i>NAME</i></dt> 
<dd>Print labels for file system NAME.</dd> 
<dt><b>-s</b>, <b>--sanity</b></dt> 
<dd>Sanity check config on this node. If any expected local or foreign devices are not present, print an error. If devices do not contain the expected labels, print an error.</dd> 
<dt><b>-d</b>, <b>--device</b> <i>LABEL</i></dt> 
<dd>Print storage device of label.</dd> 
<dt><b>-j</b>, <b>--journal</b> <i>LABEL</i></dt> 
<dd>Print journal device corresponding to label if defined.</dd> 
<dt><b>-r</b>, <b>--raidtab</b> <i>LABEL</i></dt> 
<dd>Print Linux software raid configuration file or ZFS cache file associated with LABEL, if any. Using non-default names for these files may help prevent arrays from being automatically started by the system. This is important in failover configurations where the timing of device initialization must be strictly controlled.</dd> 
<dt><b>-t</b>, <b>--type</b> <i>LABEL</i></dt> 
<dd>Print device type of LABEL, i.e. &quot;zfs&quot; or &quot;md&quot;.</dd> 
<dt><b>-z</b>, <b>--zpool</b> <i>LABEL</i></dt> 
<dd>Print zpool containing LABEL.</dd> 
<dt><b>-R</b>, <b>--role</b> <i>ROLE</i></dt> 
<dd>Filter output based on role, i.e. mdt, ost, mgs.</dd> 
<dt><i>CMD</i> [<i>ARGS</i>...]</dt> 
<dd>Run one instance of <i>CMD</i> [<i>ARGS</i>] for each label in parallel. Only the local labels are used by default, but foreign, all, or file system labels may be selected by adding the <b>--foreign</b>, <b>--all</b>, or <b>--filesys</b> options. The following substitutions are made: %f=fsname, %d=device, %j=journal, %i=index, %I=hex-index, %t=type, %l=label, %n=nid, %N=failnid, %m=mgsnid, %H=hostname, %b=backing-fs. On failure of any child processes, <b>ldev</b> will return a non-zero exit code.</dd>
</dl>
<p>It is an error if %n, %N, or %m is used in a command and /etc/nids does not contain appropriate host to NID mappings.</p> <h2>FILES</h2>
<pre>/etc/ldev.conf
/etc/nids
</pre> <h2>EXAMPLES</h2>
<p>To run a preen check on all devices in a cluster in parallel:</p> <pre>pdsh -S -g ost ldev fsck.ldiskfs -p %d
</pre> <p>To re-format an entire file system:</p> <pre>#!/usr/bin/bash -xe
export FANOUT=64
# MDTs
<b># pdsh -S -g mds service lustre stop</b>
<b># pdsh -S -g mds ldev yes \| mkfs.ldiskfs -q -b4096 -Ojournal_dev %j</b>
<b># pdsh -S -g mds ldev dd if=/dev/zero of=%d count=8</b>
<b># pdsh -S -g mds ldev mkfs.lustre --mdt --mgs --fsname=%f \</b>
<b>        --index=%i --mkfsoptions=-Jdevice=%j --mkfsoptions=-i2048 \</b>
<b>        --mountfsoptions=errors=panic,iopen_nopriv,user_xattr,\</b>
<b>                         maxdirsize=20000000 %d</b>
<b># pdsh -S -g mds ldev tune.ldiskfs -i0 -m0 -c0 %d</b>
# OSTs
mgs=172.16.2.200@tcp0
<b># pdsh -S -g ost service heartbeat stop</b>
<b># pdsh -S -g ost service lustre stop</b>
<b># pdsh -S -g ost ldev dd if=/dev/zero of=%d count=8</b>
<b># pdsh -S -g ost ldev mkfs.lustre --ost --mgsnode=$mgs --fsname=%f \</b>
<b>        --index=%i --param=lov.stripecount=2 --failnode=%N \</b>
<b>        --mountfsoptions=errors=panic,extents,mballoc %d</b>
<b># pdsh -S -g ost ldev tune.ldiskfs -epanic -i0 -m0 -c0 %d</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>ldev</b> is part of the <b>lustre</b>(7) filesystem package since release 0.8.0</p> <h2>SEE ALSO</h2>
<p><b>ldev.conf</b>(5), <b>nids</b>(5)</p>
