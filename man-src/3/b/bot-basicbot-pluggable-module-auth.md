---
title: "Bot::BasicBot::Pluggable::Module::Auth(3)"
name: "bot-basicbot-pluggable-module-auth"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bot-basicbot-pluggable-module-auth/"
description: "Bot::BasicBot::Pluggable::Module::Auth – authentication for Bot::BasicBot::Pluggable modules"
---

<p>Bot::BasicBot::Pluggable::Module::Auth – authentication for Bot::BasicBot::Pluggable modules</p> <h2>VERSION</h2>
<p>version 1.30</p> <h2>SYNOPSIS</h2>
<p>This module catches messages at priority 1 and stops anything starting with '!' unless the user is authed. Most admin modules, e.g. Loader, can merely sit at priority 2 and assume the user is authed if the !command reaches them. If you want to use modules that can change bot state, like Loader or Vars, you almost certainly want this module.</p><h2>IRC USAGE</h2>
<p>The default user is 'admin' with password 'julia'. Change this.</p>
<dl> 
<dt>!auth &lt;username&gt; &lt;password&gt;</dt> 
<dd>Authenticate as an administrators. Logins timeout after an hour.</dd> 
<dt>!adduser &lt;username&gt; &lt;password&gt;</dt> 
<dd>Adds a user with the given password.</dd> 
<dt>!deluser &lt;username&gt;</dt> 
<dd>Deletes a user. Don't delete yourself, that's probably not a good idea.</dd> 
<dt>!password &lt;old password&gt; &lt;new password&gt;</dt> 
<dd>Change your current password (must be logged in first).</dd> 
<dt>!users</dt> 
<dd>List all the users the bot knows about.</dd>
</dl> <h2>VARIABLES</h2>
<dl> 
<dt>password_admin</dt> 
<dd>This variable specifies the admin password. Its normally set via the !password directive and defaults to 'julia'. Please change this as soon as possible.</dd> 
<dt>allow_anonymous</dt> 
<dd>If this variable is true, the implicit authentication handling is disabled. Every module will have to check for authentication via the authed method, otherwise access is just granted. This is only useful to allow modules to handle directives starting with an exclamation mark without needing any authentication. And to make things even more interesting, you won't be warned that you haven't authenticated, so modules needing authentication will fail without any warning. It defaults to false and should probably never be changed. You've been warned.</dd>
</dl> <h2>METHODS</h2>
<p>The only useful method is authed():</p>
<dl> 
<dt>authed($username)</dt> 
<dd>Returns 1 if the given username is logged in, 0 otherwise:  <pre>  if ($bot-&gt;module(&quot;Auth&quot;)-&gt;authed(&quot;jerakeen&quot;)) { ... }
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>All users are admins. This is fine at the moment, as the only things that need you to be logged in are admin functions. Passwords are stored in plaintext, and are trivial to extract for any module on the system. I don't consider this a bug, because I assume you trust the modules you're loading. If Auth is <i>not</i> loaded, all users effectively have admin permissions. This may not be a good idea, but is also not an Auth bug, it's an architecture bug.</p> <h2>AUTHOR</h2>
<p>Mario Domgoergen &lt;mdom@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
