---
title: "File::Fu::Dir(3)"
name: "file-fu-dir"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-fu-dir/"
description: "File::Fu::Dir – a directoryname object"
---

<p>File::Fu::Dir – a directoryname object</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::Fu;
  my $dir = File::Fu-&gt;dir("path/to/dir");
  $dir-&gt;e and warn "$dir exists";
  $dir-&gt;l and warn "$dir is a link to ", $dir-&gt;readlink;
  foreach my $entry ($dir-&gt;list) {
    warn $entry . ': ' . $entry-&gt;stat-&gt;size, "\n"
      if($entry-&gt;f);
  }</code></pre><h2>Constructor</h2> <h3>new</h3>
<pre>  my $dir = File::Fu::Dir-&gt;new($path);
  my $dir = File::Fu::Dir-&gt;new(@path);
</pre> <h2>Class Constants/Methods</h2> <h3>file_class</h3>
<p>Return the corresponding file class for this dir object. Default: File::Fu::File.</p>

<pre>  my $fc = $class-&gt;file_class;
</pre> <h3>is_dir</h3>
<p>Always true for a directory.</p> <h3>is_file</h3>
<p>Always false for a directory.</p> <h3>temp_dir_class</h3>
<p>Class for &quot;temp_dir&quot; objects. Default: File::Fu::Dir::Temp.</p>

<pre>  my $class = File::Fu::Dir-&gt;temp_dir_class;
</pre> <h3>temp_file_class</h3>
<pre>  my $class = File::Fu::Dir-&gt;temp_file_class;
</pre> <h2>Methods</h2> <h3>stringify</h3>
<pre>  my $string = $dir-&gt;stringify;
</pre> <h3>bare</h3>
<p>Stringify without the trailing slash/assertion.</p>

<pre>  my $str = $self-&gt;bare;
</pre>
<p>The trailing slash causes trouble when trying to address a symlink to a directory via a dir object. Thus, &quot;-l $dir&quot; doesn't work, but &quot;$dir-&gt;l&quot; does the same thing as &quot;-l $dir-&gt;bare&quot;.</p> <h3>file</h3>
<p>Create a filename object with $dir as its parent.</p>

<pre>  my $file = $dir-&gt;file($filename);
  my $file = $dir + $filename;
</pre> <h3>append</h3>
<p>Append a string only to the last directory part.</p>

<pre>  $dir-&gt;append('.tmp');
  $dir %= &quot;something&quot;;
</pre> <h3>subdir</h3>
<pre>  $newdir = $dir-&gt;subdir('foo');
  $newdir = $dir / 'foo';
</pre> <h3>part</h3>
<p>Returns the $i'th part of the directory list.</p>

<pre>  my $part = $dir-&gt;part($i);
</pre>
<p>$dir-&gt;part(-1) is like $dir-&gt;basename, but not an object and not quite like <b>File::Basename::basename()</b> when it comes to the / directory.</p> <h3>end</h3>
<p>Shorthand for part(-1);</p> <h3>parts</h3>
<p>Retrieve the inner list of the directory's parts.</p>

<pre>  my @parts = $dir-&gt;parts;
  my @parts = $dir-&gt;parts(0..2);
</pre>
<p>The returned parts will be contiguous, but the request can be a two-element list (and can also start or end at negative indices.)</p>

<pre>  my @parts = $dir-&gt;parts(3, 7);
  my @parts = $dir-&gt;parts(3, -1);
  my @parts = $dir-&gt;parts(-5, -1);
</pre> <h3>slice</h3>
<p>Returns a new dir object as the return of <b>parts()</b>.</p>

<pre>  my $slice = $dir-&gt;slice(0);
  my $slice = $dir-&gt;slice(0,3);
</pre> <h3>map</h3>
<p>Execute a callback on each part of $dir. The sub should modify $_ (yes, this is slightly unlike the <b>map()</b> builtin.)</p>
<p>If $parts is defined as an integer or array reference of integers, it will be treated as a slice on the directory parts to which the map should be applied.</p>

<pre>  $dir-&gt;map(sub {...}, [@parts]);
  $dir &amp;= sub {s/foo$/bar/};
</pre>
<p>So, to modify only the first directory part:</p>

<pre>  $dir-&gt;map(sub {s/foo$/bar/}, 0);
</pre> <h2>Properties</h2> <h3>is_cwd</h3>
<p>True if the $dir represents a relative (e.g. '.') directory.</p>

<pre>  my $bool = $dir-&gt;is_cwd;
</pre> <h3>basename</h3>
<p>Returns the last part of the path as a Dir object.</p>

<pre>  my $bit = $dir-&gt;basename;
</pre> <h3>dirname</h3>
<p>Returns the parent parts of the path as a Dir object.</p>

<pre>  my $parent = $dir-&gt;dirname;
</pre> <h3>absolute</h3>
<p>Get an absolute name (without checking the filesystem.)</p>

<pre>  my $abs = $dir-&gt;absolute;
</pre> <h3>absolutely</h3>
<p>Get an absolute path (resolved on filesystem, so it must exist.)</p>

<pre>  my $abs = $dir-&gt;absolutely;
</pre> <h2>Doing stuff</h2> <h3>open</h3>
<p>Calls <b>opendir()</b>, but throws an error if it fails.</p>

<pre>  my $dh = $dir-&gt;open;
</pre>
<p>Returns a directory handle, for e.g. <b>readdir()</b>.</p>

<pre>  my @files = map({$dir + $_} grep({$_ !~ m/^\./} readdir($dh)));
</pre> <h3>touch</h3>
<p>Update the timestamp of a directory (croak if it doesn't exist.)</p>

<pre>  $dir-&gt;touch;
</pre> <h3>list</h3>
<pre>  my @paths = $dir-&gt;list(all =&gt; 1);
</pre> <h3>lister</h3>
<pre>  my $subref = $dir-&gt;lister(all =&gt; 1);
</pre> <h3>contents</h3>
<p>Equivalent to readdir. With the 'all' option true, returns hidden names too (but not the '.' and '..' entries.)</p>
<p>The return values are strings, not File::Fu objects.</p>

<pre>  my @names = $dir-&gt;contents(all =&gt; 1);
</pre> <h3>iterate_contents</h3>
<p>Returns a subref which will iterate over the directory's contents.</p>

<pre>  my $subref = $dir-&gt;iterate_contents(all =&gt; 1);
</pre> <h3>find</h3>
<p>Recursively search a directory's contents for items where the supplied coderef (matcher) returns true. The matcher will be invoked with the topic ($_) set to the current path (which is either a Dir or File object.) The return values will be File::Fu::File or File::Fu::Dir objects.</p>
<p>If your matcher returns true, the topic will be added to the return values.</p>

<pre>  my @paths = $dir-&gt;find(sub {m/foo/});
</pre>
<p>There is a knob for controlling recursion, which is the first argument to your matcher.</p>

<pre>  my @pm_files = $dir-&gt;find(sub {
    return shift-&gt;prune
      if($_-&gt;is_dir and $_-&gt;part(-1) =~ m/^\.svn$/);
    $_-&gt;is_file and m/\.pm$/;
  });
</pre>
<dl> 
<dt>Differences from <b>File::Find::find()</b></dt> 
<dd>The invocant ($dir aka '.') is not examined (because this is an object method, there is always only one starting path.) <p>The topic is always absolute in the same sense as the invocant. That is, if $dir is relative to your current directory, then so are the topics and return values. If $dir is absolute, so are the topics and return values.</p> </dd>
</dl> <h3>finder</h3>
<p>Returns an iterator for finding files. This iterator does everything that <b>find()</b> does, but returns one path at a time. Returns undef when exhausted and zero when it is just taking a break.</p>

<pre>  my $subref = $dir-&gt;finder(sub {$_-&gt;is_file and $_-&gt;file =~ m/foo/});
</pre>
<p>This allows a non-blocking find.</p>

<pre>  while(defined(my $path = $subref-&gt;())) {
    $path or next; # 0 means 'not done yet'
    # do something with $path (a file or dir object)
  }
</pre>
<p>The <b>find()</b> method is implemented in terms of <b>finder()</b> by simply using a <b>while()</b> loop and accumulating the return values.</p> <h3>The FindKnob object</h3>
<p>The FindKnob object allows you to control the next steps of <b>find()</b>. Methods called on it will typically return a value which also makes sense as a return value of your matcher sub. Thus the idiom:</p>

<pre>  $dir-&gt;find(sub {return shift-&gt;prune if(condition); ...})
</pre>
<dl> 
<dt>prune</dt> 
<dd>Do not recurse into the topic directory. Returns false.</dd>
</dl> <h3>mkdir</h3>
<p>Create the directory or croak with an error.</p>

<pre>  $dir-&gt;mkdir;
  $dir-&gt;mkdir(0700);
</pre> <h3>create</h3>
<p>Create the directory, with parents if needed.</p>

<pre>  $dir-&gt;create;
</pre> <h3>rmdir</h3>
<p>Remove the directory or croak with an error.</p>

<pre>  $dir-&gt;rmdir;
</pre> <h3>remove</h3>
<p>Remove the directory and all of its children.</p>

<pre>  $dir-&gt;remove;
</pre> <h3>unlink</h3>
<pre>  $link-&gt;unlink;
</pre> <h3>symlink</h3>
<p>Create a symlink which points to $dir.</p>

<pre>  my $link = $dir-&gt;symlink($linkname);
</pre>
<p>Note that symlinks are relative to where they live, so if $dir is a relative path, it must be relative to $linkname.</p> <h3>readlink</h3>
<pre>  my $to = $file-&gt;readlink;
</pre> <h2>Changing Directories</h2> <h3>chdir</h3>
<p>Change to the directory in self, returning a new '.' directory object.</p>

<pre>  $dir = $dir-&gt;chdir;
</pre> <h3>chdir_for</h3>
<p>Change to $dir and run the given subroutine. The sub will be passed a './' directory object.</p>

<pre>  $dir-&gt;chdir_for(sub {...});
</pre> <h3>chdir_local</h3>
<p>Change to $dir, but return to the current cwd when $token goes out of scope.</p>

<pre>  my $token = $self-&gt;chdir_local;
</pre> <h2>Temporary Directories and Files</h2>
<p>These methods use the $dir object as a parent location for the temp path. To use your system's global temp space (e.g. '/tmp/'), just replace $dir with 'File::Fu'.</p>

<pre>  File::Fu-&gt;temp_dir;              # '/tmp/'
  File::Fu-&gt;dir-&gt;temp_dir;         # './'
  File::Fu-&gt;dir(&quot;foo&quot;)-&gt;temp_dir;  # 'foo/'
  File::Fu-&gt;temp_file;             # '/tmp/'
  File::Fu-&gt;dir-&gt;temp_file;        # './'
  File::Fu-&gt;dir(&quot;foo&quot;)-&gt;temp_file; # 'foo/'
</pre> <h3>temp_dir</h3>
<p>Return a temporary directory in $dir.</p>

<pre>  my $dir = $dir-&gt;temp_dir;
</pre> <h3>temp_file</h3>
<p>Return a filehandle to a temporary file in $dir.</p>

<pre>  my $handle = $dir-&gt;temp_file;
</pre> <h2>AUTHOR</h2>
<p>Eric Wilhelm @ &lt;ewilhelm at cpan dot org&gt;</p>
<p>http://scratchcomputing.com/</p> <h2>BUGS</h2>
<p>If you found this module on CPAN, please report any bugs or feature requests through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>
<p>If you pulled this development version from my /svn/, please contact me directly.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008 Eric L. Wilhelm, All Rights Reserved.</p> <h2>NO WARRANTY</h2>
<p>Absolutely, positively NO WARRANTY, neither express or implied, is offered with this software. You use this software at your own risk. In case of loss, no person or entity owes you anything whatsoever. You have been warned.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
