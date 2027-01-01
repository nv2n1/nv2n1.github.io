---
title: "File::Flat(3)"
name: "file-flat"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-flat/"
description: "File::Flat – Implements a flat filesystem"
---

<p>File::Flat – Implements a flat filesystem</p> <h2>VERSION</h2>
<p>version 1.07</p> <h2>DESCRIPTION</h2>
<p>File::Flat implements a flat filesystem. A flat filesystem is a filesystem in which directories do not exist. It provides an abstraction over any normal filesystem which makes it appear as if directories do not exist. In effect, it will automatically create directories as needed. This is create for things like install scripts and such, as you never need to worry about the existence of directories, just write to a file, no matter where it is.</p> <h3>Comprehensive Implementation</h3>
<p>The implementation of File::Flat is extremely comprehensive in scope. It has methods for all standard file interaction tasks, the -X series of tests, and some other things, such as slurp.</p>
<p>All methods are statically called, for example, to write some stuff to a file.</p>

<pre>  use File::Flat;
  File::Flat-&gt;write( 'filename', 'file contents' );
</pre> <h3>Use of other modules</h3>
<p>File::Flat tries to use more task orientated modules wherever possible. This includes the use of File::Copy, File::Copy::Recursive, File::Remove and others. These are mostly loaded on-demand.</p> <h3>Pruning and $AUTO_PRUNE</h3>
<p>&quot;Pruning&quot; is a technique where empty directories are assumed to be useless, and thus empty removed whenever one is created. Thus, when some other task has the potential to leave an empty directory, it is checked and deleted if it is empty.</p>
<p>By default File::Flat does not prune, and pruning must be done explicitly, via either the &quot;prune&quot; in File::Flat method, or by setting the second argument to the &quot;remove&quot; in File::Flat method to be true.</p>
<p>However by setting the global $AUTO_PRUNE variable to true, File::Flat will automatically prune directories at all times. You should generally use this locally, such as in the following example.</p>

<pre>  #!/usr/bin/perl
  
  use strict;
  use File::Flat;
  
  delete_files(@ARGV);
  exit();
  
  # Recursively delete and prune all files provided on the command line
  sub delete_files {
        local $File::Flat::AUTO_PRUNE = 1;
        foreach my $file ( @_ ) {
                File::Flat-&gt;remove( $file ) or die &quot;Failed to delete $file&quot;;
        }
  }
</pre> <h3>Non-Unix platforms</h3>
<p>As of version 0.97 File::Flat should work correctly on Win32. Other platforms (such as VMS) are believed to work, but require confirmation.</p> <h2>METHODS</h2> <h3>exists $filename</h3>
<p>Tests for the existence of the file. This is an exact duplicate of the -e function.</p> <h3>isaFile $filename</h3>
<p>Tests whether &quot;filename&quot; is a file. This is an exact duplicate of the -f function.</p> <h3>isaDirectory $filename</h3>
<p>Test whether &quot;filename&quot; is a directory. This is an exact duplicate of the -d function.</p> <h3>canRead $filename</h3>
<p>Does the file or directory exist, and can we read from it.</p> <h3>canWrite $filename</h3>
<p>Does the file or directory exist, and can we write to it <b>OR</b> can we create the file or directory.</p> <h3>canReadWrite $filename</h3>
<p>Does a file or directory exist, and can we both read and write it.</p> <h3>canExecute $filename</h3>
<p>Does a file or directory exist, and can we execute it.</p> <h3>canOpen $filename</h3>
<p>Is this something we can open a filehandle to. Returns true if filename exists, is a file, and we can read from it.</p> <h3>canRemove $filename</h3>
<p>Can we remove the file or directory.</p> <h3>isaText $filename</h3>
<p>Does the file &quot;filename&quot; exist, and is it a text file.</p> <h3>isaBinary $filename</h3>
<p>Does the file &quot;filename&quot; exist, and is it a binary file.</p> <h3>fileSize $filename</h3>
<p>If the file exists, returns its size in bytes. Returns undef if the file does not exist.</p> <h3>open [ $mode, ] $filename</h3>
<p>Rough analogue of the open function, but creates directories on demand as needed. Supports most of the normal options to the normal open function.</p>
<p>In the single argument form, it takes modes in the form [mode]filename. For example, all the following are valid.</p>

<pre>  File::Flat-&gt;open( 'filename' );
  File::Flat-&gt;open( '&lt;filename' );
  File::Flat-&gt;open( '&gt;filename' );
  File::Flat-&gt;open( '&gt;&gt;filename' );
  File::Flat-&gt;open( '+&lt;filename' );
</pre>
<p>In the two argument form, it takes the following</p>

<pre>  File::Flat-&gt;open( '&lt;', 'filename' );
  File::Flat-&gt;open( '&gt;', 'filename' );
  File::Flat-&gt;open( '&gt;&gt;', 'filename' );
  File::Flat-&gt;open( '+&lt;', 'filename' );
</pre>
<p>It does not support the more esoteric forms of open, such us opening to a pipe or other such things.</p>
<p>On successfully opening the file, it returns it as an IO::File object. Returns undef on error.</p> <h3>getReadHandle $filename</h3>
<p>The same as File::Flat-&gt;open( '&lt;', 'filename' )</p> <h3>getWriteHandle $filename</h3>
<p>The same as File::Flat-&gt;open( '&gt;', 'filename' )</p> <h3>getAppendHandle $filename</h3>
<p>The same as File::Flat-&gt;open( '&gt;&gt;', 'filename' )</p> <h3>getReadWriteHandle $filename</h3>
<p>The same as File::Flat-&gt;open( '+&lt;', 'filename' )</p> <h3>read $filename</h3>
<p>Opens and reads in an entire file, chomping as needed.</p>
<p>In array context, it returns an array containing each line of the file. In scalar context, it returns a reference to an array containing each line of the file. It returns undef on error.</p> <h3>slurp $filename</h3>
<p>The &quot;slurp&quot; method 'slurps' a file in. That is it attempts to read the entire file into a variable in as quick and memory efficient method as possible.</p>
<p>On success, returns a reference to a scalar, containing the entire file. Returns undef on error.</p> <h3>write $filename, ( $content | \$content | \@content )</h3>
<p>The &quot;write&quot; method is the main method for writing content to a file. It takes two arguments, the location to write to, and the content to write, in several forms.</p>
<p>If the file already exists, it will be clobbered before writing starts. If the file doesn't exists, the file and any directories will be created as needed.</p>
<p>Content can be provided in three forms. The contents of a scalar argument will be written directly to the file. You can optionally pass a reference to the scalar. This is recommended when the file size is bigger than a few thousand characters, is it does not duplicate the file contents in memory. Alternatively, you can pass the content as a reference to an array containing the contents. To ensure uniformity, &quot;write&quot; will add a newline to each line, replacing any existing newline as needed.</p>
<p>Returns true on success, and undef on error.</p> <h3>append $filename, ( $content | \$content | \@content )</h3>
<p>This method is the same as &quot;write&quot;, except that it appends to the end of an existing file ( or creates the file as needed ).</p>
<p>This is the method you should be using to write to log files, etc.</p> <h3>overwrite $filename, ( $content | \$content | \@content )</h3>
<p>Performs an atomic write over a file. It does this by writing to a temporary file, and moving the completed file over the top of the existing file ( or creating a new file as needed ). When writing to a file that is on the same partition as /tmp, this should always be atomic.</p>
<p>This method otherwise acts the same as &quot;write&quot;.</p> <h3>copy $source, $target</h3>
<p>The &quot;copy&quot; method attempts to copy a file or directory from the source to the target. New directories to contain the target will be created as needed.</p>
<p>For example &quot;&lt;File::Flat-&quot;( './this', './a/b/c/d/that' );&gt;&gt; will create the directory structure required as needed.</p>
<p>In the file copy case, if the target already exists, and is a writable file, we replace the existing file, retaining file mode and owners. If the target is a directory, we do NOT copy into that directory, unlike with the 'cp' unix command. And error is instead returned.</p>
<p>&quot;copy&quot; will also do limited recursive copying or directories. If source is a directory, and target does not exists, a recursive copy of source will be made to target. If target already exists ( file or directory ), &quot;copy&quot; will returns with an error.</p> <h3>move $source, $target</h3>
<p>The &quot;move&quot; method follows the conventions of the 'mv' command, with the exception that the directories containing target will of course be created on demand.</p> <h3>remove $filename [, $prune ]</h3>
<p>The &quot;remove&quot; method will remove a file, or recursively remove a directory.</p>
<p>If a second (true) argument is provided, then once the file or directory has been deleted, the method will the automatically work its way upwards pruning (deleting) empty and thus presumably useless directories.</p>
<p>Returns true if the deletion (and pruning if requested) was a success, or &quot;undef&quot; otherwise.</p> <h3>prune $filename</h3>
<p>For a file that has already been delete, &quot;prune&quot; will work upwards, removing any empty directories it finds.</p>
<p>For anyone familiar with CVS, it is similar to the &quot;update -P&quot; flag.</p>
<p>Returns true, or &quot;undef&quot; on error.</p> <h3>truncate $filename [, $size ]</h3>
<p>The &quot;truncate&quot; method will truncate an existing file to a particular size. A size of 0 ( zero ) is used if no size is provided. If the file does not exists, it will be created, and set to 0. Attempting to truncate a directory will fail.</p>
<p>Returns true on success, or undef on error.</p> <h3>makeDirectory $directory [, mode ]</h3>
<p>In the case where you do actually have to create a directory only, the &quot;makeDirectory&quot; method can be used to create a directory or any depth.</p>
<p>An optional file mode ( default 0755 ) can be provided.</p>
<p>Returns true on success, returns undef on error.</p> <h2>TO DO</h2>
<p>Function interface to be written, like File::Spec::Functions, to provide importable functions.</p>
<p>There's something bigger here too, I'm not exactly sure what it is, but I think there might be the beginnings of a unified filesystem interface here... FSI.pm</p> <h2>SEE ALSO</h2>
<p>File::Spec, &lt;http://ali.as/&gt;</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=File-Flat&gt; (or bug-File-Flat@rt.cpan.org &lt;mailto:bug-File-Flat@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Adam Kennedy &lt;adam@ali.as&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2002 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
