---
title: "File::Util::Manual::Examples(3)"
name: "file-util-manual-examples"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-util-manual-examples/"
description: "File::Util::Manual::Examples – File::Util Examples"
---

<p>File::Util::Manual::Examples – File::Util Examples</p> <h2>VERSION</h2>
<p>version 4.201720</p> <h2>INTRODUCTION</h2>
<p>This manual subsection is fully comprised of simple examples of File::Util in greater depth than what you see in the main documentation, however to keep things simple, these examples are short, quick, and to the point.</p>
<p>For examples of full Programs using File::Util, take a look at the Cookbook at the File::Util::Cookbook.</p> <h2>EXAMPLES</h2>
<p>Many of these are demonstrated in the standalone scripts that come in the &quot;examples&quot; directory as part of this distribution.</p>
<p>Unless indicated otherwise, all of these short examples assume that you have started out with:</p>

<pre>   use File::Util;
   my $f = File::Util-&gt;new();
</pre>
<p>The variable $f is used for simplicity here in the examples. In your actual programming you should refrain from using single-letter variables and use something more obvious instead, such as $ftl or $futil</p> <h3>Get the contents of a file in a string</h3>
<pre>   my $contents = $f-&gt;load_file( 'filename' );
      -OR-
   my $contents = $f-&gt;load_file( '/path/to/filename' );
      -OR-
   my $contents = $f-&gt;load_file( 'C:\path\to\filename' );
</pre> <h3>Get the contents of a UTF-8 encoded file in a UTF-8 encoded string</h3>
<pre>   my $encoded_data = $f-&gt;load_file( 'encoded.txt' =&gt; { binmode =&gt; 'utf8' } );
</pre> <h3>Get the contents of a file in an array of lines in the file</h3>
<pre>   my @contents = $f-&gt;load_file( 'filename' =&gt; { as_lines =&gt; 1 } );
</pre> <h3>Get an open file handle for reading</h3>
<pre>   my $fh = $f-&gt;open_handle(
      file =&gt; '/some/existing/file',
      mode =&gt; 'read'
   );
      -OR-
   # ... you can also use the shorter syntax:
   my $fh = $f-&gt;open_handle( '/some/existing/file' =&gt; 'read' );
   # ... you can open a file handle to a UTF-8 encoded file too
   my $fh = $f-&gt;open_handle( 'encoded.txt' =&gt; 'read' =&gt; { binmode =&gt; 'utf8' } );
   # then use the filehandle like you would use any other file handle:
   while ( my $line = &lt;$fh&gt; ) {
      # ... do stuff with $line
   }
   close $fh or die $!;
</pre> <h3>Get an open file handle for writing</h3>
<p>Opening a file for writing (write mode) will create the file if it doesn't already exist. The file handle is automatically locked for you with <b>flock()</b> if your system supports it.</p>

<pre>   my $fh = $f-&gt;open_handle(
      file =&gt; '/some/file',
      mode =&gt; 'write'
   );
      -OR-
   # ... you can also use the shorter syntax:
   my $fh = $f-&gt;open_handle( '/some/file' =&gt; 'write' );
   # ... you can open a file handle with UTF-8 encoding support
   my $fh = $f-&gt;open_handle( '/some/file' =&gt; 'write' =&gt; { binmode =&gt; 'utf8' } );
   print $fh 'Hello world!';
   close $fh or die $!;
</pre> <h3>Write to a new or existing file</h3>
<pre>   my $content = 'Pathelogically Eclectic Rubbish Lister';
   $f-&gt;write_file( file =&gt; 'a new file.txt', content =&gt; $content );
      -OR-
   # you can use the shorter syntax:
   $f-&gt;write_file( 'a new file.txt' =&gt; $content );
      -OR-
   # write UTF-8 encoded data also.  the file will have UTF-8 encoding:
   $f-&gt;write_file( 'encoded.txt' =&gt; $encoded_data =&gt; { binmode =&gt; 'utf8' } );
</pre>
<p>You can optionally specify a bitmask for a file if it doesn't exist yet. The bitmask is combined with the user's current umask for the creation mode of the file. (You should usually omit this.)</p>

<pre>   $f-&gt;write_file(
      file    =&gt; 'C:\some\new\file.txt',
      content =&gt; $content
      bitmask =&gt; oct 777,
   );
      -OR-
   $f-&gt;write_file( 'file.txt' =&gt; $content =&gt; { bitmask =&gt; oct 777 } );
</pre> <h3>Warn if the file couldn't be written, instead of dying by default</h3>
<pre>   $f-&gt;write_file(
      'file.txt' =&gt; $content,
      {
         onfail  =&gt; 'warn',
         bitmask =&gt; oct 777
      }
   );
</pre> <h3>Conceal the error if the file couldn't be written (secure), but log it too</h3>
<pre>   # define a custom (secure) error handler
   $f-&gt;write_file(
      'file.txt' =&gt; $content =&gt;
      {
         bitmask =&gt; oct 777
         onfail  =&gt; sub {
            my ( $err, $stack ) = @_;
            # send the error message and stack trace to a logger of some kind...
            $logger-&gt;log( $err . $stack );
            # or send an email alert?
            send_email_alert_to_admin( $err ); #&lt;&lt; you'll have to write that sub
            # return undef to indicate a problem (or you could die/exit too)
            return;
         }
      }
   );
</pre> <h3>Why not first check if the file is writeable/can be created</h3>
<pre>   if ( $f-&gt;is_writable( '/root/some/file.txt' ) ) {
      # ... now create/write to the file
   }
</pre> <h3>Append to a new or existing file</h3>
<pre>   my $content = 'The fastest hunk of junk in the galaxy';
   $f-&gt;write_file(
      file    =&gt; 'mfalcon.spec',
      mode    =&gt; 'append',
      content =&gt; $content
   );
      -OR-
   $f-&gt;write_file( 'mfalcon.spec' =&gt; $content =&gt; { mode =&gt; 'append' } );
</pre> <h3>Get the names of all files and subdirectories in a directory</h3>
<pre>   # option no_fsdots excludes &quot;.&quot; and &quot;..&quot; from the list
   my @dirs_and_files = $f-&gt;list_dir( '/foo' =&gt; { no_fsdots =&gt; 1 } );
</pre> <h3>Get the names of all files and subdirectories in a directory, recursively</h3>
<pre>   my @dirs_and_files = $f-&gt;list_dir( '/foo' =&gt; { recurse =&gt; 1 } );
</pre> <h3>Do the same as above, but only to a certain maximum depth</h3>
<pre>   my @dirs_and_files =
      $f-&gt;list_dir( '/foo' =&gt; { recurse =&gt; 1, max_depth =&gt; 3 } );
</pre> <h3>Do the same, but ignore potential filesystem loops for a speed boost</h3>
<pre>   my @dirs_and_files =
      $f-&gt;list_dir( '/foo' =&gt; { recurse_fast =&gt; 1, max_depth =&gt; 3 } );
</pre> <h3>Get the names of all files (no subdirectories) in a directory</h3>
<pre>   my @dirs_and_files = $f-&gt;list_dir( '/foo' =&gt; { files_only =&gt; } );
</pre> <h3>Get the names of all subdirectories (no files) in a directory</h3>
<pre>   my @dirs_and_files = $f-&gt;list_dir( '/foo' =&gt; { dirs_only =&gt; 1 } );
</pre> <h3>Get the number of files and subdirectories in a directory</h3>
<pre>   my @dirs_and_files = $f-&gt;list_dir(
      '/foo' =&gt; { no_fsdots =&gt; 1, count_only =&gt; 1 }
   );
</pre> <h3>Get the names of files and subdirs in a directory as separate array refs</h3>
<pre>   my( $dirs, $files ) = $f-&gt;list_dir( '/foo' =&gt; { as_ref =&gt; 1 } );
      -OR-
   my( $dirs, $files ) = $f-&gt;list_dir(
      '/foo' =&gt; { dirs_as_ref =&gt; 1, files_as_ref =&gt; 1 }
   );
</pre> <h3>Load all the files in a directory into a hashref</h3>
<pre>   my $templates = $f-&gt;load_dir( '/var/www/mysite/templates' );
   # $templates now contains something like:
   # {
   #    'header.html' =&gt; '...file contents...',
   #    'body.html'   =&gt; '...file contents...',
   #    'footer.html' =&gt; '...file contents...',
   # }
   print $templates-&gt;{'header.html'};
</pre> <h3>Recursively Get the names of all files that end in '.pl'</h3>
<pre>   my @perl_files = $f-&gt;list_dir(
      '/home/scripts' =&gt; { files_match =&gt; qr/\.pl$/, recurse =&gt; 1 }
   }
</pre> <h3>Recursively get the names of all files that do NOT end in '.pl'</h3>
<p>File::Util's &quot;list_dir()&quot; method doesn't have a &quot;not_matches&quot; counterpart to the &quot;files_match&quot; parameter. This is because it doesn't need one. Perl already provides native support for negation in regular expressions. The example below shows you how to make sure a file does NOT match the pattern you provide as a subexpression in a &quot;negative zero width assertion&quot;.</p>
<p>It might sound complicated for a beginner, but it's really not that hard.</p>
<p>See the perlre documentation for more about negation in regular expressions.</p>

<pre>   # find all files that don't end in &quot;.pl&quot;
   my @other_files = $f-&gt;list_dir(
      '/home/scripts' =&gt; { files_match =&gt; qr/^(?!.*\.pl$)/, recurse =&gt; 1 }
   }
</pre> <h3>Combine several options for <b>list_dir()</b> and be awesome</h3>
<p>Find all files (not directories) that matches *any* number of given patterns (OR), whose parent directory matches *every* pattern in a list of given patterns (AND). Also make sure that the path to the files matches a list of patterns (AND).</p>

<pre>   # find the droids I'm looking for...
   my @files = $f-&gt;list_dir(
      '/home/anakin' =&gt; {
         files_match    =&gt; { or  =&gt; [ qr/droid/, qr/3p(o|O)$/i, qr/^R2/ },
         parent_matches =&gt; { and =&gt; [ qr/vader/i, qr/darth/i ] },
         path_matches   =&gt; { and =&gt; [ qr/obi-wan/i, qr/^(?!.*Qui-Gon)/ ] },
         recursive      =&gt; 1,
         files_only     =&gt; 1,
         max_depth      =&gt; 8,
      }
   );
</pre>
<p>The above example would find and return files like:</p>

<pre>   /home/anakin/mentors/obi-wan/villains/darth-vader/R2.png
   /home/anakin/mentors/obi-wan/villains/darth-vader/C3P0.dict
   /home/anakin/mentors/obi-wan/villains/darth-vader/my_droids.list
</pre>
<p>But would not return files like:</p>

<pre>   /home/anakin/mentors/Qui-Gon Jinn/villains/darth-vader/my_droids.list
</pre> <h3>Use a callback to descend through (walk) a directory tree</h3>
<p>This is a really powerful feature. Because <b>File::Util::list_dir()</b> is a higher order function, it can take other functions as arguments. We often refer to these as &quot;callbacks&quot;.</p>
<p>Any time you specify a callback, File::Util will make sure it's first argument is the name if the directory it's in (recursion), and then the second and third arguments are listrefs. The first is a list reference containing the names of all subdirectories, and the second list ref contains the names of all the files.</p>
<p>Below is a very simple example that doesn't really do much other than demonstrate the syntax. You can see more full-blown examples of callbacks in the File::Util::Cookbook</p>

<pre>   # print all subdirectories under /home/larry/
   $f-&gt;list_dir(
      '/home/larry' =&gt; {
         callback =&gt; sub { print shift @_, &quot;\n&quot; },
         recurse  =&gt; 1,
      }
   }
</pre> <h3>Get a directory tree in a hierarchical hashref</h3>
<pre>   my $tree = $f-&gt;list_dir( '/tmp' =&gt; { as_tree =&gt; 1, recurse =&gt; 1 } );
   Gives you a datastructure like:
   {
     '/' =&gt; {
              '_DIR_PARENT_' =&gt; undef,
              '_DIR_SELF_' =&gt; '/',
              'tmp' =&gt; {
                         '_DIR_PARENT_' =&gt; '/',
                         '_DIR_SELF_' =&gt; '/tmp',
                         'hJMOsoGuEb' =&gt; {
                                           '_DIR_PARENT_' =&gt; '/tmp',
                                           '_DIR_SELF_' =&gt; '/tmp/hJMOsoGuEb',
                                           'a.txt' =&gt; '/tmp/hJMOsoGuEb/a.txt',
                                           'b.log' =&gt; '/tmp/hJMOsoGuEb/b.log',
                                           'c.ini' =&gt; '/tmp/hJMOsoGuEb/c.ini',
                                           'd.bat' =&gt; '/tmp/hJMOsoGuEb/d.bat',
                                           'e.sh' =&gt; '/tmp/hJMOsoGuEb/e.sh',
                                           'f.conf' =&gt; '/tmp/hJMOsoGuEb/f.conf',
                                           'g.bin' =&gt; '/tmp/hJMOsoGuEb/g.bin',
                                           'h.rc' =&gt; '/tmp/hJMOsoGuEb/h.rc',
                                         }
                       }
            }
   }
</pre>
<p>*You can add the &quot;dirmeta&quot; option, set to 0 (false), to remove the special entries &quot;_DIR_PARENT_&quot; and &quot;_DIR_SELF_&quot; from each subdirectory branch.</p>
<p>Example:</p>

<pre>   my $tree = $f-&gt;list_dir(
      '/tmp' =&gt; { as_tree =&gt; 1, dirmeta =&gt; 0, recurse =&gt; 1 }
   );
</pre>
<p>*You can still combine the &quot;as_tree&quot; option with other options, such as the regex pattern matching options covered above, or options like &quot;recurse&quot;, or &quot;files_only&quot;.</p>
<p>*You should be careful using this feature with very large directory trees, due to the memory it might consume. Memory usage is generally low, but will grow when you use this feature for larger and larger directory trees. Bear in mind that the $ABORT_DEPTH limit applies here too (see File::Util documentation), which you can override manually by setting the &quot;abort_depth&quot; option:</p>

<pre>   # set max recursion limit to an integer value as shown below
   $f-&gt;list_dir( '/tmp' =&gt; { as_tree =&gt; 1, recurse =&gt; 1, abort_depth =&gt; 123 } );
</pre> <h3>Determine if something is a valid file name</h3>
<p>NOTE: This method is for determining if a <b>file name</b> is valid. It does not determine if a full path is valid.</p>

<pre>   print $f-&gt;valid_filename( 'foo?+/bar~@/#baz.txt' ) ? 'ok' : 'bad';
      -OR-
   print File::Util-&gt;valid_filename( 'foo?+/bar~@/#baz.txt' ) ? 'ok' : 'bad';
</pre>
<p>Like many other methods in File::Util, you can import this into your own namespace so you can call it like any other function, avoid the object-oriented syntax when you don't want or need it: (This manual doesn't duplicate the main documentation by telling you every method you can import -- see the @EXPORT_OK section of the File::Util documentation)</p>

<pre>   use File::Util qw( valid_filename );
   if ( valid_filename( 'foo?+/bar~@/#baz.txt' ) )
   {
      print 'file name is valid';
   }
   else
   {
      print 'That file name contains illegal characters';
   }
</pre> <h3>Get the number of lines in a file</h3>
<pre>   my $linecount = $f-&gt;line_count( 'foo.txt' );
</pre> <h3>Split a file path into its parts</h3>
<p>This method works differently than <b>atomize_path()</b>. With this method, you get not just the components of the path, but each element in the form of a list. The path will be split into the following pieces: (path root, if it exists, each subdirectory in the path, and the final file/directory )</p>

<pre>   use File::Util qw( split_path );
   print &quot;$_\n&quot; for split_path( q{C:\foo\bar\baz\flarp.pl} )
      -OR-
   print &quot;$_\n&quot; for $f-&gt;split_path( q{C:\foo\bar\baz\flarp.pl} )
      -OR-
   print &quot;$_\n&quot; for File::Util-&gt;split_path( q{C:\foo\bar\baz\flarp.pl} )
   The output of all of the above commands is:
      C:\
      foo
      bar
      baz
      flarp.pl
</pre>
<p>Above you see examples working on Windows-type paths. Below are some examples using *nix-style paths:</p>

<pre>   print &quot;$_\n&quot; for split_path( '/I/am/your/father/NOOOO' )
   The output of all of the above commands is:
      /
      I
      am
      your
      father
      NOOOO
</pre> <h3>Strip the path from a file name</h3>
<pre>   # On Windows
   #  (prints &quot;hosts&quot;)
   my $path = $f-&gt;strip_path( 'C:\WINDOWS\system32\drivers\etc\hosts' );
   # On Linux/Unix
   #  (prints &quot;perl&quot;)
   print $f-&gt;strip_path( '/usr/bin/perl' );
   # On a Mac
   #  (prints &quot;baz&quot;)
   print $f-&gt;strip_path( 'foo:bar:baz' );
      -OR-
   use File::Util qw( strip_path );
   print strip_path( '/some/file/name' ); # prints &quot;name&quot;
</pre> <h3>Get the path preceding a file name</h3>
<pre>   # On Windows
   #  (prints &quot;C:\WINDOWS\system32\drivers\etc&quot;)
   my $path = $f-&gt;return_path( 'C:\WINDOWS\system32\drivers\etc\hosts' );
   # On Linux/Unix
   #  (prints &quot;/usr/bin&quot;)
   print $f-&gt;return_path( '/usr/bin/perl' );
   # On a (very, very old) Mac
   #  (prints &quot;foo:bar&quot;)
   print $f-&gt;return_path( 'foo:bar:baz' );
</pre> <h3>Find out if the host system can use flock</h3>
<pre>   use File::Util qw( can_flock );
   print can_flock;
      -OR-
   print File::Util-&gt;can_flock;
      -OR-
   print $f-&gt;can_flock;
</pre> <h3>Find out if the host system needs to call binmode on binary files</h3>
<pre>   use File::Util qw( needs_binmode );
   print needs_binmode;
      -OR-
   print File::Util-&gt;needs_binmode;
      -OR-
   print $f-&gt;needs_binmode;
</pre> <h3>Find out if a file can be opened for read (based on file permissions)</h3>
<pre>   my $is_readable = $f-&gt;is_readable( 'foo.txt' );
</pre> <h3>Find out if a file can be opened for write (based on file permissions)</h3>
<pre>   my $is_writable = $f-&gt;is_writable( 'foo.txt' );
</pre> <h3>Escape illegal characters in a potential file name (and its path)</h3>
<pre>   # prints &quot;C__WINDOWS_system32_drivers_etc_hosts&quot;
   print $f-&gt;escape_filename( 'C:\WINDOWS\system32\drivers\etc\hosts' );
   # prints &quot;baz)__@^&quot;
   # (strips the file path from the file name, then escapes it
   print $f-&gt;escape_filename( '/foo/bar/baz)?*@^' =&gt; { strip_path =&gt; 1 } );
   # prints &quot;_foo_!_@so~me#illegal$_file&amp;(name&quot;
   # (yes, technically that is a legal filename)
   print $f-&gt;escape_filename( q{\foo*!_@so~me#illegal$*file&amp;(name} );
</pre> <h3>Find out if the host system uses EBCDIC</h3>
<pre>   use File::Util qw( ebcdic );
   print ebcdic;
      -OR-
   print File::Util-&gt;ebcdic;
      -OR-
   print $f-&gt;ebcdic;
</pre> <h3>Get the type(s) of an existent file</h3>
<pre>   use File::Util qw( file_type );
   print file_type( 'foo.exe' );
      -OR-
   print File::Util-&gt;file_type( 'bar.txt' );
      -OR-
   print $f-&gt;file_type( '/dev/null' );
</pre> <h3>Get the bitmask of an existent file</h3>
<pre>   use File::Util qw( bitmask );
   print bitmask( '/usr/sbin/sendmail' );
      -OR-
   print File::Util-&gt;bitmask( 'C:\COMMAND.COM' );
      -OR-
   print $f-&gt;bitmask( '/dev/null' );
</pre> <h3>Get time of creation for a file</h3>
<pre>   use File::Util qw( created );
   print scalar localtime created( '/usr/bin/exim' );
      -OR-
   print scalar localtime File::Util-&gt;created( 'C:\COMMAND.COM' );
      -OR-
   print scalar localtime $f-&gt;created( '/bin/less' );
</pre> <h3>Get the last access time for a file</h3>
<pre>   use File::Util qw( last_access );
   print scalar localtime last_access( '/usr/bin/exim' );
      -OR-
   print scalar localtime File::Util-&gt;last_access( 'C:\COMMAND.COM' );
      -OR-
   print scalar localtime $f-&gt;last_access( '/bin/less' );
</pre> <h3>Get the inode change time for a file</h3>
<pre>   use File::Util qw( last_changed );
   print scalar localtime last_changed( '/usr/bin/vim' );
      -OR-
   print scalar localtime File::Util-&gt;last_changed( 'C:\COMMAND.COM' );
      -OR-
   print scalar localtime $f-&gt;last_changed( '/bin/cpio' );
</pre> <h3>Get the last modified time for a file</h3>
<pre>   use File::Util qw( last_modified );
   print scalar localtime last_modified( '/usr/bin/exim' );
      -OR-
   print scalar localtime File::Util-&gt;last_modified( 'C:\COMMAND.COM' );
      -OR-
   print scalar localtime $f-&gt;last_modified( '/bin/less' );
</pre> <h3>Make a new directory, recursively if necessary</h3>
<pre>   $f-&gt;make_dir( '/var/tmp/tempfiles/foo/bar/' );
   # you can optionally specify a bitmask for the new directory.
   # the bitmask is combined with the user's current umask for the creation
   # mode of the directory.  (You should usually omit this.)
   $f-&gt;make_dir( '/var/tmp/tempfiles/foo/bar/', 0755 );
</pre> <h3>Touch a file</h3>
<pre>   use File::Util qw( touch );
   touch( 'somefile.txt' );
      -OR-
   $f-&gt;touch( '/foo/bar/baz.tmp' );
</pre> <h3>Truncate a file</h3>
<pre>   $f-&gt;trunc( '/wibble/wombat/noot.tmp' );
</pre> <h3>Get the correct path separator for the host system</h3>
<pre>   use File::Util qw( SL );
   print SL;
      -OR-
   print File::Util-&gt;SL;
      -OR-
   print $f-&gt;SL;
</pre> <h3>Get the correct newline character for the host system</h3>
<pre>   use File::Util qw( NL );
   print NL;
      -OR-
   print File::Util-&gt;NL;
      -OR-
   print $f-&gt;NL;
</pre> <h3>Choose what to do if there's a problem (die, warn, zero, undefined, subref)</h3>
<pre>   # When doing things with IO that might fail, set up good error handlers
   # &quot;Fail, these examples will...&quot;
   # If this call fails, die with an error message (*default*)
   $f-&gt;write_file( 'bobafett.txt' =&gt; $content =&gt; { onfail =&gt; 'die' } );
   # If this call fails, issue a warning to STDERR, but don't die/exit
   $f-&gt;list_dir( '/home/greivous' =&gt; { onfail =&gt; 'warn' } );
   # If this call fails, return a zero value (0), and don't die/exit
   $f-&gt;open_handle( '/home/ventress/.emacs' =&gt; { onfail =&gt; 'zero' } );
   # If this call fails, return undef, and don't die/exit
   $f-&gt;load_file( '/home/vader/darkside.manual' =&gt; { onfail =&gt; 'undefined' } );
   # If this call fails, execute the subroutine code and do whatever it says
   # This code tries to load one directory, and failing that, loads another
   $f-&gt;load_dir( '/home/palpatine/lofty_plans/' =&gt; {
         onfail =&gt; sub { return $f-&gt;load_dir( '/home/sidious/evil_plots/' ) }
      }
   );
</pre> <h2>AUTHORS</h2>
<p>Tommy Butler &lt;http://www.atrixnet.com/contact&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright(C) 2001-2013, Tommy Butler. All rights reserved.</p> <h2>LICENSE</h2>
<p>This library is free software, you may redistribute it and/or modify it under the same terms as Perl itself. For more details, see the full text of the LICENSE file that is included in this distribution.</p> <h2>LIMITATION OF WARRANTY</h2>
<p>This software is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>SEE ALSO</h2>
<p>File::Util::Manual, File::Util::Cookbook</p>
