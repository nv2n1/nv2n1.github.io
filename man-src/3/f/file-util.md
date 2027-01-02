---
title: "File::Util(3)"
name: "file-util"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-util/"
description: "File::Util – Easy, versatile, portable file handling"
---

<p>File::Util – Easy, versatile, portable file handling</p> <h2>VERSION</h2>
<p>version 4.201720</p> <h2>DESCRIPTION</h2>
<p>File::Util provides a comprehensive toolbox of utilities to automate all kinds of common tasks on files and directories. Its purpose is to do so in the most <b>portable</b> manner possible so that users of this module won't have to worry about whether their programs will work on other operating systems and/or architectures. It works on Linux, Windows, Mac, BSD, Unix and others.</p>
<p>File::Util is written <b>purely in Perl</b>, and requires no compiler or make utility on your system in order to install and run it. It loads a minimal amount of code when used, only pulling in support for lesser-used methods on demand. It has no dependencies other than what comes installed with Perl itself.</p>
<p>File::Util also aims to be as backward compatible as possible, running without problems on Perl installations as old as 5.006. You are encouraged to run File::Util on Perl version 5.8 and above.</p>
<p>After browsing this document, please have a look at the other documentation. <i>(See DOCUMENTATION section below.)</i></p> <h2>SYNOPSIS</h2>
<pre><code>   # use File::Util in your program
   use File::Util;
   # create a new File::Util object
   my $f = File::Util-&gt;new();
   # read file into a variable
   my $content = $f-&gt;load_file( 'some_file.txt' );
   # write content to a file
   $f-&gt;write_file( 'some_other_file.txt' =&gt; 'Hello world!' );
   # get the contents of a directory, 3 levels deep
   my @songs = $f-&gt;list_dir( '~/Music' =&gt; { recurse =&gt; 1, max_depth =&gt; 3 } );</code></pre><h2>DOCUMENTATION</h2>
<p>You can do much more with File::Util than the examples above. For an explanation of all the features available to you, take a look at these other reference materials:</p>
<dl> 
<dt><b>Examples</b></dt> 
<dd>The File::Util::Manual::Examples document has a long list of small, reusable code snippets and techniques to use in your own programs. This is the &quot;cheat sheet&quot;, and is a great place to get started quickly. Almost everything you need is here.</dd> 
<dt><b>Complete API Reference</b></dt> 
<dd>The File::Util::Manual is the complete reference document explaining every available feature and object method. Use this to look up the full information on any given feature when the examples aren't enough.</dd> 
<dt><b>Cookbook</b></dt> 
<dd>The File::Util::Cookbook contains examples of complete, working programs that use File::Util to easily accomplish tasks which require file handling.</dd>
</dl> <h2>BASIC USAGE</h2> <h3>Getting Started</h3>
<pre>   # use File::Util in your program
   use File::Util;
   # ...you can optionally enable File::Util's diagnostic error messages:
   # (see File::Util::Manual section regarding diagnostics)
   use File::Util qw( :diag );
   # create a new File::Util object
   my $f = File::Util-&gt;new();
   # ...you can enable diagnostics for individual objects:
   $f = File::Util-&gt;new( diag =&gt; 1 );
</pre> <h3>File Operations</h3>
<pre>   # load file content into a scalar variable as raw text
   my $content = $f-&gt;load_file( 'somefile.txt' );
   # read a binary file the same way
   my $binary_content = $f-&gt;load_file( 'barking-cat.mp4' );
   # write a raw text file
   $f-&gt;write_file( 'somefile.txt' =&gt; $content );
   # ...and write a binary file, using some other options as well
   $f-&gt;write_file(
      'llama.jpg' =&gt; $picture_data =&gt; { binmode =&gt; 1, bitmask =&gt; oct 644 }
   );
   # ...or write a file with UTF-8 encoding (unicode support)
   $f-&gt;write_file( 'encoded.txt' =&gt; qq(\x{c0}) =&gt; { binmode =&gt; 'utf8' } );
   # load a file into an array, line by line
   my @lines = $f-&gt;load_file( 'file.txt' =&gt; { as_lines =&gt; 1 } );
   # see if you have permission to write to a file, then append to it
   if ( $f-&gt;is_writable( 'captains.log' ) ) {
      my $fh = $f-&gt;open_handle( 'captains.log' =&gt; 'append' );
      print $fh &quot;Captain's log, stardate 41153.7.  Our destination is...&quot;;
      close $fh or die $!;
   }
   else { # ...or warn the crew
      warn &quot;Trouble on the bridge, the Captain can't access his log!&quot;;
   }
   # get the number of lines in a file
   my $log_line_count = $f-&gt;line_count( '/var/log/messages' );
</pre> <h3>File Handles</h3>
<pre>   # get an open file handle for reading
   my $fh = $f-&gt;open_handle( 'Ian likes cats.txt' =&gt; 'read' );
   while ( my $line = &lt;$fh&gt; ) { # read the file, line by line
      # ... do stuff
   }
   # get an open file handle for writing the same way
   $fh = $f-&gt;open_handle( 'John prefers dachshunds.txt' =&gt; 'write' );
   # You add the option to turn on UTF-8 strict encoding for your reads/writes
   $fh = $f-&gt;open_handle(
      'John prefers dachshunds.txt' =&gt; 'write' =&gt; { binmode =&gt; 'utf8' }
   );
   print $fh &quot;Bob is happy! \N{U+263A}&quot;; # &lt;&lt; unicode smiley face!
   # you can use sysopen to get low-level with your file handles if needed
   $fh = $f-&gt;open_handle(
      'alderaan.txt' =&gt; 'rwclobber' =&gt; { use_sysopen =&gt; 1 }
   );
   syswrite $fh, &quot;that's no moon&quot;;
   # ...You can use any of these syswrite modes with open_handle():
   # read, write, append, rwcreate, rwclobber, rwappend, rwupdate, and trunc
</pre>
<p>PLEASE NOTE that as of Perl 5.23, it is deprecated to mix system IO (sysopen/syswrite/sysread/sysseek) with utf8 binmode (see perldoc perlport). As such, File::Util will no longer allow you to do this after version 4.132140. Please see notes on UTF-8 and encoding further below.</p>

<pre>   # ...THIS WILL NOW FAIL!
   $f-&gt;open_handle(
      'somefile.txt' =&gt; 'write' =&gt; { use_sysopen =&gt; 1, binmode =&gt; 'utf8' }
   );
</pre> <h3>Directories</h3>
<pre>   # get a listing of files, recursively, skipping directories
   my @files = $f-&gt;list_dir( '/var/tmp' =&gt; { files_only =&gt; 1, recurse =&gt; 1 } );
   # get a listing of text files, recursively
   my @textfiles = $f-&gt;list_dir(
      '/var/tmp' =&gt; {
         files_match =&gt; qr/\.txt$/,
         files_only  =&gt; 1,
         recurse     =&gt; 1,
      }
   );
   # walk a directory, using an anonymous function or function ref as a callback
   $f-&gt;list_dir( '/home/larry' =&gt; {
      recurse  =&gt; 1,
      callback =&gt; sub {
         my ( $selfdir, $subdirs, $files ) = @_;
         # do stuff ...
      },
   } );
   # get an entire directory tree as a hierarchal datastructure reference
   my $tree = $f-&gt;list_dir( '/my/podcasts' =&gt; { as_tree =&gt; 1 } );
</pre> <h3>Getting Information About Files</h3>
<pre>   print 'My file has a bitmask of ' . $f-&gt;bitmask( 'my.file' );
   print 'My file is a ' . join(', ', $f-&gt;file_type( 'my.file' )) . &quot; file.&quot;;
   warn 'This file is binary!' if $f-&gt;is_bin( 'my.file' );
   print 'My file was last modified on ' .
      scalar localtime $f-&gt;last_modified( 'my.file' );
</pre> <h3>Getting Information About Your System's IO Capabilities</h3>
<pre>   # Does your running Perl support unicode?
   print 'I support unicode' if $f-&gt;can_utf8;
   # Can your system use file locking?
   print 'I can use flock' if $f-&gt;can_flock;
   # The correct directory separator for your system
   print 'The correct directory separator for this system is ' . $f-&gt;SL;
   # Does your platform require binmode for all IO?
   print 'I always need binmode' if $f-&gt;needs_binmode;
   # Is your system an EBCDIC platform?  (see perldoc perlebcdic)
   print 'This is an EBCDIC platform, so be careful!' if $f-&gt;EBCDIC;
</pre>
<p>...See the File::Util::Manual for more details and features like advanced pattern matching in directories, callbacks, directory walking, user-definable error handlers, and more.</p> <h3>File Encoding and UTF-8</h3>
<p>If you want to read/write in UTF-8, you can do that:</p>

<pre>   $ftl-&gt;load_file( 'file.txt' =&gt; $content =&gt; { binmode =&gt; 'utf8' } );
   $ftl-&gt;write_file( 'file.txt' =&gt; $content =&gt; { binmode =&gt; 'utf8' } );
   $ftl-&gt;open_handle( 'file.txt' =&gt; 'read' =&gt; { binmode =&gt; 'utf8' } );
   # ...and so on
</pre>
<p>Only use &quot;binmode =&gt; 'utf8'&quot; for text.</p>
<p>Encoding and IO layers (sometimes called disciplines) can become complex. It's not something you usually need to worry about unless you wish to really fine tune File::Util's behavior beyond what are very suitable, portable defaults, or accomplish very specific tasks like encoding conversions.</p>
<p>You're free to specify any binmode you like, or allow File::Util to use the system's default IO layering. It will automatically use the &quot;:raw&quot; pseudo layer when reading files that are binary, unless specifically told to use something different.</p>
<p>You can control things as shown in the examples below:</p>

<pre>   $ftl-&gt;load_file( 'file.txt' =&gt; $content =&gt; { binmode =&gt; SPEC } );
   $ftl-&gt;write_file( 'file.txt' =&gt; $content =&gt; { binmode =&gt; SPEC } );
   $ftl-&gt;open_handle( 'file.txt' =&gt; 'read' =&gt; { binmode =&gt; SPEC } );
</pre>
<p>...where &quot;SPEC&quot; is one or more of any supported IO layers on your system. Examples might include:</p>
<ul> <li>':raw'</li> <li>':unix'</li> <li>':crlf'</li> <li>':stdio'</li> <li>':encoding(ENCODING)' <i>with ENCODING's like iso-8859-1, shiftjis, etc</i></li> <li>...and much more</li>
</ul>
<p>You can learn about the IO layers available to you and what they do in the PerlIO perldoc. Available options have increased over the years, and are likely subject to continued evolution. Consult the PerlIO and Encode documentation as your authoritative source of info on what layers to use.</p> <h2>PERFORMANCE</h2>
<p>File::Util consists of a set of smaller modules, but only loads the ones it needs when it needs them. It offers a comparatively fast load-up time, so using File::Util doesn't bloat your code's resource footprint.</p>
<p>Additionally, File::Util has been optimized to run fast. In many scenarios it does more and still out-performs other popular IO modules. Benchmarking tools are included as part of the File::Util installation package.</p>
<p><i>(See the benchmarking and profiling scripts</i> <i>that are included as part of this distribution.)</i></p> <h2>METHODS</h2>
<p>File::Util exposes the following public methods.</p>
<p><b>Each of which are covered in the File::Util::Manual</b>, which has more room for the detailed explanation that is provided there.</p>
<p>This is just an itemized table of contents for HTML POD readers. For those viewing this document in a text terminal, open perldoc to the &quot;File::Util::Manual&quot;.</p>
<dl> 
<dt>atomize_path <i>(see atomize_path)</i></dt> 
 
<dt>bitmask <i>(see bitmask)</i></dt> 
 
<dt>can_flock <i>(see can_flock)</i></dt> 
 
<dt>can_utf8 <i>(see can_utf8)</i></dt> 
 
<dt>created <i>(see created)</i></dt> 
 
<dt>default_path <i>(see default_path)</i></dt> 
 
<dt>diagnostic <i>(see diagnostic)</i></dt> 
 
<dt>ebcdic <i>(see ebcdic)</i></dt> 
 
<dt>escape_filename <i>(see escape_filename)</i></dt> 
 
<dt>existent <i>(see existent)</i></dt> 
 
<dt>file_type <i>(see file_type)</i></dt> 
 
<dt>flock_rules <i>(see flock_rules)</i></dt> 
 
<dt>is_bin <i>(see is_bin)</i></dt> 
 
<dt>is_readable <i>(see is_readable)</i></dt> 
 
<dt>is_writable <i>(see is_writable)</i></dt> 
 
<dt>last_access <i>(see last_access)</i></dt> 
 
<dt>last_changed <i>(see last_changed)</i></dt> 
 
<dt>last_modified <i>(see last_modified)</i></dt> 
 
<dt>line_count <i>(see line_count)</i></dt> 
 
<dt>list_dir <i>(see list_dir)</i></dt> 
 
<dt>load_dir <i>(see load_dir)</i></dt> 
 
<dt>load_file <i>(see load_file)</i></dt> 
 
<dt>make_dir <i>(see make_dir)</i></dt> 
 
<dt>abort_depth <i>(see abort_depth)</i></dt> 
 
<dt>needs_binmode <i>(see needs_binmode)</i></dt> 
 
<dt>new <i>(see new)</i></dt> 
 
<dt>onfail <i>(see onfail)</i></dt> 
 
<dt>open_handle <i>(see open_handle)</i></dt> 
 
<dt>read_limit <i>(see read_limit)</i></dt> 
 
<dt>return_path <i>(see return_path)</i></dt> 
 
<dt>size <i>(see size)</i></dt> 
 
<dt>split_path <i>(see split_path)</i></dt> 
 
<dt>strict_path <i>(see strict_path)</i></dt> 
 
<dt>strip_path <i>(see strip_path)</i></dt> 
 
<dt>touch <i>(see touch)</i></dt> 
 
<dt>trunc <i>(see trunc)</i></dt> 
 
<dt>unlock_open_handle <i>(see unlock_open_handle)</i></dt> 
 
<dt>use_flock <i>(see use_flock)</i></dt> 
 
<dt>valid_filename <i>(see valid_filename)</i></dt> 
 
<dt>write_file <i>(see write_file)</i></dt> 

</dl> <h2>EXPORTED SYMBOLS</h2>
<p>Exports nothing by default. File::Util fully respects your namespace. You can, however, ask it for certain things (below).</p> <h3>EXPORT_OK</h3>
<p>The following symbols comprise @File::Util::EXPORT_OK, and as such are available for import to your namespace only upon request. They can be used either as object methods or like regular subroutines in your program.</p>

<pre>   -  atomize_path      -  can_flock         -  can_utf8
   -  created           -  default_path      -  diagnostic
   -  ebcdic            -  escape_filename   -  existent
   -  file_type         -  is_bin            -  is_readable
   -  is_writable       -  last_access       -  last_changed
   -  last_modified     -  needs_binmode     -  strict_path
   -  return_path       -  size              -  split_path
   -  strip_path        -  valid_filename    -  NL and S L
</pre>
<p>To get any of these functions/symbols into your namespace without having to use them as object methods, use this kind of syntax:</p>

<pre>   use File::Util qw( strip_path return_path existent size );
   my $file  = $ARGV[0];
   my $fname = strip_path( $file );
   my $path  = return_path( $file );
   my $size  = size( $file );
   print qq(File &quot;$fname&quot; exists in &quot;$path&quot;, and is $size bytes in size)
      if existent( $file );
</pre> <h3>EXPORT_TAGS</h3>
<pre>   :all (imports all of @File::Util::EXPORT_OK to your namespace)
   :diag (imports nothing to your namespace, it just enables diagnostics)
</pre>
<p>You can use these tags alone, or in combination with other symbols as shown above.</p> <h2>PREREQUISITES</h2>
<dl> 
<dt>None. There are no external prerequisite modules.</dt> 
<dd>File::Util only depends on modules that are part of the Core Perl distribution, and you don't need a compiler on your system to install it.</dd> 
<dt>File::Util recommends Perl 5.8.1 or better ...</dt> 
<dd>You can technically run File::Util on older versions of Perl 5, but it isn't recommended, especially if you want unicode support and wish to take advantage of File::Util's ability to read and write files using UTF-8 encoding. <p>Unicode::UTF8 is also recommended and helps speed things up in several places where you might choose to use unicode as described elsewhere in the File::Util::Manual.</p> </dd>
</dl> <h2>INSTALLATION</h2>
<p>To install this module type the following at the command prompt:</p>

<pre>   perl Build.PL
   perl Build
   perl Build test
   sudo perl Build install
</pre>
<p>On Windows systems, the &quot;sudo&quot; part of the command may be omitted, but you will need to run the rest of the install command with Administrative privileges</p> <h2>BUGS</h2>
<p>Send bug reports and patches to the CPAN Bug Tracker for File::Util at rt.cpan.org &lt;https://rt.cpan.org/Dist/Display.html?Name=File%3A%3AUtil&gt;</p> <h2>SUPPORT</h2>
<p>If you want to get help, contact the authors (links below in AUTHORS section)</p>
<p>I fully endorse &lt;http://www.perlmonks.org&gt; as an excellent source of help with Perl in general.</p> <h2>CONTRIBUTING</h2>
<p>The project website for File::Util is at &lt;https://github.com/tommybutler/file-util/wiki&gt;</p>
<p>The git repository for File::Util is on Github at &lt;https://github.com/tommybutler/file-util&gt;</p>
<p>Clone it at &lt;git://github.com/tommybutler/file-util.git&gt;</p>
<p>This project was a private endeavor for too long so don't hesitate to pitch in.</p> <h2>CONTRIBUTORS</h2>
<p>The following people have contributed to File::Util in the form of feedback, encouragement, recommendations, testing, or assistance with problems either on or offline in one form or another. Listed in no particular order:</p>
<ul> <li>John Fields &lt;jfields.cpan.org@spammenot.com&gt;</li> <li>BrowserUk &lt;browseruk@cpan.org&gt;</li> <li>Ricardo SIGNES &lt;rjbs@cpan.org&gt;</li> <li>Matt S Trout &lt;perl-stuff@trout.me.uk&gt;</li> <li>Nicholas Perez &lt;nperez@cpan.org&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li>
</ul> <h2>AUTHORS</h2>
<p>Tommy Butler &lt;http://www.atrixnet.com/contact&gt;</p>
<p>Others Welcome!</p> <h2>COPYRIGHT</h2>
<p>Copyright(C) 2001-2013, Tommy Butler. All rights reserved.</p> <h2>LICENSE</h2>
<p>This library is free software, you may redistribute it and/or modify it under the same terms as Perl itself. For more details, see the full text of the LICENSE file that is included in this distribution.</p> <h2>LIMITATION OF WARRANTY</h2>
<p>This software is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
<p>This disclaimer applies to every part of the File::Util distribution.</p> <h2>SEE ALSO</h2>
<p>The rest of the documentation: File::Util::Manual, File::Util::Manual::Examples, File::Util::Cookbook</p>
<p>Other Useful Modules that do similar things: File::Slurp, File::Spec, File::Find::Rule, Path::Class, Path::Tiny</p>
