---
title: "File::Fu::Base(3)"
name: "file-fu-base"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-fu-base/"
description: "File::Fu::Base – nothing to see here"
---

<p>File::Fu::Base – nothing to see here</p> <h2>SYNOPSIS</h2>
<h3>clone</h3><pre><code>  my $obj = $obj-&gt;clone;</code></pre><h3>clonedo</h3><pre><code>  $clone = $self-&gt;clonedo($action, @args);</code></pre><h3>error</h3><pre><code>  $package-&gt;error($op);</code></pre><h2>Filetests</h2> <h3>r w x o R W X O e z s f d l p S b c t u g k T B M A C</h3>
<p>See perldoc -f -x</p> <h2>File::Spec stuff</h2>
<p>This needs to be redone.</p> <h3>is_absolute</h3> <h3>relative</h3>
<p>Get a relative name.</p>

<pre>  my $rel = $abs-&gt;relative;
</pre>
<p>Also, with optional relative-to directory:</p>

<pre>  my $rel = $abs-&gt;relative($to);
</pre> <h3>relative_to</h3>
<p>Same as <b>relative()</b>, but requires the $dir argument.</p>

<pre>  my $rel = $abs-&gt;relative_to($dir);
</pre> <h3>resolve</h3>
<p>Fully resolve any symlinks;</p>

<pre>  my $path = $path-&gt;resolve;
</pre> <h3>relative_symlink</h3>
<p>Where $path and $linkname are both relative to the current directory.</p>

<pre>  $path-&gt;relative_symlink($linkname);
</pre> <h3>utime</h3>
<p>Update the file timestamps.</p>

<pre>  $file-&gt;utime($atime, $mtime);
</pre>
<p>Optionally, set both to the same time.</p>

<pre>  $file-&gt;utime($time);
</pre>
<p>Also see <b>touch()</b>.</p> <h3>chmod</h3>
<pre>  $path-&gt;chmod($mode);
</pre> <h3>rename</h3>
<p>Calls the builtin <b>rename()</b> on the $path and returns a new object with that name.</p>

<pre>  $path = $path-&gt;rename($newname);
</pre> <h2>Stat Object</h2>
<p>The <b>stat()</b> and <b>lstat()</b> methods both return a File::stat object.</p> <h3>stat</h3>
<pre>  my $st = $obj-&gt;stat;
</pre> <h3>lstat</h3>
<p>Same as stat, but does not dereference symlinks.</p>

<pre>  my $st = $obj-&gt;lstat;
</pre> <h3>is_same</h3>
<p>Returns true if the two paths are the same. This is by string equality, then (if both paths exist) by device+inode equality.</p>

<pre>  $bool = $path-&gt;is_same($other);
</pre> <h2>AUTHOR</h2>
<p>Eric Wilhelm @ &lt;ewilhelm at cpan dot org&gt;</p>
<p>http://scratchcomputing.com/</p> <h2>BUGS</h2>
<p>If you found this module on CPAN, please report any bugs or feature requests through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>
<p>If you pulled this development version from my /svn/, please contact me directly.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008 Eric L. Wilhelm, All Rights Reserved.</p> <h2>NO WARRANTY</h2>
<p>Absolutely, positively NO WARRANTY, neither express or implied, is offered with this software. You use this software at your own risk. In case of loss, no person or entity owes you anything whatsoever. You have been warned.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
