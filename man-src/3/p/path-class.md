---
title: "Path::Class(3)"
name: "path-class"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-class/"
description: "Path::Class – Cross-platform path specification manipulation"
---

<p>Path::Class – Cross-platform path specification manipulation</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>SYNOPSIS</h2>
<pre><code>  use Path::Class;
  
  my $dir  = dir('foo', 'bar');       # Path::Class::Dir object
  my $file = file('bob', 'file.txt'); # Path::Class::File object
  
  # Stringifies to 'foo/bar' on Unix, 'foo\bar' on Windows, etc.
  print "dir: $dir\n";
  
  # Stringifies to 'bob/file.txt' on Unix, 'bob\file.txt' on Windows
  print "file: $file\n";
  
  my $subdir  = $dir-&gt;subdir('baz');  # foo/bar/baz
  my $parent  = $subdir-&gt;parent;      # foo/bar
  my $parent2 = $parent-&gt;parent;      # foo
  
  my $dir2 = $file-&gt;dir;              # bob
  # Work with foreign paths
  use Path::Class qw(foreign_file foreign_dir);
  my $file = foreign_file('Mac', ':foo:file.txt');
  print $file-&gt;dir;                   # :foo:
  print $file-&gt;as_foreign('Win32');   # foo\file.txt
  
  # Interact with the underlying filesystem:
  
  # $dir_handle is an IO::Dir object
  my $dir_handle = $dir-&gt;open or die "Can't read $dir: $!";
  
  # $file_handle is an IO::File object
  my $file_handle = $file-&gt;open($mode) or die "Can't read $file: $!";</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Path::Class&quot; is a module for manipulation of file and directory specifications (strings describing their locations, like '/home/ken/foo.txt' or 'C:\Windows\Foo.txt') in a cross-platform manner. It supports pretty much every platform Perl runs on, including Unix, Windows, Mac, VMS, Epoc, Cygwin, OS/2, and NetWare.</p>
<p>The well-known module File::Spec also provides this service, but it's sort of awkward to use well, so people sometimes avoid it, or use it in a way that won't actually work properly on platforms significantly different than the ones they've tested their code on.</p>
<p>In fact, &quot;Path::Class&quot; uses &quot;File::Spec&quot; internally, wrapping all the unsightly details so you can concentrate on your application code. Whereas &quot;File::Spec&quot; provides functions for some common path manipulations, &quot;Path::Class&quot; provides an object-oriented model of the world of path specifications and their underlying semantics. &quot;File::Spec&quot; doesn't create any objects, and its classes represent the different ways in which paths must be manipulated on various platforms (not a very intuitive concept). &quot;Path::Class&quot; creates objects representing files and directories, and provides methods that relate them to each other. For instance, the following &quot;File::Spec&quot; code:</p>

<pre> my $absolute = File::Spec-&gt;file_name_is_absolute(
                  File::Spec-&gt;catfile( @dirs, $file )
                );
</pre>
<p>can be written using &quot;Path::Class&quot; as</p>

<pre> my $absolute = Path::Class::File-&gt;new( @dirs, $file )-&gt;is_absolute;
</pre>
<p>or even as</p>

<pre> my $absolute = file( @dirs, $file )-&gt;is_absolute;
</pre>
<p>Similar readability improvements should happen all over the place when using &quot;Path::Class&quot;.</p>
<p>Using &quot;Path::Class&quot; can help solve real problems in your code too - for instance, how many people actually take the &quot;volume&quot; (like &quot;C:&quot; on Windows) into account when writing &quot;File::Spec&quot;-using code? I thought not. But if you use &quot;Path::Class&quot;, your file and directory objects will know what volumes they refer to and do the right thing.</p>
<p>The guts of the &quot;Path::Class&quot; code live in the Path::Class::File and Path::Class::Dir modules, so please see those modules' documentation for more details about how to use them.</p> <h3>EXPORT</h3>
<p>The following functions are exported by default.</p>
<dl> 
<dt>file</dt> 
<dd>A synonym for &quot;Path::Class::File-&gt;new&quot;.</dd> 
<dt>dir</dt> 
<dd>A synonym for &quot;Path::Class::Dir-&gt;new&quot;.</dd>
</dl>
<p>If you would like to prevent their export, you may explicitly pass an empty list to perl's &quot;use&quot;, i.e. &quot;use Path::Class ()&quot;.</p>
<p>The following are exported only on demand.</p>
<dl> 
<dt>foreign_file</dt> 
<dd>A synonym for &quot;Path::Class::File-&gt;new_foreign&quot;.</dd> 
<dt>foreign_dir</dt> 
<dd>A synonym for &quot;Path::Class::Dir-&gt;new_foreign&quot;.</dd> 
<dt>tempdir</dt> 
<dd>Create a new Path::Class::Dir instance pointed to temporary directory.  <pre>  my $temp = Path::Class::tempdir(CLEANUP =&gt; 1);
    </pre> <p>A synonym for &quot;Path::Class::Dir-&gt;new(File::Temp::tempdir(@_))&quot;.</p> </dd>
</dl> <h2>Notes on Cross-Platform Compatibility</h2>
<p>Although it is much easier to write cross-platform-friendly code with this module than with &quot;File::Spec&quot;, there are still some issues to be aware of.</p>
<dl> 
<dt>•</dt> 
<dd>On some platforms, notably VMS and some older versions of DOS (I think), all filenames must have an extension. Thus if you create a file called <i>foo/bar</i> and then ask for a list of files in the directory <i>foo</i>, you may find a file called <i>bar.</i> instead of the <i>bar</i> you were expecting. Thus it might be a good idea to use an extension in the first place.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ken Williams, KWILLIAMS@cpan.org</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) Ken Williams. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Path::Class::Dir, Path::Class::File, File::Spec</p>
