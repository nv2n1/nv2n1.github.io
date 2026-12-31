---
title: "convertquota(8)"
name: "convertquota"
section: "8"
letter: "c"
url: "/docs/linux/man/8-convertquota/"
description: "convertquota – convert quota from old file format to new one"
---

<p>convertquota – convert quota from old file format to new one</p> <h2>SYNOPSIS</h2>
<p>convertquota [ -ug ] -e filesystem</p><p>convertquota [ -ug ] -f oldformat,newformat filesystem</p><h2>DESCRIPTION</h2>
<p><b>convertquota</b> converts old quota files <b>quota.user</b> and <b>quota.group</b> to files <b>aquota.user</b> and <b>aquota.group</b> in new format currently used by 2.4.0-ac? and newer or by SuSE or Red Hat Linux 2.4 kernels on <i>filesystem</i>.</p>
<p>New file format allows using quotas for 32-bit uids / gids, setting quotas for root, accounting used space in bytes (and so allowing use of quotas in ReiserFS) and it is also architecture independent. This format introduces Radix Tree (a simple form of tree structure) to quota file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u, --user</b></dt> 
<dd>convert user quota file. This is the default.</dd> 
<dt><b>-g, --group</b></dt> 
<dd>convert group quota file.</dd> 
<dt><b>-f, --convert-format <i>oldformat,newformat</i></b></dt> 
<dd>convert quota file from <i>oldformat</i> to <i>newformat</i>.</dd> 
<dt><b>-e, --convert-endian</b></dt> 
<dd>convert vfsv0 file format from big endian to little endian (old kernels had a bug and did not store quota files in little endian format).</dd> 
<dt><b>-V, --version</b></dt> 
<dd>print version information.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>aquota.user</b></dt> 
<dd>new user quota file</dd> 
<dt><b>aquota.group</b></dt> 
<dd>new group quota file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-quota/">quota</a></b>(1), <b><a href="/docs/linux/man/8-setquota/">setquota</a></b>(8), <b><a href="/docs/linux/man/8-edquota/">edquota</a></b>(8), <b><a href="/docs/linux/man/8-quotacheck/">quotacheck</a></b>(8), <b><a href="/docs/linux/man/8-quotaon/">quotaon</a></b>(8), <b><a href="/docs/linux/man/8-repquota/">repquota</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Jan Kara &lt;jack@suse.cz&gt;</p>
