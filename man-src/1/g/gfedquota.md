---
title: "gfedquota(1)"
name: "gfedquota"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfedquota/"
description: "gfedquota – edit file limits"
---

<p>gfedquota – edit file limits</p> <h2>SYNOPSIS</h2>
<p>gfedquota [options] -u user_name</p><p>gfedquota [options] -g group_name</p><p>gfedquota [options] -D dirset_name</p><h2>DESCRIPTION</h2>
<p><b>gfedquota</b> sets or changes the limitation of user, group and directory quota.</p>
<p>There are two kinds of limits which are &quot;soft limit&quot; and &quot;hard limit&quot;. Soft limits have a grace period. Limitations can be specified by the total number of files, the total space of files, the total number of files including replicas and the total space of files including replicas. Specifying 'disable' or -1 removes the limitation. If no option is specified, no quota is imposed.</p>
<p>This command requires the gfarmadm group privilege except the -D option. The -D option requires the gfarmroot group privilege.</p> <h2>OPTIONS</h2>
<p><b>-P NAME, --path=NAME</b></p>
<p>Specifies a path name to specify a metadata server instead of the root metadata server.</p>
<p><b>-u NAME, --user=NAME</b></p>
<p>Specifies a user name to edit limits.</p>
<p><b>-g NAME, --group=NAME</b></p>
<p>Specifies a group name to edit limits.</p>
<p><b>-D NAME, --dirset=NAME</b></p>
<p>Specifies a dirset name to edit limits.</p>
<p><b>-G SECOND, --grace=SECOND</b></p>
<p>Specifies a grace period in seconds for soft limits.</p>
<p><b>-s BYTE, --softspc=BYTE</b></p>
<p>Specifies a soft limit of file space in bytes.</p>
<p><b>-h BYTE, --hardspc=BYTE</b></p>
<p>Specifies a hard limit of file space in bytes.</p>
<p><b>-m NUM, --softnum=NUM</b></p>
<p>Specifies a soft limit of number of files.</p>
<p><b>-n NUM, --hardnum=NUM</b></p>
<p>Specifies a hard limit of number of files.</p>
<p><b>-S BYTE, --physoftspc=BYTE</b></p>
<p>Specifies a soft limit of physical file space in bytes including replicas.</p>
<p><b>-H BYTE, --phyhardspc=BYTE</b></p>
<p>Specifies a hard limit of physical file space in bytes including replicas.</p>
<p><b>-M NUM, --physoftnum=NUM</b></p>
<p>Specifies a soft limit of number of physical files including replicas.</p>
<p><b>-N NUM, --phyhardnum=NUM</b></p>
<p>Specifies a hard limit of number of physical files including replicas.</p>
<p><b>-?</b></p>
<p>Displays a list of command options.</p> <h2>SEE ALSO</h2>
<p><b>gfquota</b>(1), <b>gfquotacheck</b>(1), <b>gfdirquota</b>(1), <b>gfusage</b>(1), Gfarm Users' Manual / Directory Quota</p>
