---
title: "Privileges::Drop(3)"
name: "privileges-drop"
section: "3"
letter: "p"
url: "/docs/linux/man/3-privileges-drop/"
description: "Privileges::Drop – A module to make it simple to drop all privileges, even POSIX groups."
---

<p>Privileges::Drop – A module to make it simple to drop all privileges, even POSIX groups.</p> <h2>DESCRIPTION</h2>
<p>This module tries to simplify the process of dropping privileges. This can be useful when your Perl program needs to bind to privileged ports, etc. This module is much like Proc::UID, except that it's implemented in pure Perl. Special care has been taken to also drop saved uid on platforms that support this, currently only test on on Linux.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Privileges::Drop;
  # Do privileged stuff
  # Drops privileges and sets euid/uid to 1000 and egid/gid to 1000.
  drop_uidgid(1000, 1000);
  # Drop privileges to user nobody looking up gid and uid with getpwname
  # This also set the environment variables USER, LOGNAME, HOME and SHELL. 
  drop_privileges('nobody');</code></pre><h2>METHODS</h2>
<dl> 
<dt>drop_uidgid($uid, $gid, @groups)</dt> 
<dd>Drops privileges and sets euid/uid to $uid and egid/gid to $gid. <p>Supplementary groups can be set in @groups.</p> </dd> 
<dt>drop_privileges($user)</dt> 
<dd>Drops privileges to the $user, looking up gid and uid with getpwname and calling <b>drop_uidgid()</b> with these arguments. <p>The environment variables USER, LOGNAME, HOME and SHELL are also set to the values returned by getpwname.</p> <p>Returns the $uid and $gid on success and dies on error.</p> <p>NOTE: If <b>drop_privileges()</b> is called when you don't have root privileges it will just return undef;</p> </dd>
</dl> <h2>NOTES</h2>
<p>As this module only uses Perl's built-in functions, it relies on them to work correctly. That means setting $GID and $EGID should also call <b>setgroups()</b>, something that might not have been the case before Perl 5.004. So if you are running an older version, Proc::UID might be a better choice.</p> <h2>AUTHOR</h2>
<p>Troels Liebe Bentsen &lt;tlb@rapanden.dk&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright(C) 2007-2009 Troels Liebe Bentsen</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
