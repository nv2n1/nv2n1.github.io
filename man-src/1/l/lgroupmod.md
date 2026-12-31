---

title: "lgroupmod(1)"
name: "lgroupmod"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lgroupmod/"
description: "lgroupmod – Modify an user group"
---

<p>lgroupmod – Modify an user group</p>
 <h2>SYNOPSIS</h2>
<pre><code>lgroupmod [OPTION]... group</code></pre><h2>DESCRIPTION</h2>
<p>Modifies the user group with name <i>group</i>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b>, <b>--admin-add</b>=<i>list</i></dt> 
<dd>Add users in comma-separated <i>list</i> among <i>group</i>'s administrators.  </dd> 
<dt><b>-a</b>, <b>--admin-remove</b>=<i>list</i></dt> 
<dd>Remove users in comma-separated <i>list</i> from <i>group</i>'s administrators. Removing users that are not currently among <i>group</i>'s administrators silently succeeds.  </dd> 
<dt><b>-g</b>, <b>--gid</b>=<i>gid</i></dt> 
<dd>Change <i>group</i>'s group ID to <i>gid</i>.  </dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Ask all questions when connecting to the user database, even if default answers are set up in <b>libuser</b> configuration.  </dd> 
<dt><b>-L</b>, <b>--lock</b></dt> 
<dd>Lock <i>group</i>. This prevents users from using the group password with <b><a href="/docs/linux/man/1-newgrp/">newgrp</a></b>(1) to become a member of <i>group</i>.  </dd> 
<dt><b>-M</b>, <b>--member-add</b>=<i>list</i></dt> 
<dd>Add users in comma-separated <i>list</i> among <i>group</i>'s members.  </dd> 
<dt><b>-m</b>, <b>--member-remove</b>=<i>list</i></dt> 
<dd>Remove users in comma-separated <i>list</i> from <i>group</i>'s members. Removing users that are not currently among <i>group</i>'s members silently succeeds.  </dd> 
<dt><b>-n</b>, <b>--name</b>=<i>name</i></dt> 
<dd>Rename <i>group</i> to <i>name</i>.  </dd> 
<dt><b>-P</b>, <b>--plainpassword</b>=<i>password</i></dt> 
<dd>Set <i>group</i>'s password to <i>password</i>. Note that the password can be viewed while running <b>lgroupmod</b> using tools such as <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1).  </dd> 
<dt><b>-p</b>, <b>--password</b>=<i>encrypted</i></dt> 
<dd>Set <i>group</i>'s password to the password represented by the hash <i>encrypted</i>. Note that the hash can be viewed while running <b>lgroupmod</b> using tools such as <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1).  </dd> 
<dt><b>-U</b>, <b>--unlock</b></dt> 
<dd>Unlock <i>group</i>.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status is 0 on success, nonzero on error.</p>
