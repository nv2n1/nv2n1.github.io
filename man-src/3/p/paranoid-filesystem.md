---
title: "Paranoid::Filesystem(3)"
name: "paranoid-filesystem"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid-filesystem/"
description: "Paranoid::Filesystem – Filesystem Functions"
---

<p>Paranoid::Filesystem – Filesystem Functions</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid/Filesystem.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Paranoid::Filesystem;
  $rv = pmkdir("/foo/{a1,b2}");
  $rv = preadDir("/tmp", @entries);
  $rv = psubdirs("/etc", @dirList);
  $rv = pfiles("/etc", @filesList);
  $rv = ptouch("/foo/*", $tstamp);
  $rv = ptouchR("/foo", $tstamp, $follow, %errors);
  $rv = pchmod("/foo", $perms);
  $rv = pchmodR("/foo", $perms, $follow, %errors);
  $rv = pchown("/foo", $user, $group);
  $rv = pchownR("/foo", $user, $group, $follow, %errors);
  $rv = prm("/foo");
  $rv = prmR("/foo", 1, %errors);
  $fullname = pwhich('ls');
  $cleaned  = pcleanPath($filename);
  $noLinks  = ptranslateLink("/etc/foo/bar.conf");
  $rv       = ptranslatePerms("ug+rwx");
  $filename = pwhich('ls');</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a few functions to make accessing the filesystem a little easier, while instituting some safety checks. If you want to enable debug tracing into each function you must set <b>PDEBUG</b> to at least 9.</p>
<p><b>pcleanPath</b>, <b>ptranslateLink</b>, and <b>ptranslatePerms</b> are only exported if this module is used with the <b>:all</b> target.</p> <h2>IMPORT LISTS</h2>
<p>This module exports the following symbols by default:</p>

<pre>    preadDir psubdirs pfiles pmkdir prm prmR ptouch
    ptouchR pchmod pchmodR pchown pchownR pwhich
</pre>
<p>The following specialized import lists also exist:</p>

<pre>    List        Members
    --------------------------------------------------------
    all         @defaults ptranslateLink pcleanPath 
                ptranslatePerms
</pre> <h2>SUBROUTINES/METHODS</h2> <h3>pmkdir</h3>
<pre>  $rv = pmkdir(&quot;/foo/{a1,b2}&quot;);
  $rv = pmkdir(&quot;/foo&quot;, 0750);
  $rv = pmkdir(&quot;/foo&quot;, 0750, %errors);
</pre>
<p>This function simulates a 'mkdir -p {path}', returning false if it fails for any reason other than the directory already being present. The second argument (permissions) is optional, but if present should be an octal number. Shell-style globs are supported as the path argument.</p>
<p>If you need to make a directory that includes characters which would normally be interpreted as shell expansion characters you can offer a <b>Paranoid::Glob</b> object as the path argument instead. Creating such an object while passing it a <i>literal</i> value will prevent any shell expansion from happening.</p>
<p>This method also allows you to call <b>pmkdir</b> with a list of directories to create, rather than just relying upon shell expansion to construct the list.</p> <h3>prm</h3>
<pre>  $rv = prm(&quot;/foo&quot;);
  $rv = prm(&quot;/foo&quot;, %errors);
</pre>
<p>This function unlinks non-directories and rmdir's directories.</p>
<p>File arguments are processed through Paranoid::Glob and expanded into multiple targets if globs are detected. You can also use a Paranoid::Glob object with a multitude of entities to delete instead of a string.</p>
<p>The optional second argument is a hash in which any error messages is stored (with the file/directory name as the key). Attempting to delete something that's not present is not considered a failure.</p> <h3>prmR</h3>
<pre>  $rv = prmR(&quot;/foo&quot;);
  $rv = prmR(&quot;/foo&quot;, 1);
  $rv = prmR(&quot;/foo&quot;, 1, %errors);
</pre>
<p>This function works the same as <b>prm</b> but performs a recursive delete, similar to &quot;rm -r&quot; on the command line. An optional second argument determines if symbolic links are followed and the targets also recursively deleted.</p> <h3>preadDir</h3>
<pre>  $rv = preadDir(&quot;/tmp&quot;, @entries);
  $rv = preadDir(&quot;/tmp&quot;, @entries, 1);
</pre>
<p>This function populates the passed array with the contents of the specified directory. If there are any problems reading the directory the return value will be false and a string explaining the error will be stored in <b>Paranoid::ERROR</b>.</p>
<p>All entries in the returned list will be prefixed with the directory name. An optional third boolean argument can be given to filter out symlinks from the results.</p> <h3>psubdirs</h3>
<pre>  $rv = psubdirs(&quot;/etc&quot;, @dirList);
</pre>
<p>This function calls <b>preadDir</b> in the background and filters the list for directory (or symlinks to) entries. It also returns a true if the command was processed with no problems, and false otherwise.</p>
<p>Like <b>preadDir</b> an optional third boolean argument can be passed that causes symlinks to be filtered out.</p> <h3>pfiles</h3>
<pre>  $rv = pfiles(&quot;/etc&quot;, @filesList);
</pre>
<p>This function calls <b>preadDir</b> in the background and filters the list for file (or symlinks to) entries. It also returns a true if the command was processed with no problems, and false otherwise.</p>
<p>Like <b>preadDir</b> an optional third boolean argument can be passed that causes symlinks to be filtered out.</p> <h3>pcleanPath</h3>
<pre>  $cleaned = pcleanPath($filename);
</pre>
<p>This function takes a filename and cleans out any '.', '..', and '//+' occurrences within the path. It does not remove '.' or '..' as the first path element, however, in order to preserve the root of the relative path.</p>
<p><b>NOTE:</b> this function does not do any checking to see if the passed filename/path actually exists or is valid in any way. It merely removes the unnecessary artifacts from the string.</p>
<p>If you're resolving an existing filename and want symlinks resolved to the real path as well you might be interested in <b>Cwd</b>'s <b>realpath</b> function instead.</p> <h3>ptranslateLink</h3>
<pre>  $noLinks = ptranslateLink(&quot;/etc/foo/bar.conf&quot;);
</pre>
<p>This functions tests if passed filename is a symlink, and if so, translates it to the final target. If a second argument is passed and evaluates to true it will check every element in the path and do a full translation to the final target.</p>
<p>The final target is passed through pcleanPath beforehand to remove any unneeded path artifacts. If an error occurs (like circular link references or the target being nonexistent) this function will return undef. You can retrieve the reason for failure from <b>Paranoid::ERROR</b>.</p>
<p>Obviously, testing for symlinks requires testing against the filesystem, so the target must be valid and present.</p>
<p><b>Note:</b> because of the possibility that relative links are being used (including levels of '..') all links are translated fully qualified from /.</p> <h3>ptouch</h3>
<pre>  $rv = ptouch(&quot;/foo/*&quot;);
  $rv = ptouch(&quot;/foo/*&quot;, $tstamp);
  $rv = ptouch(&quot;/foo/*&quot;, $tstamp, %errors);
</pre>
<p>Simulates the UNIX touch command. Like the UNIX command this will create zero-byte files if they don't exist. The time stamp is an integer denoting the time in UNIX epoch seconds.</p>
<p>Shell-style globs are supported, as are Paranoid::Glob objects.</p>
<p>The error message from each failed operation will be placed into the passed hash using the file name as the key.</p> <h3>ptouchR</h3>
<pre>  $rv = ptouchR(&quot;/foo&quot;);
  $rv = ptouchR(&quot;/foo&quot;, $tstamp);
  $rv = ptouchR(&quot;/foo&quot;, $tstamp, $follow);
  $rv = ptouchR(&quot;/foo&quot;, $tstamp, $follow, %errors);
</pre>
<p>This function works the same as <b>ptouch</b>, but offers one additional argument (the third argument), boolean, which indicates whether or not the command should follow symlinks.</p>
<p>You cannot use this function to create new, non-existant files, this only works to update an existing directory heirarchy's mtime.</p> <h3>ptranslatePerms</h3>
<pre>  $rv = ptranslatePerms(&quot;ug+rwx&quot;);
</pre>
<p>This translates symbolic mode notation into an octal number. It fed invalid permissions it will return undef. It understands the following symbols:</p>

<pre>  u            permissions apply to user
  g            permissions apply to group
  o            permissions apply to all others
  r            read privileges
  w            write privileges
  x            execute privileges
  s            setuid/setgid (depending on u/g)
  t            sticky bit
</pre>
<p><b>EXAMPLES</b></p>

<pre>  # Add user executable privileges
  $perms = (stat &quot;./foo&quot;)[2];
  chmod $perms | ptranslatePerms(&quot;u+x&quot;), &quot;./foo&quot;;
  # Remove all world privileges
  $perms = (stat &quot;./bar&quot;)[2];
  chmod $perms ^ ptranslatePerms(&quot;o-rwx&quot;), &quot;./bar&quot;;
</pre>
<p><b>NOTE:</b> If this function is called with a numeric representation of permissions, it will return them as-is. This allows for this function to be called indiscriminately where you might be given permissions in either format, but ultimately want them only in numeric presentation.</p> <h3>pchmod</h3>
<pre>  $rv = pchmod(&quot;/foo&quot;, $perms);
  $rv = pchmod(&quot;/foo&quot;, $perms, %errors);
</pre>
<p>This function takes a given permission and applies it to every file given to it. The permission can be an octal number or symbolic notation (see <i>ptranslatePerms</i> for specifics). If symbolic notation is used the permissions will be applied relative to the current permissions on each file. In other words, it acts exactly like the <b>chmod</b> program.</p>
<p>File arguments are processed through Paranoid::Glob and expanded into multiple targets if globs are detected. or you can hand it a glob object directly.</p>
<p>The error message from each failed operation will be placed into the passed hash using the filename as the key.</p>
<p>The return value will be true unless any errors occur during the actual chmod operation including attempting to set permissions on non-existent files.</p> <h3>pchmodR</h3>
<pre>  $rv = pchmodR(&quot;/foo&quot;, $perms);
  $rv = pchmodR(&quot;/foo&quot;, $perms, $follow);
  $rv = pchmodR(&quot;/foo&quot;, $perms, $follow, %errors);
</pre>
<p>This function works the same as <b>pchmod</b>, but offers one additional argument (the third argument), boolean, which indicates whether or not the command should follow symlinks.</p> <h3>pchown</h3>
<pre>  $rv = pchown(&quot;/foo&quot;, $user);
  $rv = pchown(&quot;/foo&quot;, $user, $group);
  $rv = pchown(&quot;/foo&quot;, $user, $group, %errors);
</pre>
<p>This function takes a user and/or a named group or ID and applies it to every file given to it. If either the user or group is undefined it leaves that portion of ownership unchanged.</p>
<p>File arguments are processed through Paranoid::Glob and expanded into multiple targets if globs are detected, or you can hand it a populated glob object directly.</p>
<p>The error message from each failed operation will be placed into the passed hash using the filename as the key.</p>
<p>The return value will be true unless any errors occur during the actual chown operation including attempting to set permissions on non-existent files.</p> <h3>pchownR</h3>
<pre>  $rv = pchownR(&quot;/foo&quot;, $user);
  $rv = pchownR(&quot;/foo&quot;, $user, $group);
  $rv = pchownR(&quot;/foo&quot;, $user, $group, $follow);
  $rv = pchownR(&quot;/foo&quot;, $user, $group, $follow, %errors);
</pre>
<p>This function works the same as <b>pchown</b>, but requires one additional argument (the fourth argument), boolean, which indicates whether or not the command should follow symlinks.</p> <h3>pwhich</h3>
<pre>  $fullname = pwhich('ls');
</pre>
<p>This function tests each directory in your path for a binary that's both readable and executable by the effective user. It will return only one match, stopping the search on the first match. If no matches are found it will return undef.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Cwd</dd> 
<dt>o</dt> 
<dd>Errno</dd> 
<dt>o</dt> 
<dd>Fcntl</dd> 
<dt>o</dt> 
<dd>Paranoid</dd> 
<dt>o</dt> 
<dd>Paranoid::Debug</dd> 
<dt>o</dt> 
<dd>Paranoid::Glob</dd> 
<dt>o</dt> 
<dd>Paranoid::Input</dd> 
<dt>o</dt> 
<dd>Paranoid::IO</dd> 
<dt>o</dt> 
<dd>Paranoid::Process</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p><b>ptranslateLink</b> is probably pointless for 99% of the uses out there, you're better off using <b>Cwd</b>'s <b>realpath</b> function instead. The only thing it can do differently is translating a single link itself, without translating any additional symlinks found in the preceding path. But, again, you probably won't want that in most circumstances.</p>
<p>All of the <b>*R</b> recursive functions have the potential to be very expensive in terms of memory usage. In an attempt to be fast (and reduce excessive function calls and stack depth) it utilizes Paranoid::Glob's <b>recurse</b> method. In essence, this means that the entire directory tree is loaded into memory at once before any operations are performed.</p>
<p>For the most part functions meant to simulate userland programs try to act just as those programs would in a shell environment. That includes filtering arguments through shell globbing expansion, etc. Should you have a filename that should be treated as a literal string you should put it into a Paranoid::Glob object as a literal first, and then hand the glob to the functions.</p> <h2>AUTHOR</h2>
<p>Arthur Corliss (corliss@digitalmages.com)</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is free software. Similar to Perl, you can redistribute it and/or modify it under the terms of either:</p>

<pre>  a)     the GNU General Public License
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt; as published by the 
         Free Software Foundation &lt;http://www.fsf.org/&gt;; either version 1
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt;, or any later version
         &lt;https://www.gnu.org/licenses/license-list.html#GNUGPL&gt;, or
  b)     the Artistic License 2.0
         &lt;https://opensource.org/licenses/Artistic-2.0&gt;,
</pre>
<p>subject to the following additional term: No trademark rights to &quot;Paranoid&quot; have been or are conveyed under any of the above licenses. However, &quot;Paranoid&quot; may be used fairly to describe this unmodified software, in good faith, but not as a trademark.</p>
<p>(c) 2005 - 2020, Arthur Corliss (corliss@digitalmages.com) (tm) 2008 - 2020, Paranoid Inc. (www.paranoid.com)</p>
