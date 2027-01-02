---
title: "supysonic-cli-user(1)"
name: "supysonic-cli-user"
section: "1"
letter: "s"
url: "/docs/linux/man/1-supysonic-cli-user/"
description: "supysonic-cli-user – Supysonic user management commands"
---

<p>supysonic-cli-user – Supysonic user management commands</p> <h2>SYNOPSIS</h2>
<p>supysonic-cli user --help</p><p>supysonic-cli user list</p><p>supysonic-cli user add &lt;user&gt; [--password &lt;password&gt;] [--email &lt;email&gt;]</p><p>supysonic-cli user delete &lt;user&gt;</p><p>supysonic-cli user changepass &lt;user&gt; [--password &lt;password&gt;]</p><p>supysonic-cli user setroles [--admin | --noadmin] [--jukebox | --nojukebox] &lt;user&gt;</p><p>supysonic-cli user rename &lt;user&gt; &lt;newname&gt;</p><h2>DESCRIPTION</h2>
<p>The <b>supysonic-cli user</b> subcommand manages users, allowing to list them, add a new user, delete an existing user, and change their password or roles.</p> <h2>ARGUMENTS</h2> <dl> 
<dt><b>list</b></dt> 
<dd>List all the users.</dd> 
<dt><b>add</b> &lt;<i>user</i>&gt; [<i>--password</i> &lt;<i>password</i>&gt;] [<i>--email</i> &lt;<i>email</i>&gt;]</dt> 
<dd>Add a new user named &lt;<i>user</i>&gt;. Will prompt for a password if it isn't given with the <i>--password</i> option.</dd> 
<dt><b>delete</b> &lt;<i>user</i>&gt;</dt> 
<dd>Delete the user &lt;<i>user</i>&gt;.</dd> 
<dt><b>changepass</b> &lt;<i>user</i>&gt; [<i>--password</i> &lt;<i>password</i>&gt;]</dt> 
<dd>Change the password of user &lt;<i>user</i>&gt;. Will prompt for the new password if not provided.</dd> 
<dt><b>setroles</b> [<i>--admin</i> | <i>--noadmin</i>] [<i>--jukebox</i> | <i>--nojukebox</i>] &lt;<i>user</i>&gt;</dt> 
<dd>Give or remove rights to user &lt;<i>user</i>&gt;.</dd> 
<dt><b>rename</b> &lt;<i>user</i>&gt; &lt;<i>newname</i>&gt;</dt> 
<dd>Rename the user &lt;<i>user</i>&gt; to &lt;<i>newname</i>&gt;.</dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Shows help and exits. Depending on where this option appears it will either list the available commands or display help for a specific command.</dd> 
<dt><b>-p</b> &lt;<i>password</i>&gt;, <b>--password</b> &lt;<i>password</i>&gt;</dt> 
<dd>Specify the user's password upon creation.</dd> 
<dt><b>-e</b> &lt;<i>email</i>&gt;, <b>--email</b> &lt;<i>email</i>&gt;</dt> 
<dd>Specify the user's email.</dd>
</dl><p>The next options relate to user roles. They work in pairs, one option granting a right while the other revokes it; obviously options of the same pair are mutually exclusive.</p>
<p>The long options are named with the matching right, prefix it with a <b>no</b> to revoke the right. For short options, the upper case letter grants the right while the lower case letter revokes it. Short options might be combined into a single one such as <b>-aJ</b> to both revoke the admin right and grant the jukebox one.</p> <dl> 
<dt><b>-A</b>, <b>--admin</b></dt> 
<dd>Grant admin rights.</dd> 
<dt><b>-a</b>, <b>--noadmin</b></dt> 
<dd>Revoke admin rights.</dd> 
<dt><b>-J</b>, <b>--jukebox</b></dt> 
<dd>Grant jukebox rights.</dd> 
<dt><b>-j</b>, <b>--nojukebox</b></dt> 
<dd>Revoke jukebox rights.</dd>
</dl><h2>EXAMPLES</h2>
<p>To add a new admin user named <b>MyUserName</b> having password <b>MyAwesomePassword</b>:</p> 
<pre>$ supysonic-cli user add MyUserName -p MyAwesomePassword
$ supysonic-cli user setroles -A MyUserName
</pre>
<h2>SEE ALSO</h2>
<p><b>supysonic-cli (1)</b>, <b>supysonic-cli-folder (1)</b>, <b>supysonic-server (1)</b>, <b>supysonic-daemon (1)</b></p> <h2>AUTHOR</h2>
<p>Louis-Philippe Véronneau, Alban Féron</p> <h2>COPYRIGHT</h2>
<p>2013-2023, Alban Féron</p>
