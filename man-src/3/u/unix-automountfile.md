---
title: "Unix::AutomountFile(3)"
name: "unix-automountfile"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unix-automountfile/"
description: "Unix::AutomountFile – Perl interface to automounter files"
---

<p>Unix::AutomountFile – Perl interface to automounter files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Unix::AutomountFile;
  $am = new Unix::AutomountFile "/etc/auto_home";
  $am-&gt;automount("newuser", "fileserver:/export/home/&amp;");
  $am-&gt;options("newuser", "-rw,nosuid");
  $am-&gt;delete("olduser");
  $am-&gt;commit();
  undef $am;</code></pre><h2>DESCRIPTION</h2>
<p>The Unix::AutomountFile module provides an abstract interface to automounter files. It automatically handles file locking, getting colons and commas in the right places, and all the other niggling details. WARNING: This module is probably Solaris specific at this point. I have only looked at Solaris format automount files thus far. Also, you cannot edit /etc/auto_master with this module, since it is in a different format than the other automount files.</p> <h2>METHODS</h2> <h3>add_server( MOUNT, @SERVERS )</h3>
<p>This method will add additional servers to an existing automount point. It returns 1 on success and 0 on failure.</p> <h3>automount( MOUNT [,@SERVERS] )</h3>
<p>This method can add, modify, or return information about a mount point. Supplied with a single mount parameter, it will return a list of the server entries for that mount point, or undef if no such mount exists. If you supply more than one parameter, the mount point will be created or modified if it already exists. The list is also returned to you in this case.</p> <h3>automounts( )</h3>
<p>This method returns a list of all existing mount points, sorted alphabetically. In scalar context, this method returns the total number of mount points.</p> <h3>commit( [BACKUPEXT] )</h3>
<p>See the Unix::ConfigFile documentation for a description of this method.</p> <h3>delete( MOUNT )</h3>
<p>This method will delete the named mount point. It has no effect if the supplied mount point does not exist.</p> <h3>new( FILENAME [,OPTIONS] )</h3>
<p>See the Unix::ConfigFile documentation for a description of this method.</p> <h3>options( MOUNT [,OPTIONS] )</h3>
<p>Read or modify the mount options associated with a mount point. Returns the options in either case.</p> <h3>rename( OLDNAME, NEWNAME )</h3>
<p>Renames a mount point. If NEWNAME corresponds to an existing mount point, that mount point is overwritten. Returns 0 on failure and 1 on success.</p> <h2>AUTHOR</h2>
<p>Steve Snodgrass, ssnodgra@fore.com</p> <h2>SEE ALSO</h2>
<p>Unix::AliasFile, Unix::ConfigFile, Unix::GroupFile, Unix::PasswdFile</p>
