---
title: "File::Modified(3)"
name: "file-modified"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-modified/"
description: "File::Modified – checks intelligently if files have changed"
---

<p>File::Modified – checks intelligently if files have changed</p> <h2>SYNOPSIS</h2>
<pre><code>  use strict;
  use File::Modified;
  my $d = File::Modified-&gt;new(files=&gt;['Import.cfg','Export.cfg']);
  while (1) {
    my (@changes) = $d-&gt;changed;
    if (@changes) {
      print "$_ was changed\n" for @changes;
      $d-&gt;update();
    };
    sleep 60;
  };</code></pre><p>Second example - a script that knows when any of its modules have changed :</p><pre><code>  use File::Modified;
  my $files = File::Modified-&gt;new(files=&gt;[values %INC, $0]);
  # We want to restart when any module was changed
  exec $0, @ARGV if $files-&gt;changed();</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple mechanism for identifying when the contents of one or more files have changed. It was initially intended for programs to detect when their configuration files (or the module they rely on) have changed.</p>
<p>There are currently two methods of change detection implemented, &quot;mtime&quot; and &quot;MD5&quot;. The &quot;MD5&quot; method will fall back to use timestamps if the &quot;Digest::MD5&quot; module cannot be loaded.</p>
<p>There are a number of other modules on CPAN that provide similar functionality; they are listed in &quot;SEE ALSO&quot; below.</p>
<dl> 
<dt>new %ARGS</dt> 
<dd>Creates a new instance. The %ARGS hash has two possible keys, &quot;Method&quot;, which denotes the method used for checking as default, and &quot;Files&quot;, which takes an array reference to the filenames to watch.</dd> 
<dt>add filename, method</dt> 
<dd>Adds a new file to watch. &quot;method&quot; is the method (or rather, the subclass of &quot;File::Modified::Signature&quot;) to use to determine whether a file has changed or not. The result is either the &quot;File::Modified::Signature&quot; subclass or undef if an error occurred.</dd> 
<dt>addfile LIST</dt> 
<dd>Adds a list of files to watch. The method used for watching is the default method as set in the constructor. The result is a list of &quot;File::Modified::Signature&quot; subclasses.</dd> 
<dt>update</dt> 
<dd>Updates all signatures to the current state. All pending changes are discarded.</dd> 
<dt>changed</dt> 
<dd>Returns a list of the filenames whose files did change since the construction or the last call to &quot;update&quot; (whichever last occurred).</dd>
</dl> <h3>Signatures</h3>
<p>The module also creates a new namespace &quot;File::Signature&quot;, which sometime will evolve into its own module in its own file. A file signature is most likely of little interest to you; the only time you might want to access the signature directly is to store the signature in a file for persistence and easy comparision whether an index database is current with the actual data.</p>
<p>The interface is settled, there are two methods, &quot;as_scalar&quot; and &quot;from_scalar&quot;, that you use to freeze and thaw the signatures. The implementation of these methods is very frugal, there are no provisions made against filenames that contain weird characters like &quot;\n&quot; or &quot;|&quot; (the pipe bar), both will be likely to mess up your one-line-per-file database. An interesting method could be to URL-encode all filenames, but I will visit this topic in the next release. Also, complex (that is, non-scalar) signatures are handled rather ungraceful at the moment.</p>
<p>Currently, I'm planning to use Text::Quote as a quoting mechanism to protect against multiline filenames.</p> <h3>Adding new methods for signatures</h3>
<p>Adding a new signature method is as simple as creating a new subclass of &quot;File::Signature&quot;. See &quot;File::Signature::Checksum&quot; for a simple example. There is one point of laziness in the implementation of &quot;File::Signature&quot;, the &quot;check&quot; method can only compare strings instead of arbitrary structures (yes, there ARE things that are easier in Python than in Perl). &quot;File::Signature::Digest&quot; is a wrapper for Gisle Aas' Digest module and allows you to use any module below the &quot;Digest&quot; namespace as a signature, for example &quot;File::Signature::MD5&quot; and &quot;File::Signature::SHA1&quot;.</p> <h3>TODO</h3>
<p>* Make the simple persistence solution for the signatures better using Text::Quote.</p>
<p>* Allow complex structures for the signatures.</p>
<p>* Document &quot;File::Modified::Signature&quot; or put it down into another namespace.</p>
<p>* Extract the &quot;File::Modified::Signature&quot; subclasses out into their own file.</p>
<p>* Create an easy option to watch a whole directory tree.</p> <h3>EXPORT</h3>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>File::Monitor will watch a file or directory, invoking a callback when it changes.</p>
<p>File::Monitor::Lite is similar to File::Monitor, but can also let you know about new files being created.</p>
<p>File::Monitor::Simple watches a directory for changes to any files whose name matches a regular expression.</p>
<p>File::IfModified provides a function that can be used to check whether a file has been modified since the last time you checked.</p>
<p>File::ChangeNotify provides an API for watching all files in a given directory. It provides several mechanisms for doing this, and a base-class that you can subclass to write your own watcher.</p>
<p>File::Signature provides some lower-level functions than File::Modified, which are used to identify whether a file has changed by comparing its MD5 digest with an earlier snapshot.</p>
<p>File::Stat::Trigger will invoke one of your callbacks if the &quot;stat()&quot; details of a file change.</p>
<p>Win32::FileSystem::Watcher provides a Windows-specific solution for watching for changes to a filesystem. The documentation is extremely limited, so I can't tell if you can limit it a specific directory.</p>
<p>App::watcher comes with a script that will run a command if any of the files in a directory are changed.</p>
<p>IO::Async::File watches an open filehandle or 'named filesystem entity' for changes in its &quot;stat()&quot; fields.</p>
<p>POE::Component::DirWatch watches a directory for new files or directories, invoking a user-supplied callback function when one is seen.</p>
<p>WWW::Monitor is similar to File::Monitor, but checks URLs rather than files.</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/File-Modified&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Copyright (C) 2002 Max Maischein</p> <h2>AUTHOR</h2>
<p>Max Maischein, &lt;corion@cpan.org&gt;</p>
<p>Please contact me if you find bugs or otherwise improve the module. More tests are also very welcome !</p>
