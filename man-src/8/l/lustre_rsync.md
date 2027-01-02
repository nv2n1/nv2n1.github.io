---
title: "lustre_rsync(8)"
name: "lustre_rsync"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lustre_rsync/"
description: "lustre_rsync – Utility to replicate a Lustre Filesystem"
---

<p>lustre_rsync – Utility to replicate a Lustre Filesystem</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lustre_rsync</code></td> <td>{<b>--source</b>|<b>-s</b> <i>SRC</i>} {<b>--target</b>|<b>-t</b> <i>TGT</i>} {<b>--mdt</b>|<b>-m</b> <i>MDT</i>} [<b>--user</b>|<b>-u</b> <i>USER</i>ID<i>]</i> [<b>--xattr</b>|<b>-x</b> {<b>yes</b>|<b>no</b>}] [<b>--verbose</b>|<b>-v</b>] [<b>--statuslog</b>|<b>-l</b> <i>LOG</i>] [<b>--dry-run</b>] [<b>--abort-on-err</b>]</td> </tr>
</table><table> <tr> <td><code>lustre_rsync</code></td> <td>{<b>--statuslog</b>|<b>-l</b> <i>LOG</i>}</td> </tr>
</table><table> <tr> <td><code>lustre_rsync</code></td> <td>{<b>--statuslog</b>|<b>-l</b> <i>LOG</i>} {<b>--source</b>|<b>-s</b> <i>SOURCE</i>} {<b>--target</b>|<b>-t</b> <i>TGT</i>} {<b>--mdt</b>|<b>-m</b> <i>MDT</i>}</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lustre_rsync</b> is designed to replicate a Lustre filesystem (source filesystem) to another target filesystem (any filesystem type) efficiently by using Lustre MDT changelogs. A changelog user must be registered (see lctl (8) changelog_register) before using this tool.</p>
<p>The source and the target filesystems must be identical before the changelog user is registered. If the filesystems are discrepant, a utility like rsync may be used to make them identical.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--source=</b><i>SRC</i></dt> 
<dd>The path to the root of the Lustre filesystem which will be replicated. Mandatory if a valid statuslog created during an previous replication operation (--statuslog) is not specified.</dd> 
<dt><b>-t</b>, <b>--target=</b><i>TGT</i></dt> 
<dd>The path to the root where the filesystem we be replicated. Mandatory if a valid statuslog created during an previous replication operation (--statuslog) is not specified. This option can be repeated if multiple replication targets are desired.</dd> 
<dt><b>-m</b>, <b>--mdt=</b><i>MDT</i></dt> 
<dd>The metadata device which is to be replicated. A changelog user must be registered for this device. Mandatory if a valid statuslog created during an previous replication operation (--statuslog) is not specified.</dd> 
<dt><b>-u</b>, <b>--user=</b><i>USER_ID</i></dt> 
<dd>The changelog user id for the above MDT device. See lctl(8) changelog_register. Mandatory if a valid statuslog created during an previous replication operation (--statuslog) is not specified.</dd> 
<dt><b>-l</b>, <b>--statuslog=</b><i>LOG</i></dt> 
<dd>A status log file to which the status of replication is saved. When lustre_rsync is started, the state from a previous replication will be read from here.</dd>
<dd>If a statuslog from a previous replication operation is specified, the otherwise mandatory options like --source, --target and --mdt may be skipped.</dd> 
 
<dd>By specifying the options like --source, --target and --mdt in addition to the --statuslog option, the parameters in the statuslog can be overridden. The command line options take precedence over the ones from the statuslog.</dd></dl>
<dl> 
<dt><b>-x</b>, <b>--xattr</b> {<b>yes</b>|<b>no</b>}</dt> 
<dd>Specify whether extended attributes are replicated or not. The default is to replicate extended attributes. Disabling xattrs will mean that Lustre striping information will not be replicated.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Produce a verbose output.</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Shows what the program would do without actually replicating data.</dd> 
<dt><b>--abort-on-err</b></dt> 
<dd>Stop processing upon first error. Default is to continue processing.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Register a changelog consumer for MDT lustre-MDT0000:</p> <pre><b># ssh $MDS lctl changelog_register --device lustre-MDT0000 -n</b>
cl1
</pre> <p>Replicate the lustre filesystem /mnt/lustre to /mnt/target:</p> <pre><b># lustre_rsync --source=/mnt/lustre --target=/mnt/target --mdt=lustre-MDT0000 --user=cl1 --statuslog replicate.log --verbose</b>
Lustre filesystem: lustre
MDT device: lustre-MDT0000
Source: /mnt/lustre
Target: /mnt/target
Statuslog: replicate.log
Changelog registration: cl1
Starting changelog record: 0
Errors: 0
lustre_rsync took 1 seconds
Changelog records consumed: 22
</pre> <p>After the filesystem undergoes some changes, replicate the changes. Only the statuslog needs to be specified as it has all the parameters passed earlier:</p> <pre><b># lustre_rsync --statuslog replicate.log --verbose</b>
Replicating Lustre filesystem: lustre
MDT device: lustre-MDT0000
Source: /mnt/lustre
Target: /mnt/target
Statuslog: replicate.log
Changelog registration: cl1
Starting changelog record: 22
Errors: 0
lustre_rsync took 2 seconds
Changelog records consumed: 42
</pre> <p>To replicate the lustre filesystem /mnt/lustre to /mnt/target1 and /mnt/target2:</p> <pre><b># lustre_rsync --source=/mnt/lustre --target=/mnt/target1 --target=/mnt/target2 --mdt=lustre-MDT0000 --user=cl1 --statuslog replicate.log</b>
</pre> <h2>AVAILABILITY</h2>
<p>The <b>lustre_rsync</b> command is part of the <b>lustre</b>(7) filesystem package since release 1.7.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lfs/">lfs</a></b>(1), <b>lustre</b>(7), <b>lctl</b>(8)</p>
