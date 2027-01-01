---
title: "gfuser(1)"
name: "gfuser"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfuser/"
description: "gfuser – Gfarm user maintenance command"
---

<p>gfuser – Gfarm user maintenance command</p> <h2>SYNOPSIS</h2>
<p>gfuser [-P path] [-l] [user...]</p><p>gfuser [-P path] -c username realname homedir gsi_dn</p><p>gfuser [-P path] -m username realname homedir gsi_dn</p><p>gfuser [-P path] -d username</p><h2>DESCRIPTION</h2>
<p><b>gfuser</b> manages Gfarm global users in Gfarm file system. Default action displays all registered users. When user names are specified, specified users are displayed. Gfarm administrator can creates, modifies, and deletes a Gfarm user by -c, -m, and -d options, respectively.</p> <h2>OPTIONS</h2>
<p><b>-P</b> <i>path</i></p>
<p>This option specifies a pathname or a Gfarm URL to identify a metadata server which will be accessed by this command. If not specified, &quot;/&quot; is used as the default value.</p>
<p><b>-l</b></p>
<p>Displays verbose information of registered users.</p>
<p><b>-c</b></p>
<p>Creates a user by specifying a global username in Gfarm file system, a real username, a home directory in Gfarm, and a Subject DN used in GSI. When the real username or the Subject DN includes spaces, it is needed to be quoted. This option can be used by Gfarm administrators.</p>
<p><b>-m</b></p>
<p>Replaces a user information of the specified global user with specified real name, home directory and Subject DN. This option can be used by Gfarm administrators.</p>
<p><b>-d</b></p>
<p>Deletes a registered user. This option can be used by Gfarm administrators.</p>
<p><b>-?</b></p>
<p>Displays a list of command options.</p> <h2>SEE ALSO</h2>
<p><b>gfgroup</b>(1)</p>
