---
title: "gfdirquota(1)"
name: "gfdirquota"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfdirquota/"
description: "gfdirquota – configure or display directory quota setting"
---

<p>gfdirquota – configure or display directory quota setting</p> <h2>SYNOPSIS</h2>
<p>gfdirquota [-u user_name] [-P path] -c dirset_name...</p><p>gfdirquota [-u user_name] [-P path] -d dirset_name...</p><p>gfdirquota [-u user_name] -a dirset_name [directory...]</p><p>gfdirquota [-u user_name | -A]</p><p>gfdirquota [-u user_name | -A] -l [dirset_name...]</p><h2>DESCRIPTION</h2>
<p>The <b>gfdirquota</b> command creates or deletes dirsets, or lists dirsets, or adds directories to a dirset.</p>
<p>If none of -c, -d, -a, -l option is specified, The <b>gfdirquota</b> command displays a list of dirsets which were created by the user.</p>
<p>Administrators who have the gfarmroot group privilege can specify user name by using the -u option.</p> <h2>OPTIONS</h2>
<p><b>-A</b></p>
<p>Displays all users' dirsets. This requires the gfarmroot group privilege.</p>
<p><b>-P path</b></p>
<p>Specifies a non-default metadata server by using a path name.</p>
<p><b>-a dirset_name</b></p>
<p>Adds directories to the dirset.</p>
<p><b>-c</b></p>
<p>Creates dirsets.</p>
<p><b>-d</b></p>
<p>Deletes dirsets.</p>
<p><b>-l</b></p>
<p>Lists dirsets and directories which belong to the dirsets.</p>
<p><b>-u user_name</b></p>
<p>Configures or displays dirsets which were created by the specified user.</p>
<p><b>-?</b></p>
<p>Displays a list of command options.</p> <h2>SEE ALSO</h2>
<p><b>gfedquota</b>(1), <b>gfquota</b>(1), Gfarm Users' Manual / Directory Quota</p>
