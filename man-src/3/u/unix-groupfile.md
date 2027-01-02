---
title: "Unix::GroupFile(3)"
name: "unix-groupfile"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unix-groupfile/"
description: "Unix::GroupFile – Perl interface to /etc/group format files"
---

<p>Unix::GroupFile – Perl interface to /etc/group format files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Unix::GroupFile;
  $grp = new Unix::GroupFile "/etc/group";
  $grp-&gt;group("bozos", "*", $grp-&gt;maxgid + 1, @members);
  $grp-&gt;remove_user("coolgrp", "bgates", "badguy");
  $grp-&gt;add_user("coolgrp", "joecool", "goodguy");
  $grp-&gt;remove_user("*", "deadguy");
  $grp-&gt;passwd("bozos", $grp-&gt;encpass("newpass"));
  $grp-&gt;commit();
  undef $grp;</code></pre><h2>DESCRIPTION</h2>
<p>The Unix::GroupFile module provides an abstract interface to /etc/group format files. It automatically handles file locking, getting colons and commas in the right places, and all the other niggling details.</p>
<p>This module also handles the annoying problem (at least on some systems) of trying to create a group line longer than 512 characters. Typically this is done by creating multiple lines of groups with the same GID. When a new GroupFile object is created, all members of groups with the same GID are merged into a single group with a name corresponding to the first name found in the file for that GID. When the file is committed, long groups are written out as multiple lines of no more than 512 characters, with numbers appended to the group name for the extra lines.</p> <h2>METHODS</h2> <h3>add_user( GROUP, @USERS )</h3>
<p>This method will add the list of users to an existing group. Users that are already members of the group are silently ignored. The special group name * will add the users to every group. Returns 1 on success or 0 on failure.</p> <h3>commit( [BACKUPEXT] )</h3>
<p>See the Unix::ConfigFile documentation for a description of this method.</p> <h3>delete( GROUP )</h3>
<p>This method will delete the named group. It has no effect if the supplied group does not exist.</p> <h3>encpass( PASSWORD )</h3>
<p>See the Unix::ConfigFile documentation for a description of this method.</p> <h3>gid( GROUP [,GID] )</h3>
<p>Read or modify a group's GID. Returns the GID in either case. Note that it is illegal to change a group's GID to a GID that is already in use by another group. In this case, the method returns undef.</p> <h3>group( GROUP [,PASSWD, GID, @USERS] )</h3>
<p>This method can add, modify, or return information about a group. Supplied with a single group parameter, it will return a list consisting of (PASSWORD, GID, @MEMBERS), or undef if no such group exists. If you supply at least three parameters, the named group will be created or modified if it already exists. The list is also returned to you in this case. Note that it is illegal to specify a GID that is already in use by another group. In this case, the method returns undef.</p> <h3>groups( [SORTBY] )</h3>
<p>This method returns a list of all existing groups. By default the list will be sorted in order of the GIDs of the groups. You may also supply &quot;name&quot; as a parameter to the method to get the list sorted by group name. In scalar context, this method returns the total number of groups.</p> <h3>maxgid( )</h3>
<p>This method returns the maximum GID in use by all groups.</p> <h3>members( GROUP [,@USERS] )</h3>
<p>Read or modify the list of members associated with a group. If you specify any users when you call the method, all existing members of the group are removed and your list becomes the new set of members. In scalar context, this method returns the total number of members in the group.</p> <h3>new( FILENAME [,OPTIONS] )</h3>
<p>See the Unix::ConfigFile documentation for a description of this method.</p> <h3>passwd( GROUP [,PASSWD] )</h3>
<p>Read or modify a group's password. Returns the encrypted password in either case. If you have a plaintext password, use the encpass method to encrypt it before passing it to this method.</p> <h3>remove_user( GROUP, @USERS )</h3>
<p>This method will remove the list of users from an existing group. Users that are not members of the group are silently ignored. The special group name * will remove the users from every group. Returns 1 on success or 0 on failure.</p> <h3>rename_user( OLDNAME, NEWNAME )</h3>
<p>This method will change one username to another in every group. Returns the number of groups affected.</p> <h2>AUTHOR</h2>
<p>Steve Snodgrass, ssnodgra@fore.com</p> <h2>SEE ALSO</h2>
<p>Unix::AliasFile, Unix::AutomountFile, Unix::ConfigFile, Unix::PasswdFile</p>
