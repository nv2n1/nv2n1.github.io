---
title: "Rex::Commands::User(3)"
name: "rex-commands-user"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-user/"
description: "Rex::Commands::User – Manipulate users and groups"
---

<p>Rex::Commands::User – Manipulate users and groups</p> <h2>DESCRIPTION</h2>
<p>With this module you can manage user and groups.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Commands::User;
 task "create-user", "remoteserver", sub {
   create_user "root",
     uid         =&gt; 0,
     home        =&gt; '/root',
     comment     =&gt; 'Root Account',
     expire      =&gt; '2011-05-30',
     groups      =&gt; [ 'root', '...' ],
     password    =&gt; 'blahblah',
     system      =&gt; 1,
     create_home =&gt; TRUE,
     shell       =&gt; '/bin/bash',
     ssh_key     =&gt; "ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQChUw...";
 };</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>account($name, %option)</h3>
<p>Manage user account.</p>

<pre> account &quot;krimdomu&quot;,
   ensure         =&gt; &quot;present&quot;,  # default
   uid            =&gt; 509,
   home           =&gt; '/root',
   comment        =&gt; 'User Account',
   expire         =&gt; '2011-05-30',
   groups         =&gt; [ 'root', '...' ],
   login_class    =&gt; 'staff',   # on OpenBSD
   password       =&gt; 'blahblah',
   crypt_password =&gt; '*', # on Linux, OpenBSD and NetBSD
   system         =&gt; 1,
   create_home    =&gt; TRUE,
   shell          =&gt; '/bin/bash',
   ssh_key        =&gt; &quot;ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQChUw...&quot;;
</pre>
<p>There is also a no_create_home option similar to create_home but doing the opposite. If both used, create_home takes precedence as it the preferred option to specify home directory creation policy.</p>
<p>If none of them are specified, Rex follows the remote system's home creation policy.</p>
<p>The crypt_password option specifies the encrypted value as found in /etc/shadow; on Linux special values are '*' and '!' which mean 'disabled password' and 'disabled login' respectively.</p> <h3>create_user($user =&gt; {})</h3>
<p>Create or update a user.</p>
<p>This function supports the following hooks:</p>
<dl> 
<dt>before</dt> 
<dd>This gets executed before the user is created. All original parameters are passed to it.</dd> 
<dt>after</dt> 
<dd>This gets executed after the user is created. All original parameters, and the user's &quot;UID&quot; are passed to it.</dd>
</dl> <h3>get_uid($user)</h3>
<p>Returns the uid of $user.</p> <h3>get_user($user)</h3>
<p>Returns all information about $user.</p> <h3>user_groups($user)</h3>
<p>Returns group membership about $user.</p> <h3><b>user_list()</b></h3>
<p>Returns user list via getent passwd.</p>

<pre> task &quot;list_user&quot;, &quot;server01&quot;, sub {
   for my $user (user_list) {
     print &quot;name: $user / uid: &quot; . get_uid($user) . &quot;\n&quot;;
   }
 };
</pre> <h3>delete_user($user)</h3>
<p>Delete a user from the system.</p>

<pre> delete_user &quot;trak&quot;, {
   delete_home =&gt; 1,
   force     =&gt; 1,
 };
</pre> <h3>lock_password($user)</h3>
<p>Lock the password of a user account. Currently this is only available on Linux (see passwd --lock) and OpenBSD.</p> <h3>unlock_password($user)</h3>
<p>Unlock the password of a user account. Currently this is only available on Linux (see passwd --unlock) and OpenBSD.</p> <h3>create_group($group, {})</h3>
<p>Create or update a group.</p>

<pre> create_group $group, {
   gid =&gt; 1500,
   system =&gt; 1,
 };
</pre> <h3>get_gid($group)</h3>
<p>Return the group id of $group.</p> <h3>get_group($group)</h3>
<p>Return information of $group.</p>

<pre> $info = get_group(&quot;wheel&quot;);
</pre> <h3>delete_group($group)</h3>
<p>Delete a group.</p>
