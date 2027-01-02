---
title: "File::Fu::File(3)"
name: "file-fu-file"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-fu-file/"
description: "File::Fu::File – a filename object"
---

<p>File::Fu::File – a filename object</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::Fu;
  my $file = File::Fu-&gt;file("path/to/file");
  $file %= '.extension';
  $file-&gt;e and warn "$file exists";
  $file-&gt;l and warn "$file is a link to ", $file-&gt;readlink;</code></pre><h2>Constructor</h2> <h3>new</h3>
<pre>  my $file = File::Fu::File-&gt;new($path);
  my $file = File::Fu::File-&gt;new(@path);
</pre> <h3>new_direct</h3>
<pre>  my $file = File::Fu::File-&gt;new_direct(
    dir =&gt; $dir_obj,
    file =&gt; $name
  );
</pre> <h2>Class Constants</h2> <h3>dir_class</h3>
<p>Return the corresponding dir class for this file object. Default: File::Fu::Dir.</p>

<pre>  my $dc = $class-&gt;dir_class;
</pre> <h3>is_dir</h3>
<p>Always false for a file.</p> <h3>is_file</h3>
<p>Always true for a file.</p> <h2>Parts</h2> <h3>basename</h3>
<p>Returns a new object representing only the file part of the name.</p>

<pre>  my $obj = $file-&gt;basename;
</pre> <h2>Methods</h2> <h3>stringify</h3>
<pre>  my $string = $file-&gt;stringify;
</pre> <h3>append</h3>
<p>Append a string only to the filename part.</p>

<pre>  $file-&gt;append('.gz');
  $file %= '.gz';
</pre>
<p>(Yeah... I tried to use .=, but overloading hates me.)</p> <h3>map</h3>
<pre>  $file-&gt;map(sub {...});
  $file &amp;= sub {...};
</pre> <h3>absolute</h3>
<p>Get an absolute name (without checking the filesystem.)</p>

<pre>  my $abs = $file-&gt;absolute;
</pre> <h3>absolutely</h3>
<p>Get an absolute name (resolved on the filesytem.)</p>

<pre>  my $abs = $file-&gt;absolutely;
</pre> <h2>Doing stuff</h2> <h3>open</h3>
<p>Open the file with $mode ('&lt;', 'r', '&gt;', 'w', etc) -- see IO::File.</p>

<pre>  my $fh = $file-&gt;open($mode, $permissions);
</pre>
<p>Throws an error if anything goes wrong or if the resulting filehandle happens to be a directory.</p> <h3>sysopen</h3>
<p>Interface to the <b>sysopen()</b> builtin. The value of $mode is a text string joined by '|' characters which must be valid O_* constants from Fcntl.</p>

<pre>  my $fh = $file-&gt;sysopen($mode, $perms);
</pre> <h3>piped_open</h3>
<p>Opens a read pipe. The file is appended to @command.</p>

<pre>  my $fh = $file-&gt;piped_open(@command);
</pre>
<p>Example: useless use of cat.</p>

<pre>  my $fh = $file-&gt;piped_open('cat');
</pre>
<p>This interface is deprecated (maybe) because it is limited to commands which take the $file as the last argument. See <b>run()</b> for the way of the future.</p> <h3>run</h3>
<p>Treat $file as a program and execute a pipe open.</p>

<pre>  my $fh = $file-&gt;run(@args);
</pre>
<p>If called in void context, runs &quot;system()&quot; with autodie semantics and multi-arg form (suppresses shell interpolation.)</p>

<pre>  $file-&gt;run(@args);
</pre>
<p>No special treatment is made for whether $file is relative or not (the underlying &quot;system()&quot;/&quot;exec()&quot; will search your path.) Use File::Fu-&gt;<b>which()</b> to get an absolute path beforehand.</p>

<pre>  File::Fu-&gt;which('ls')-&gt;run('-l');
</pre> <h3>touch</h3>
<p>Update the timestamp of a file (or create it.)</p>

<pre>  $file-&gt;touch;
</pre> <h3>mkfifo</h3>
<pre>  my $file = $file-&gt;mkfifo($mode);
</pre> <h3>link</h3>
<pre>  my $link = $file-&gt;link($name);
</pre> <h3>symlink</h3>
<pre>  my $link = $file-&gt;symlink($linkname);
</pre>
<p>Note that symlinks are relative to where they live.</p>

<pre>  my $dir = File::Fu-&gt;dir(&quot;foo&quot;);
  my $file = $dir+'file';
  # $file-&gt;symlink($dir+'link'); is a broken link
  my $link = $file-&gt;basename-&gt;symlink($dir+'link');
</pre> <h3>relative_symlink</h3>
<p>See &quot;relative_symlink&quot; in File::Fu::Base.</p> <h3>unlink</h3>
<pre>  $file-&gt;unlink;
</pre> <h3>remove</h3>
<p>A forced unlink (chmod the file if it is not writable.)</p>

<pre>  $file-&gt;remove;
</pre> <h3>readlink</h3>
<pre>  my $to = $file-&gt;readlink;
</pre> <h3>read</h3>
<p>Read the entire file into memory (or swap!)</p>

<pre>  my @lines = $file-&gt;read;
  my $file = $file-&gt;read;
</pre>
<p>If File::Slurp is available, options to read_file will be passed along. See &quot;read_file&quot; in File::Slurp.</p> <h3>write</h3>
<p>Write the file's contents. Returns the $file object for chaining.</p>

<pre>  $file = $file-&gt;write($content);
</pre>
<p>If File::Slurp is available, $content may be either a scalar, scalar ref, or array ref.</p>

<pre>  $file-&gt;write($content, %args);
</pre> <h3>copy</h3>
<p>Copies $file to $dest (which can be a file or directory) and returns the name of the new file as an object.</p>

<pre>  my $new = $file-&gt;copy($dest);
</pre>
<p>Note that if $dest is already a File object, that existing object will be returned.</p> <h3>move</h3>
<pre>  my $new = $file-&gt;move($dest);
</pre> <h2>AUTHOR</h2>
<p>Eric Wilhelm @ &lt;ewilhelm at cpan dot org&gt;</p>
<p>http://scratchcomputing.com/</p> <h2>BUGS</h2>
<p>If you found this module on CPAN, please report any bugs or feature requests through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>
<p>If you pulled this development version from my /svn/, please contact me directly.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008 Eric L. Wilhelm, All Rights Reserved.</p> <h2>NO WARRANTY</h2>
<p>Absolutely, positively NO WARRANTY, neither express or implied, is offered with this software. You use this software at your own risk. In case of loss, no person or entity owes you anything whatsoever. You have been warned.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
