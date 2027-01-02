---
title: "Path::Class::File::Stat(3)"
name: "path-class-file-stat"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-class-file-stat/"
description: "Path::Class::File::Stat – test whether the file beneath a Path::Class::File object has changed"
---

<p>Path::Class::File::Stat – test whether the file beneath a Path::Class::File object has changed</p> <h2>SYNOPSIS</h2>
<pre><code>  use Path::Class::File::Stat;
  my $file = Path::Class::File::Stat-&gt;new('path','to','file');
  
  # $file has all the magic of Path::Class::File
  
  # sometime later
  if ($file-&gt;changed) {
    # do something provocative
  }</code></pre><h2>DESCRIPTION</h2>
<p>Path::Class::File::Stat is a simple extension of Path::Class::File. Path::Class::File::Stat is useful in long-running programs (as under mod_perl) where you might have a file handle opened and want to check if the underlying file has changed.</p> <h2>METHODS</h2>
<p>Path::Class::File::Stat extends Path::Class::File objects in the following ways.</p> <h3>use_md5</h3>
<p>Calling this method will attempt to load Digest::MD5 and use that in addition to <b>stat()</b> for creating file signatures. This is similar to how File::Modified works.</p> <h3>changed</h3>
<p>Returns the previously cached File::stat object if the file's device number and inode number have changed, or if the modification time or size has changed, or if <b>use_md5()</b> is on, the MD5 signature of the file's contents has changed.</p>
<p>Returns 0 (false) otherwise.</p>
<p>While File::Modified uses a MD5 signature of the <b>stat()</b> of a file to determine if the file has changed, <b>changed()</b> uses a simpler (and probably more naive) algorithm. If you need a more sophisticated way of determining if a file has changed, use the <b>restat()</b> method and compare the cached File::stat object it returns with the current File::stat object.</p>
<p>Example of your own <b>changed()</b> logic:</p>

<pre> my $oldstat = $file-&gt;restat;
 my $newstat = $file-&gt;stat;
 # compare $oldstat and $newstat any way you like
</pre>
<p>Or just use File::Modified instead.</p> <h3>restat</h3>
<p>Re-cache the File::stat object in the Path::Class::File::Stat object. Returns the previously cached File::stat object.</p>
<p>The <b>changed()</b> method calls this method internally if <b>changed()</b> is going to return true.</p> <h2>SEE ALSO</h2>
<p>Path::Class, Path::Class::File, File::Signature, File::Modified</p> <h2>AUTHOR</h2>
<p>Peter Karman, &lt;karman@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006, 2013 by Peter Karman</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
