---
title: "gfgroup(1)"
name: "gfgroup"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfgroup/"
description: "gfgroup – Gfarm group maintenance command"
---

<p>gfgroup – Gfarm group maintenance command</p> <h2>SYNOPSIS</h2>
<p>gfgroup [-P path] [-l] [group...]</p><p>gfgroup [-P path] -c groupname [user...]</p><p>gfgroup [-P path] [-a] [-r] -m groupname [user...]</p><p>gfgroup [-P path] -d groupname</p><h2>DESCRIPTION</h2>
<p><b>gfgroup</b> manages Gfarm groups in Gfarm file system. Default action displays all registered groups. When group names are specified, specified groups are displayed. Gfarm administrator can creates, modifies, and deletes a Gfarm group by -c, -m, and -d options, respectively.</p> <h2>OPTIONS</h2>
<p><b>-P</b> <i>path</i></p>
<p>This option specifies a pathname or a Gfarm URL to identify a metadata server which will be accessed by this command. If not specified, &quot;/&quot; is used as the default value.</p>
<p><b>-l</b></p>
<p>Displays group names and the group members.</p>
<p><b>-c</b></p>
<p>Creates a group in Gfarm file system by specifying a group name and initial group members. This option can be used by Gfarm administrators.</p>
<p><b>-m</b></p>
<p>Replaces all group members of the existing group. This option can be used by Gfarm administrators.</p>
<p><b>-a</b></p>
<p>Adds group members to the existing group. This option is only available with <b>-m</b> option. This option can be used by Gfarm administrators.</p>
<p><b>-r</b></p>
<p>Removes group members from the existing group. This option is only available with <b>-m</b> option. This option can be used by Gfarm administrators.</p>
<p><b>-d</b></p>
<p>Deletes a group. This option can be used by Gfarm administrators.</p>
<p><b>-?</b></p>
<p>Displays a list of command options.</p> <h2>SEE ALSO</h2>
<p><b>gfuser</b>(1)</p>
