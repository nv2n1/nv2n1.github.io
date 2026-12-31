---
title: "amzfs-snapshot(8)"
name: "amzfs-snapshot"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amzfs-snapshot/"
description: "amzfs-snapshot – Amanda script to create zfs snapshot"
---

<p>amzfs-snapshot – Amanda script to create zfs snapshot</p> <h2>DESCRIPTION</h2>
<p>amzfs-snapshot is an Amanda script implementing the Script API. It should not be run by users directly. It create a zfs snapshot of the filesystem where the path specified is mounted.</p>
<p>PRE-DLE-* create a snapshot and the POST-DLE-* destroy the snapshot, *-DLE-AMCHECK, *-DLE-ESTIMATE and *-DLE-BACKUP must be set to be executed on the client:</p>

<pre>    execute-on  pre-dle-amcheck, post-dle-amcheck, pre-dle-estimate, post-dle-estimate, pre-dle-backup, post-dle-backup
    execute-where client</pre>
<p>The PRE_DLE_* script output a DIRECTORY property telling where the directory is located in the snapshot. The application must be able to use the DIRECTORY property, amgtar can do it.</p>
<p>The script is run as the amanda user, it must have the privilege to create and destroy snapshot:</p>

<pre>    zfs allow -ldu AMANDA_USER mount,snapshot,destroy FILESYSTEM</pre>
<p>Some system doesn't have &quot;zfs allow&quot;, but you can give the Amanda backup user the rights to manipulate ZFS filesystems by using the following command:</p>

<pre>usermod -P &quot;ZFS File System Management,ZFS Storage Management&quot; AMANDA_USER</pre><p>This will require that your run zfs under pfexec, set the PFEXEC property to YES.</p><p>The format of the DLE must be one of:</p>

<pre>Desciption              Example
----------              -------
Mountpoint              /data
Arbitrary mounted dir   /data/interesting_dir
ZFS pool name           datapool
ZFS filesystem          datapool/database
ZFS logical volume      datapool/dbvol</pre>
<p>The filesystem must be mounted.</p> <h2>PROPERTIES</h2>
<p>This section lists the properties that control amzfs-snapshot's functionality. See <b><a href="/docs/linux/man/7-amanda-scripts/">amanda-scripts</a></b>(7) for information on the Script API, script configuration.</p>
<p>DF-PATH</p> <p>Path to the 'df' binary, search in $PATH by default.</p> <p>ZFS-PATH</p> <p>Path to the 'zfs' binary, search in $PATH by default.</p> <p>PFEXEC-PATH</p> <p>Path to the 'pfexec' binary, search in $PATH by default.</p> <p>PFEXEC</p> <p>If &quot;NO&quot; (the default), pfexec is not used, if set to &quot;YES&quot; then pfexec is used.</p> <h2>EXAMPLE</h2>
<p>In this example, a dumptype is defined to use amzfs-snapshot script to create a snapshot and use amgtar to backup the snapshot.</p>
<pre> define script-tool amzfs_snapshot {
   comment &quot;backup of zfs snapshot&quot;
   plugin  &quot;amzfs-snapshot&quot;
   execute-on  pre-dle-amcheck, post-dle-amcheck, pre-dle-estimate, post-dle-estimate, pre-dle-backup, post-dle-backup
   execute-where client
   #property &quot;DF-PATH&quot; &quot;/usr/sbin/df&quot;
   #property &quot;ZFS-PATH&quot; &quot;/usr/sbin/zfs&quot;
   #property &quot;PFEXEC-PATH&quot; &quot;/usr/sbin/pfexec&quot;
   #property &quot;PFEXEC&quot; &quot;NO&quot;
 }
 define dumptype user-zfs-amgtar {
   dt_amgtar
   script &quot;amzfs_snapshot&quot;
 }</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), <b><a href="/docs/linux/man/5-amanda-client-conf/">amanda-client.conf</a></b>(5), <b><a href="/docs/linux/man/7-amanda-scripts/">amanda-scripts</a></b>(7)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>Jean-Louis Martineau</b> &lt;martineau@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
<p><b>Dustin J. Mitchell</b> &lt;dustin@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
