---
title: "Unix::PasswdFile(3)"
name: "unix-passwdfile"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unix-passwdfile/"
description: "Unix::PasswdFile – Perl interface to /etc/passwd format files"
---

<p>Unix::PasswdFile – Perl interface to /etc/passwd format files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Unix::PasswdFile;
  $pw = new Unix::PasswdFile "/etc/passwd";
  $pw-&gt;user("joeblow", $pw-&gt;encpass("secret"), $pw-&gt;maxuid + 1, 10,
            "Joe Blow", "/export/home/joeblow", "/bin/ksh");
  $pw-&gt;delete("deadguy");
  $pw-&gt;passwd("johndoe", $pw-&gt;encpass("newpass"));
  foreach $user ($pw-&gt;users) {
      print "Username: $user, Full Name: ", $pw-&gt;gecos($user), "\n";
  }
  $pw-&gt;commit();
  undef $pw;</code></pre><h2>DESCRIPTION</h2>
<p>The Unix::PasswdFile module provides an abstract interface to /etc/passwd format files. It automatically handles file locking, getting colons in the right places, and all the other niggling details.</p> <h2>METHODS</h2> <h3>commit( [BACKUPEXT] )</h3>
<p>See the Unix::ConfigFile documentation for a description of this method.</p> <h3>delete( USERNAME )</h3>
<p>This method will delete the named user. It has no effect if the supplied user does not exist.</p> <h3>encpass( PASSWORD )</h3>
<p>See the Unix::ConfigFile documentation for a description of this method.</p> <h3>gecos( USERNAME [,GECOS] )</h3>
<p>Read or modify a user's GECOS string (typically their full name). Returns the GECOS string in either case.</p> <h3>gid( USERNAME [,GID] )</h3>
<p>Read or modify a user's GID. Returns the GID in either case.</p> <h3>home( USERNAME [,HOMEDIR] )</h3>
<p>Read or modify a user's home directory. Returns the home directory in either case.</p> <h3>maxuid( [IGNORE] )</h3>
<p>This method returns the maximum UID in use by all users. If you pass in the optional IGNORE parameter, it will ignore all UIDs greater or equal to IGNORE when doing this calculation. This is useful for excluding accounts like nobody.</p> <h3>new( FILENAME [,OPTIONS] )</h3>
<p>See the Unix::ConfigFile documentation for a description of this method.</p> <h3>passwd( USERNAME [,PASSWD] )</h3>
<p>Read or modify a user's password. Returns the encrypted password in either case. If you have a plaintext password, use the encpass method to encrypt it before passing it to this method.</p> <h3>rename( OLDNAME, NEWNAME )</h3>
<p>This method changes the username for a user. If NEWNAME corresponds to an existing user, that user will be overwritten. It returns 0 on failure and 1 on success.</p> <h3>shell( USERNAME [,SHELL] )</h3>
<p>Read or modify a user's shell. Returns the shell in either case.</p> <h3>uid( USERNAME [,UID] )</h3>
<p>Read or modify a user's UID. Returns the UID in either case.</p> <h3>user( USERNAME [,PASSWD, UID, GID, GECOS, HOMEDIR, SHELL] )</h3>
<p>This method can add, modify, or return information about a user. Supplied with a single username parameter, it will return a six element list consisting of (PASSWORD, UID, GID, GECOS, HOMEDIR, SHELL), or undef if no such user exists. If you supply all seven parameters, the named user will be created or modified if it already exists. The six element list is also returned to you in this case.</p> <h3>users( [SORTBY] )</h3>
<p>This method returns a list of all existing usernames. By default the list will be sorted in order of the UIDs of the users. You may also supply &quot;name&quot; as a parameter to the method to get the list sorted by username. In scalar context, this method returns the total number of users.</p> <h2>AUTHOR</h2>
<p>Steve Snodgrass, ssnodgra@fore.com</p> <h2>SEE ALSO</h2>
<p>Unix::AliasFile, Unix::AutomountFile, Unix::ConfigFile, Unix::GroupFile</p>
