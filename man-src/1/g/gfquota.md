---
title: "gfquota(1)"
name: "gfquota"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfquota/"
description: "gfquota – display the current usage and limits"
---

<p>gfquota – display the current usage and limits</p> <h2>SYNOPSIS</h2>
<p>gfquota [-qHh] [-P path] [-u user_name]</p><p>gfquota [-qHh] [-P path] -g group_name</p><p>gfquota [-qHh] [-P path] -D dirset_name [-u user_name]</p><p>gfquota [-qHh] [-P path] -d directory</p><h2>DESCRIPTION</h2>
<p><b>gfquota</b> displays your current usage and limits. An administrator in the gfarmadm group can specify a user or a group to display. If you are a general user, you can specify a group which you belong to.</p>
<p>-D option is an exception and gfarmroot is used instead of gfarmadm as the administrator group who can specify user name.</p>
<p>The count of usage and the check of quota are enabled after executing <b>gfedquota</b> command. And, <b>gfquota</b> can display the current usage and limits.</p> <h2>OPTIONS</h2>
<p><b>-P NAME</b></p>
<p>Specifies a path name to specify a metadata server instead of the root metadata server.</p>
<p><b>-q</b></p>
<p>Do not display the current usage and limits. Warning messages are displayed only if the current usage exceeds the limits.</p>
<p><b>-u NAME</b></p>
<p>Specifies a user name to display the current usage and limits.</p>
<p><b>-g NAME</b></p>
<p>Specifies a group name to display the current usage and limits.</p>
<p><b>-D NAME</b></p>
<p>Specifies a dirset name to display the current usage and limits.</p>
<p><b>-d NAME</b></p>
<p>Specifies a directory pathname, to display the current usage and limits of a dirset that the directory belongs to.</p>
<p><b>-h</b></p>
<p>Displays numbers in human readable format by adding a prefix multiplier symbol like &quot;M&quot; (mega). Since this option uses powers of 1024, &quot;M&quot; means 1,048,576.</p>
<p><b>-H</b></p>
<p>Displays numbers in human readable format by adding a prefix multiplier symbol like &quot;M&quot; (mega). Since this option uses powers of 1000, &quot;M&quot; means 1,000,000.</p>
<p><b>-?</b></p>
<p>Displays a list of command options.</p> <h2>SEE ALSO</h2>
<p><b>gfedquota</b>(1), <b>gfquotacheck</b>(1), <b>gfdirquota</b>(1), <b>gfusage</b>(1), Gfarm Users' Manual / Directory Quota</p>
