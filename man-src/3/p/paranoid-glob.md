---
title: "Paranoid::Glob(3)"
name: "paranoid-glob"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid-glob/"
description: "Paranoid::Glob – Paranoid Glob objects"
---

<p>Paranoid::Glob – Paranoid Glob objects</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid/Glob.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>    $obj = Paranoid::Glob-&gt;new(
           globs       =&gt; [ qw(/lib/* /sbin/* /etc/foo.conf) ],
           literals    =&gt; [ qw(/tmp/{sadssde-asdfak}) ],
           );
    print "Expanded globs:\n\t", join("\n\t", @$obj);
    $rv = $obj-&gt;addGlobs(qw(/etc/* /bin/*));
    $rv = $obj-&gt;addLiterals(qw(/etc/foo.conf));
    $obj-&gt;consolidate;
    @existing       = $obj-&gt;exists;
    @readable       = $obj-&gt;readable;
    @writable       = $obj-&gt;writable;
    @executable     = $obj-&gt;executable;
    @owned          = $obj-&gt;owned;
    @directories    = $obj-&gt;directories;
    @files          = $obj-&gt;files;
    @symlinks       = $obj-&gt;symlinks;
    @pipes          = $obj-&gt;pipes;
    @sockets        = $obj-&gt;sockets;
    @blockDevs      = $obj-&gt;blockDevs;
    @charDevs       = $obj-&gt;charDevs;
    $obj-&gt;recurse(1, 1);</code></pre><h2>DESCRIPTION</h2>
<p>The primary purpose of these objects is to allow an easy way to detaint a list of files and/or directories while performing shell expansion of names. It does this with a caveat, however. If a given file or directory name exists on the file system as a literal string (regardless of whether it has shell expansion characters in it) it will be added as such. It is only filtered through <b>bsd_glob</b> if it does not exist on the file system.</p>
<p>The objects can also be created with instructions to explicitly treat all names as literal strings.</p>
<p>Any undef or zero-length strings passed in the files array are silently removed.</p>
<p>As a convenience subsets of the expanded files can be returned based on the common <b>stat</b>/<b>lstat</b> tests. Please note the obvious caveats, however: asking for a list of directories will fail to list directories if the effective user does not have privileges to read the parent directory, etc. This is no different than performing '-d', etc., directly. If you care about privilege/permission issues you shouldn't use these methods.</p>
<p>An additional method (<b>recurse</b>) falls outside of what a globbing construct should do, but it seemed too useful to leave out.</p> <h2>SUBROUTINES/METHODS</h2> <h3>new</h3>
<pre>    $obj = Paranoid::Glob-&gt;new(
           globs       =&gt; [ qw(/lib/* /sbin/* /etc/foo.conf) ],
           literals    =&gt; [ qw(/tmp/{sadssde-asdfak}) ],
           );
</pre>
<p>This class method creates a <b>Paranoid::Glob</b> object. It can be constructed with optional literal strings and/or globs to expand. All are filtered through a [[:print:]] regex for detainting. Any undefined or zero-length strings are silently removed from the arrays.</p>
<p>The object reference is a blessed array reference, which is populated with the expanded (or literal) globs, making it easy to iterate over the final list.</p>
<p>If any entry in the globs array fails to detaint this method will return undef instead of an object reference.</p> <h3>addGlobs</h3>
<pre>    $rv = $obj-&gt;addGlobs(qw(/etc/* /bin/*));
</pre>
<p>Adds more globs to the object that are detainted and filtered through <b>bsd_glob</b>. Returns false if any strings fail to detaint. All undefined or zero-length strings are silently removed.</p> <h3>addLiterals</h3>
<pre>    $rv = $obj-&gt;addLiterals(qw(/etc/foo.conf));
</pre>
<p>Adds more literal strings to the object that are detainted. Returns false if any strings fail to detaint. All undefined or zero-length strings are silently removed.</p> <h3>consolidate</h3>
<pre>    $obj-&gt;consolidate;
</pre>
<p>This method removes redundant entries and lexically sorts the contents of the glob.</p> <h3>exists</h3>
<pre>    @existing       = $obj-&gt;exists;
</pre>
<p>This object method returns a list of all entries that currently exist on the filesystem. In the case of a symlink that exists but links to a nonexistent file it returns the symlink as well.</p> <h3>readable</h3>
<pre>    @readable       = $obj-&gt;readable;
</pre>
<p>This method returns a list of all entries that are currently readable by the effective user. In the case of a symlink it returns the symlink only if the target of the symlink is readable, just as a normal <b>stat</b> or <b>-r</b> function would.</p> <h3>writable</h3>
<pre>    @writable       = $obj-&gt;writable;
</pre>
<p>This method returns a list of all entries that are currently writable by the effective user. In the case of a symlink it returns the symlink only if the target of the symlink is writable, just as a normal <b>stat</b> or <b>-w</b> function would.</p> <h3>executable</h3>
<pre>    @executable     = $obj-&gt;executable;
</pre>
<p>This method returns a list of all entries that are currently executable by the effective user. In the case of a symlink it returns the symlink only if the target of the symlink is executable, just as a normal <b>stat</b> or <b>-x</b> function would.</p> <h3>owned</h3>
<pre>    @owned          = $obj-&gt;owned;
</pre>
<p>This method returns a list of all entries that are currently owned by the effective user. In the case of a symlink it returns the symlink only if the target of the symlink is owned, just as a normal <b>stat</b> or <b>-o</b> function would.</p> <h3>directories</h3>
<pre>    @directories    = $obj-&gt;directories;
</pre>
<p>This method returns a list of all the directories. In the case of a symlink it returns the symlink if the target of the symlink is a directory, just as a normal <b>stat</b> or <b>-d</b> function would.</p> <h3>files</h3>
<pre>    @files          = $obj-&gt;files;
</pre>
<p>This method returns a list of all the files. In the case of a symlink it returns the symlink if the target of the symlink is a file, just as a normal <b>stat</b> or <b>-f</b> function would.</p> <h3>symlinks</h3>
<pre>    @symlinks       = $obj-&gt;symlinks;
</pre>
<p>This method returns a list of all the symlinks.</p> <h3>pipes</h3>
<pre>    @pipes          = $obj-&gt;pipes;
</pre>
<p>This method returns a list of all the pipes. In the case of a symlink it returns the symlink if the target of the symlink is a pipe, just as a normal <b>stat</b> or <b>-p</b> function would.</p> <h3>sockets</h3>
<pre>    @sockets        = $obj-&gt;sockets;
</pre>
<p>This method returns a list of all the sockets. In the case of a symlink it returns the symlink if the target of the symlink is a socket, just as a normal <b>stat</b> or <b>-S</b> function would.</p> <h3>blockDevs</h3>
<pre>    @blockDevs      = $obj-&gt;blockDevs;
</pre>
<p>This method returns a list of all the block device nodes. In the case of a symlink it returns the symlink if the target of the symlink is a block device node, just as a normal <b>stat</b> or <b>-b</b> function would.</p> <h3>charDevs</h3>
<pre>    @charDevs       = $obj-&gt;charDevs;
</pre>
<p>This method returns a list of all the character device nodes. In the case of a symlink it returns the symlink if the target of the symlink is a character device node, just as a normal <b>stat</b> or <b>-c</b> function would.</p> <h3>recurse</h3>
<pre>    $obj-&gt;recurse;
    $obj-&gt;recurse(1);
    $obj-&gt;recurse(1, 1);
</pre>
<p>This method with recursively load all filesystem entries underneath any directories already listed in the object. It returns true upon completion, or false if any errors occurred (such as Permission Denied).</p>
<p>Two optional boolean arguments can be passed to it:</p>

<pre>  Option1:        Follow Symlinks
  Option2:        Include &quot;Hidden&quot; directories
</pre>
<p>Both options are false by default. If Option1 (Follow Symlinks) is true any symlinks pointing to directories will be recursed into as well. Option2 in its default false setting excludes dot files or directories just as normal shell expansion would. Setting it to true causes it to include (and recurse into) hidden files and directories.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Carp</dd> 
<dt>o</dt> 
<dd>Errno</dd> 
<dt>o</dt> 
<dd>Fcntl</dd> 
<dt>o</dt> 
<dd>File::Glob</dd> 
<dt>o</dt> 
<dd>Paranoid</dd> 
<dt>o</dt> 
<dd>Paranoid::Debug</dd>
</dl>  <h2>AUTHOR</h2>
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
