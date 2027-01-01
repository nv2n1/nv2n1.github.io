---
title: "File::Slurp(3)"
name: "file-slurp"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-slurp/"
description: "File::Slurp – Simple and Efficient Reading/Writing/Modifying of Complete Files"
---

<p>File::Slurp – Simple and Efficient Reading/Writing/Modifying of Complete Files</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::Slurp;
  # read in a whole file into a scalar
  my $text = read_file('/path/file');
  # read in a whole file into an array of lines
  my @lines = read_file('/path/file');
  # write out a whole file from a scalar
  write_file('/path/file', $text);
  # write out a whole file from an array of lines
  write_file('/path/file', @lines);
  # Here is a simple and fast way to load and save a simple config file
  # made of key=value lines.
  my %conf = read_file('/path/file') =~ /^(\w+)=(.*)$/mg;
  write_file('/path/file', {atomic =&gt; 1}, map "$_=$conf{$_}\n", keys %conf);
  # insert text at the beginning of a file
  prepend_file('/path/file', $text);
  # in-place edit to replace all 'foo' with 'bar' in file
  edit_file { s/foo/bar/g } '/path/file';
  # in-place edit to delete all lines with 'foo' from file
  edit_file_lines sub { $_ = '' if /foo/ }, '/path/file';
  # read in a whole directory of file names (skipping . and ..)
  my @files = read_dir('/path/to/dir');</code></pre><h2>DESCRIPTION</h2>
<p>This module provides subs that allow you to read or write entire files with one simple call. They are designed to be simple to use, have flexible ways to pass in or get the file contents and to be very efficient. There is also a sub to read in all the files in a directory.</p> <h3>WARNING - PENDING DOOM</h3>
<p>Although you technically <i>can</i>, do NOT use this module to work on file handles, pipes, sockets, standard IO, or the &quot;DATA&quot; handle. These are features implemented long ago that just really shouldn't be abused here.</p>
<p>Be warned: this activity will lead to inaccurate encoding/decoding of data.</p>
<p>All further mentions of actions on the above have been removed from this documentation and that feature set will likely be deprecated in the future.</p>
<p>In other words, if you don't have a filename to pass, consider using the standard &quot;do { local $/; &lt;$fh&gt; }&quot;, or Data::Section/Data::Section::Simple for working with &quot;__DATA__&quot;.</p> <h2>FUNCTIONS</h2>
<p>File::Slurp implements the following functions.</p> <h3>append_file</h3>
<pre>        use File::Slurp qw(append_file write_file);
        my $res = append_file('/path/file', &quot;Some text&quot;);
        # same as
        my $res = write_file('/path/file', {append =&gt; 1}, &quot;Some text&quot;);
</pre>
<p>The &quot;append_file&quot; function is simply a synonym for the &quot;write_file&quot; in File::Slurp function, but ensures that the &quot;append&quot; option is set.</p> <h3>edit_file</h3>
<pre>        use File::Slurp qw(edit_file);
        # perl -0777 -pi -e 's/foo/bar/g' /path/file
        edit_file { s/foo/bar/g } '/path/file';
        edit_file sub { s/foo/bar/g }, '/path/file';
        sub replace_foo { s/foo/bar/g }
        edit_file \&amp;replace_foo, '/path/file';
</pre>
<p>The &quot;edit_file&quot; function reads in a file into $_, executes a code block that should modify $_, and then writes $_ back to the file. The &quot;edit_file&quot; function reads in the entire file and calls the code block one time. It is equivalent to the &quot;-pi&quot; command line options of Perl but you can call it from inside your program and not have to fork out a process.</p>
<p>The first argument to &quot;edit_file&quot; is a code block or a code reference. The code block is not followed by a comma (as with &quot;grep&quot; and &quot;map&quot;) but a code reference is followed by a comma.</p>
<p>The next argument is the filename.</p>
<p>The next argument(s) is either a hash reference or a flattened hash, &quot;key =&gt; value&quot; pairs. The options are passed through to the &quot;write_file&quot; in File::Slurp function. All options are described there. Only the &quot;binmode&quot; and &quot;err_mode&quot; options are supported. The call to &quot;write_file&quot; in File::Slurp has the &quot;atomic&quot; option set so you will always have a consistent file.</p> <h3>edit_file_lines</h3>
<pre>        use File::Slurp qw(edit_file_lines);
        # perl -pi -e '$_ = &quot;&quot; if /foo/' /path/file
        edit_file_lines { $_ = '' if /foo/ } '/path/file';
        edit_file_lines sub { $_ = '' if /foo/ }, '/path/file';
        sub delete_foo { $_ = '' if /foo/ }
        edit_file \&amp;delete_foo, '/path/file';
</pre>
<p>The &quot;edit_file_lines&quot; function reads each line of a file into $_, and executes a code block that should modify $_. It will then write $_ back to the file. It is equivalent to the &quot;-pi&quot; command line options of Perl but you can call it from inside your program and not have to fork out a process.</p>
<p>The first argument to &quot;edit_file_lines&quot; is a code block or a code reference. The code block is not followed by a comma (as with &quot;grep&quot; and &quot;map&quot;) but a code reference is followed by a comma.</p>
<p>The next argument is the filename.</p>
<p>The next argument(s) is either a hash reference or a flattened hash, &quot;key =&gt; value&quot; pairs. The options are passed through to the &quot;write_file&quot; in File::Slurp function. All options are described there. Only the &quot;binmode&quot; and &quot;err_mode&quot; options are supported. The call to &quot;write_file&quot; in File::Slurp has the &quot;atomic&quot; option set so you will always have a consistent file.</p> <h3>ef</h3>
<pre>        use File::Slurp qw(ef);
        # perl -0777 -pi -e 's/foo/bar/g' /path/file
        ef { s/foo/bar/g } '/path/file';
        ef sub { s/foo/bar/g }, '/path/file';
        sub replace_foo { s/foo/bar/g }
        ef \&amp;replace_foo, '/path/file';
</pre>
<p>The &quot;ef&quot; function is simply a synonym for the &quot;edit_file&quot; in File::Slurp function.</p> <h3>efl</h3>
<pre>        use File::Slurp qw(efl);
        # perl -pi -e '$_ = &quot;&quot; if /foo/' /path/file
        efl { $_ = '' if /foo/ } '/path/file';
        efl sub { $_ = '' if /foo/ }, '/path/file';
        sub delete_foo { $_ = '' if /foo/ }
        efl \&amp;delete_foo, '/path/file';
</pre>
<p>The &quot;efl&quot; function is simply a synonym for the &quot;edit_file_lines&quot; in File::Slurp function.</p> <h3>overwrite_file</h3>
<pre>        use File::Slurp qw(overwrite_file);
        my $res = overwrite_file('/path/file', &quot;Some text&quot;);
</pre>
<p>The &quot;overwrite_file&quot; function is simply a synonym for the &quot;write_file&quot; in File::Slurp function.</p> <h3>prepend_file</h3>
<pre>        use File::Slurp qw(prepend_file);
        prepend_file('/path/file', $header);
        prepend_file('/path/file', \@lines);
        prepend_file('/path/file', { binmode =&gt; ':raw'}, $bin_data);
        # equivalent to:
        use File::Slurp qw(read_file write_file);
        my $content = read_file('/path/file');
        my $new_content = &quot;hahahaha&quot;;
        write_file('/path/file', $new_content . $content);
</pre>
<p>The &quot;prepend_file&quot; function is the opposite of &quot;append_file&quot; in File::Slurp as it writes new contents to the beginning of the file instead of the end. It is a combination of &quot;read_file&quot; in File::Slurp and &quot;write_file&quot; in File::Slurp. It works by first using &quot;read_file&quot; to slurp in the file and then calling &quot;write_file&quot; with the new data and the existing file data.</p>
<p>The first argument to &quot;prepend_file&quot; is the filename.</p>
<p>The next argument(s) is either a hash reference or a flattened hash, &quot;key =&gt; value&quot; pairs. The options are passed through to the &quot;write_file&quot; in File::Slurp function. All options are described there.</p>
<p>Only the &quot;binmode&quot; and &quot;err_mode&quot; options are supported. The &quot;write_file&quot; call has the &quot;atomic&quot; option set so you will always have a consistent file.</p> <h3>read_dir</h3>
<pre>        use File::Slurp qw(read_dir);
        my @files = read_dir('/path/to/dir');
        # all files, even the dots
        my @files = read_dir('/path/to/dir', keep_dot_dot =&gt; 1);
        # keep the full file path
        my @paths = read_dir('/path/to/dir', prefix =&gt; 1);
        # scalar context
        my $files_ref = read_dir('/path/to/dir');
</pre>
<p>This function returns a list of the filenames in the supplied directory. In list context, an array is returned, in scalar context, an array reference is returned.</p>
<p>The first argument is the path to the directory to read.</p>
<p>The next argument(s) is either a hash reference or a flattened hash, &quot;key =&gt; value&quot; pairs. The following options are available:</p>
<ul> <li>err_mode <p>The &quot;err_mode&quot; option has three possible values: &quot;quiet&quot;, &quot;carp&quot;, or the default, &quot;croak&quot;. In &quot;quiet&quot; mode, all errors will be silent. In &quot;carp&quot; mode, all errors will be emitted as warnings. And, in &quot;croak&quot; mode, all errors will be emitted as exceptions. Take a look at Try::Tiny or Syntax::Keyword::Try to see how to catch exceptions.</p> </li> <li>keep_dot_dot <p>The &quot;keep_dot_dot&quot; option is a boolean option, defaulted to false (0). Setting this option to true (1) will also return the &quot;.&quot; and &quot;..&quot; files that are removed from the file list by default.</p> </li> <li>prefix <p>The &quot;prefix&quot; option is a boolean option, defaulted to false (0). Setting this option to true (1) add the directory as a prefix to the file. The directory and the filename are joined using &quot;File::Spec-&gt;catfile()&quot; to ensure the proper directory separator is used for your OS. See File::Spec.</p> </li>
</ul> <h3>read_file</h3>
<pre>        use File::Slurp qw(read_file);
        my $text = read_file('/path/file');
        my $bin = read_file('/path/file', { binmode =&gt; ':raw' });
        my @lines = read_file('/path/file');
        my $lines_ref = read_file('/path/file', array_ref =&gt; 1);
        my $lines_ref = [ read_file('/path/file') ];
        # or we can read into a buffer:
        my $buffer;
        read_file('/path/file', buf_ref =&gt; \$buffer);
        # or we can set the block size for the read
        my $text_ref = read_file('/path/file', blk_size =&gt; 10_000_000, array_ref =&gt; 1);
        # or we can get a scalar reference
        my $text_ref = read_file('/path/file', scalar_ref =&gt; 1);
</pre>
<p>This function reads in an entire file and returns its contents to the caller. In scalar context it returns the entire file as a single scalar. In list context it will return a list of lines (using the current value of $/ as the separator, including support for paragraph mode when it is set to '').</p>
<p>The first argument is the path to the file to be slurped in.</p>
<p>The next argument(s) is either a hash reference or a flattened hash, &quot;key =&gt; value&quot; pairs. The following options are available:</p>
<ul> <li>array_ref <p>The &quot;array_ref&quot; option is a boolean option, defaulted to false (0). Setting this option to true (1) will only have relevance if the &quot;read_file&quot; function is called in scalar context. When true, the &quot;read_file&quot; function will return a reference to an array of the lines in the file.</p> </li> <li>binmode <p>The &quot;binmode&quot; option is a string option, defaulted to empty (''). If you set the &quot;binmode&quot; option, then its value is passed to a call to &quot;binmode&quot; on the opened handle. You can use this to set the file to be read in binary mode, utf8, etc. See &quot;perldoc -f binmode&quot; for more.</p> <p>Please note that using binmode :utf8 with sysread (and thus read_file) has been deprecated in recent versions of perl.</p> </li> <li>blk_size <p>You can use this option to set the block size used when slurping from an already open handle (like &quot;\*STDIN&quot;). It defaults to 1MB.</p> </li> <li>buf_ref <p>The &quot;buf_ref&quot; option can be used in conjunction with any of the other options. You can use this option to pass in a scalar reference and the slurped file contents will be stored in the scalar. This saves an extra copy of the slurped file and can lower RAM usage vs returning the file. It is usually the fastest way to read a file into a scalar.</p> </li> <li>chomp <p>The &quot;chomp&quot; option is a boolean option, defaulted to false (0). Setting this option to true (1) will cause each line to have its contents &quot;chomp&quot;ed. This option works in list context or in scalar context with the &quot;array_ref&quot; option.</p> </li> <li>err_mode <p>The &quot;err_mode&quot; option has three possible values: &quot;quiet&quot;, &quot;carp&quot;, or the default, &quot;croak&quot;. In &quot;quiet&quot; mode, all errors will be silent. In &quot;carp&quot; mode, all errors will be emitted as warnings. And, in &quot;croak&quot; mode, all errors will be emitted as exceptions. Take a look at Try::Tiny or Syntax::Keyword::Try to see how to catch exceptions.</p> </li> <li>scalar_ref <p>The &quot;scalar_ref&quot; option is a boolean option, defaulted to false (0). It only has meaning in scalar context. The return value will be a scalar reference to a string which is the contents of the slurped file. This will usually be faster than returning the plain scalar. It will also save memory as it will not make a copy of the file to return.</p> </li>
</ul> <h3>rf</h3>
<pre>        use File::Slurp qw(rf);
        my $text = rf('/path/file');
</pre>
<p>The &quot;rf&quot; function is simply a synonym for the &quot;read_file&quot; in File::Slurp function.</p> <h3>slurp</h3>
<pre>        use File::Slurp qw(slurp);
        my $text = slurp('/path/file');
</pre>
<p>The &quot;slurp&quot; function is simply a synonym for the &quot;read_file&quot; in File::Slurp function.</p> <h3>wf</h3>
<pre>        use File::Slurp qw(wf);
        my $res = wf('/path/file', &quot;Some text&quot;);
</pre>
<p>The &quot;wf&quot; function is simply a synonym for the &quot;write_file&quot; in File::Slurp function.</p> <h3>write_file</h3>
<pre>        use File::Slurp qw(write_file);
        write_file('/path/file', @data);
        write_file('/path/file', {append =&gt; 1}, @data);
        write_file('/path/file', {binmode =&gt; ':raw'}, $buffer);
        write_file('/path/file', \$buffer);
        write_file('/path/file', $buffer);
        write_file('/path/file', \@lines);
        write_file('/path/file', @lines);
        # binmode
        write_file('/path/file', {binmode =&gt; ':raw'}, @data);
        write_file('/path/file', {binmode =&gt; ':utf8'}, $utf_text);
        # buffered
        write_file('/path/file', {buf_ref =&gt; \$buffer});
        write_file('/path/file', \$buffer);
        write_file('/path/file', $buffer);
        # append
        write_file('/path/file', {append =&gt; 1}, @data);
        # no clobbering
        write_file('/path/file', {no_clobber =&gt; 1}, @data);
</pre>
<p>This function writes out an entire file in one call. By default &quot;write_file&quot; returns 1 upon successfully writing the file or &quot;undef&quot; if it encountered an error. You can change how errors are handled with the &quot;err_mode&quot; option.</p>
<p>The first argument to &quot;write_file&quot; is the filename.</p>
<p>The next argument(s) is either a hash reference or a flattened hash, &quot;key =&gt; value&quot; pairs. The following options are available:</p>
<ul> <li>append <p>The &quot;append&quot; option is a boolean option, defaulted to false (0). Setting this option to true (1) will cause the data to be be written at the end of the current file. Internally this sets the &quot;sysopen&quot; mode flag &quot;O_APPEND&quot;.</p> <p>The &quot;append_file&quot; in File::Slurp function sets this option by default.</p> </li> <li>atomic <p>The &quot;atomic&quot; option is a boolean option, defaulted to false (0). Setting this option to true (1) will cause the file to be be written to in an atomic fashion. A temporary file name is created using &quot;tempfile&quot; in File::Temp. After the file is closed it is renamed to the original file name (and &quot;rename&quot; is an atomic operation on most OSes). If the program using this were to crash in the middle of this, then the temporary file could be left behind.</p> </li> <li>binmode <p>The &quot;binmode&quot; option is a string option, defaulted to empty (''). If you set the &quot;binmode&quot; option, then its value is passed to a call to &quot;binmode&quot; on the opened handle. You can use this to set the file to be read in binary mode, utf8, etc. See &quot;perldoc -f binmode&quot; for more.</p> </li> <li>buf_ref <p>The &quot;buf_ref&quot; option is used to pass in a scalar reference which has the data to be written. If this is set then any data arguments (including the scalar reference shortcut) in @_ will be ignored.</p> </li> <li>err_mode <p>The &quot;err_mode&quot; option has three possible values: &quot;quiet&quot;, &quot;carp&quot;, or the default, &quot;croak&quot;. In &quot;quiet&quot; mode, all errors will be silent. In &quot;carp&quot; mode, all errors will be emitted as warnings. And, in &quot;croak&quot; mode, all errors will be emitted as exceptions. Take a look at Try::Tiny or Syntax::Keyword::Try to see how to catch exceptions.</p> </li> <li>no_clobber <p>The &quot;no_clobber&quot; option is a boolean option, defaulted to false (0). Setting this option to true (1) will ensure an that existing file will not be overwritten.</p> </li> <li>perms <p>The &quot;perms&quot; option sets the permissions of newly-created files. This value is modified by your process's &quot;umask&quot; and defaults to 0666 (same as &quot;sysopen&quot;).</p> <p>NOTE: this option is new as of File::Slurp version 9999.14.</p> </li>
</ul> <h2>EXPORT</h2>
<p>These are exported by default or with</p>

<pre>        use File::Slurp qw(:std);
        # read_file write_file overwrite_file append_file read_dir
</pre>
<p>These are exported with</p>

<pre>        use File::Slurp qw(:edit);
        # edit_file edit_file_lines
</pre>
<p>You can get all subs in the module exported with</p>

<pre>        use File::Slurp qw(:all);
</pre> <h2>SEE ALSO</h2>
<ul> <li>File::Slurper - Provides a straightforward set of functions for the most common tasks of reading/writing text and binary files.</li> <li>Path::Tiny - Lightweight and comprehensive file handling, including simple methods for reading, writing, and editing text and binary files.</li> <li>Mojo::File - Similar to Path::Tiny for the Mojo toolkit, always works in bytes.</li>
</ul> <h2>AUTHOR</h2>
<p>Uri Guttman, &lt;<i>uri@stemsystems.com</i>&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2003 Uri Guttman. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
