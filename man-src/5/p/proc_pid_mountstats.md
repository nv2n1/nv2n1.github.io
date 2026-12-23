---
title: "proc_pid_mountstats(5)"
name: "proc_pid_mountstats"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_mountstats/"
description: "/proc/pid/mountstats – mount statistics"
---

<p>/proc/pid/mountstats – mount statistics</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/mountstats</i> (since Linux 2.6.17)</dt> 
<dd>This file exports information (statistics, configuration information) about the mounts in the process's mount namespace (see <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7)). Lines in this file have the form:</dd>
<dd><pre>device /dev/sda7 mounted on /home with fstype ext3 [stats]
(       1      )            ( 2 )             (3 ) (  4  )
    </pre> </dd> 
 
<dd>The fields in each line are:</dd></dl> <dl> 
<dt>(1)</dt> 
<dd>The name of the mounted device (or &quot;nodevice&quot; if there is no corresponding device).</dd> 
<dt>(2)</dt> 
<dd>The mount point within the filesystem tree.</dd> 
<dt>(3)</dt> 
<dd>The filesystem type.</dd> 
<dt>(4)</dt> 
<dd>Optional statistics and configuration information. Currently (as at Linux 2.6.26), only NFS filesystems export information via this field.</dd>
<dd>This file is readable only by the owner of the process.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
