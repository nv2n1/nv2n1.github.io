---
title: "lfs-pcc(1)"
name: "lfs-pcc"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-pcc/"
description: "lfs-pcc – commands used to interact with the Persistent Client Cache (PCC)."
---

<p>lfs-pcc – commands used to interact with the Persistent Client Cache (PCC).</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs pcc attach</code></td> <td>[<b>--id</b>|<b>-i</b> <i>NUM</i>] [<b>--readonly</b>|<b>-r</b>] [<b>--write</b>|<b>-w</b>] <i>FILE</i>...</td> </tr>
</table><table> <tr> <td><code>lfs pcc attach_fid</code></td> <td>[<b>--id</b>|<b>-i</b> <i>NUM</i>] <b>--mnt</b>|<b>-m</b> <i>MNTPATH</i> [<b>--readonly</b>|<b>-r</b>] [<b>--write</b>|<b>-w</b>] <i>FID</i>...</td> </tr>
</table><table> <tr> <td><code>lfs pcc state</code></td> <td><i>FILE</i>...</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lfs pcc attach</b> [<b>--id</b>|<b>-i</b> <i>NUM</i>] [<b>--readonly</b>|<b>-r</b>] [<b>--write</b>|<b>-w</b>] <i>FILE</i>...</p>
<dl> 
 
<dd>Attach given files to the persistent client cache. Use <b>lfs pcc detach</b> to remove the cached files from PCC either manually, or through automatic mechanisms for the purpose of the cache space management.</dd>
</dl>
<p><b>lfs pcc attach_fid</b> [<b>--id</b>|<b>-i</b> <i>NUM</i>] <b>--mnt</b>|<b>-m</b> <i>MNTPATH</i> [<b>--readonly</b>|<b>-r</b>] [<b>--write</b>|<b>-w</b>] <i>FID</i>...</p>
<dl> 
 
<dd>Attach given files into the persistent client cache by FID(s).</dd>
</dl>
<p><b>lfs pcc state</b> <i>FILE</i>...</p>
<dl> 
 
<dd>Display the PCC state for given files.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--id</b>, <b>-i</b></dt> 
<dd>For RW-PCC, it is HSM ARCHIVE ID to choose which backend for cache files. If not specified, the default archive ID (0) will be used.</dd> 
<dt><b>--mnt</b>, <b>-m</b></dt> 
<dd>Specify the Lustre mount point.</dd> 
<dt><b>--readonly</b>, <b>-r</b></dt> 
<dd>Attach the file(s) in readonly mode (RO-PCC).</dd> 
<dt><b>--write</b>, <b>-w</b></dt> 
<dd>Attach the file(s) in read-write mode (RW-PCC). This is the default if neither <b>--readonly</b> nor <b>--write</b> is specified. Before using RW-PCC, you need to configure HSM root and Archive ID mapping properly: <b>lfs pcc add $MNTPATH $PCCPATH  &quot;$PARAM&quot;</b> Add one PCC backend to the Lustre client. For RW-PCC, when a file is being created, a rule-based policy is used to determine whether it will be cached. The rule expression supports logical conditional conjunction and disjunction operations among different users, groups, projects, or filenames including wildcards. You need to specify auto create caching rule and archive ID in <b>$PARAM.</b> On this client any subsequently created files matching the condition of auto caching rule will be persistently cached automatically.</dd> 
<dt><b>lfs pcc del $MNTPATH $PCCPATH</b></dt> 
<dd>Delete one PCC backend</dd> 
<dt><b>lfs pcc clear $MNTPATH</b></dt> 
<dd>Clear and remove all PCC backends for the client.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Enable HSM on the appropriate MDT:</p> <pre><b># lctl set_param mdt.$FSNAME-MDT0000.hsm_control=enabled</b></pre> 
<p>Launch one copytool on client node to connect cache storage:</p> <pre><b># lhsmtool_posix --daemon --hsm-root /mnt/pcc/ --archive=1 /mnt/lustre</b></pre> 
<p>Add HSM root and Archive ID (referenced by <i>rwid</i> name-value pair) mapping for RW-PCC. Where &quot;&amp;&quot; represents the logical conjunction operator while &quot;,&quot; represents the logical disjunction operator. The example rule means that new files are only auto cached if the project ID is either 500 or 1000 and the suffix of the file name is “h5” or the user ID is 1001:</p> <pre><b># lfs pcc add /mnt/lustre /mnt/pcc  &quot;projid={500,1000}&amp;fname={*.h5},uid=1001 rwid=1&quot;</b></pre> 
<p>Attach an existing file into PCC and migrate data from lustre to Cache Device, any I/O to the Lustre file will direct to the RW-PCC copy:</p> <pre><b>$ lfs pcc attach -i 1 /mnt/lustre/file</b></pre> 
<p>Attach an existing file referenced by FID &quot;0x200000401:0x1:0x0&quot; into PCC:</p> <pre><b>$ lfs pcc attach_fid -i 1 -m /mnt/lustre 0x200000401:0x1:0x0</b></pre> 
<p>Display the PCC state of the file &quot;/mnt/lustre/file&quot;:</p> <pre><b>$ lfs pcc state /mnt/lustre/file</b>
file: /mnt/lustre/file, type: readwrite, PCC file: /mnt/pcc/0004/0000/0bd1/0000/0002/0000/0x200000bd1:0x4:0x0, user number: 1, flags: 6</pre> 
<p>Display the PCC state of the file &quot;/mnt/lustre/file&quot;:</p> <pre><b>$ lfs pcc state /mnt/lustre/file</b>
file: /mnt/lustre/file, type: readwrite, PCC file: /mnt/pcc/0004/0000/0bd1/0000/0002/0000/0x200000bd1:0x4:0x0, user number: 1, flags: 6</pre>  <h2>AVAILABILITY</h2>
<p><b>lfs pcc attach</b> is part of the <b>lustre</b>(7) filesystem package since release 2.13.0</p> <h2>SEE ALSO</h2>
<p><b>lctl-pcc</b>(8), <b>lfs</b>(1), <b>lfs-hsm</b>(1), <b>lfs-pcc-detach</b>(1)</p>
