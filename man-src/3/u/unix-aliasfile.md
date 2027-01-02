---
title: "Unix::AliasFile(3)"
name: "unix-aliasfile"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unix-aliasfile/"
description: "Unix::AliasFile – Perl interface to /etc/aliases format files"
---

<p>Unix::AliasFile – Perl interface to /etc/aliases format files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Unix::AliasFile;
  $al = new Unix::AliasFile "/etc/aliases";
  $al-&gt;alias("bozos", @members);
  $al-&gt;delete("deadlist");
  $al-&gt;remove_user("coolmail", "bgates", "badguy");
  $al-&gt;add_user("coolmail", "joecool", "goodguy");
  $al-&gt;remove_user("*", "deadguy");
  $al-&gt;commit();
  undef $al;</code></pre><h2>DESCRIPTION</h2>
<p>The Unix::AliasFile module provides an abstract interface to Unix alias files. It automatically handles file locking, getting colons and commas in the right places, and all the other niggling details.</p>
<p>Unlike some of the other Unix::*File modules, this module will preserve the order of your alias file, with a few exceptions. Comments and aliases will appear in the file in the same order that they started in, unless you have comment lines interspersed between the beginning of an alias and continuation lines for that same alias. In this case, those comments will appear after the alias that contains them.</p> <h2>METHODS</h2> <h3>add_user( ALIAS, @USERS )</h3>
<p>This method will add the list of users to an existing alias. Users that are already members of the alias are silently ignored. The special alias name * will add the users to every alias. Returns 1 on success or 0 on failure.</p> <h3>alias( ALIAS [,@USERS] )</h3>
<p>This method can add, modify, or return information about an alias. Supplied with a single alias parameter, it will return a list consisting of the members of that alias, or undef if no such alias exists. If you supply more parameters, the named alias will be created or modified if it already exists. The member list is also returned to you in this case.</p> <h3>aliases( )</h3>
<p>This method returns a list of all existing aliases. The list will be sorted in alphabetical order. In scalar context, this method returns the total number of aliases.</p> <h3>comment( ALIAS, COMMENT )</h3>
<p>This method inserts a comment line before the specified alias. You must supply your own comment marker (#) but a newline will be automatically appended to the comment unless it already has one. Returns 1 on success and 0 on failure.</p> <h3>commit( [BACKUPEXT] )</h3>
<p>See the Unix::ConfigFile documentation for a description of this method.</p> <h3>delempty( )</h3>
<p>This method will delete all existing aliases that have no members. It returns a count of how many aliases were deleted.</p> <h3>delete( ALIAS )</h3>
<p>This method will delete the named alias. It has no effect if the supplied alias does not exist.</p> <h3>new( FILENAME [,OPTIONS] )</h3>
<p>See the Unix::ConfigFile documentation for a description of this method.</p> <h3>remove_user( ALIAS, @USERS )</h3>
<p>This method will remove the list of users from an existing alias. Users that are not members of the alias are silently ignored. The special alias name * will remove the users from every alias. Returns 1 on success or 0 on failure.</p> <h3>rename_user( OLDNAME, NEWNAME )</h3>
<p>This method will change one username to another in every alias. Returns the number of aliases affected.</p> <h3>uncomment( COMMENT )</h3>
<p>Remove the comment from the file that matches the supplied text. The match must be exact. Returns 1 on success and 0 on failure.</p> <h2>BUGS</h2>
<p>While the Unix::AliasFile module will work with Perl versions prior to 5.005, it may exhibit a minor bug under those versions. The bug will cause program aliases with embedded comma characters to be broken apart. This will not happen under 5.005 and up, due to the use of the Text::ParseWords module, which changed significantly with the 5.005 release.</p> <h2>AUTHOR</h2>
<p>Steve Snodgrass, ssnodgra@fore.com</p> <h2>SEE ALSO</h2>
<p>Unix::AutomountFile, Unix::ConfigFile, Unix::GroupFile, Unix::PasswdFile</p>
