---
title: "File::Fu::File::Temp(3)"
name: "file-fu-file-temp"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-fu-file-temp/"
description: "File::Fu::File::Temp – temporary files"
---

<p>File::Fu::File::Temp – temporary files</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::Fu;
  my $handle = File::Fu-&gt;temp_file;</code></pre><h3>new</h3><p>The directory argument is required, followed by an optional template argument and/or flags. The template may contain some number of 'X' characters. If it does not, ten of them will be appended.</p><pre><code>  my $handle = File::Fu::File::Temp-&gt;new($dir, 'foo');
  my $file = $handle-&gt;name;</code></pre><p>By default, the file will be deleted when the handle goes out of scope. Optionally, it may be deleted immediately after creation or just not deleted.</p><pre><code>  my $handle = File::Fu::File::Temp-&gt;new($dir, 'foo', -secure);
  my $handle = File::Fu::File::Temp-&gt;new($dir, -noclean);
  # also $handle-&gt;noclean;</code></pre><dl> 
<dt>-secure</dt> 
<dd>Delete the named file (if the OS supports it) immediately after opening. <p>Calling <b>name()</b> on this sort of handle throws an error.</p> </dd> 
<dt>-nocleanup</dt> 
<dd>Don't attempt to remove the file when the $handle goes out of scope.</dd>
</dl><h3>name</h3><pre><code>  my $file_obj = $handle-&gt;name;</code></pre><h3>nocleanup</h3><p>Disable autocleanup.</p><pre><code>  $handle-&gt;nocleanup;</code></pre><h3>write</h3><p>Write @content to the tempfile and close it.</p><pre><code>  $handle = $handle-&gt;write(@content);</code></pre><h3>do</h3><p>Execute subref with $handle as $_. If you chain this with the constructor, the destructor cleanup will happen immediately after sub has returned.</p><pre><code>  my @x = $handle-&gt;do(sub {something($_-&gt;name); ...});</code></pre><h3>DESTROY</h3><p>Called automatically when the handle goes out of scope.</p><pre><code>  $handle-&gt;DESTROY;</code></pre><h3>XXX</h3><p>Constant representing a chunk of X characters.</p><h2>AUTHOR</h2>
<p>Eric Wilhelm @ &lt;ewilhelm at cpan dot org&gt;</p>
<p>http://scratchcomputing.com/</p> <h2>BUGS</h2>
<p>If you found this module on CPAN, please report any bugs or feature requests through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>
<p>If you pulled this development version from my /svn/, please contact me directly.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008 Eric L. Wilhelm, All Rights Reserved.</p> <h2>NO WARRANTY</h2>
<p>Absolutely, positively NO WARRANTY, neither express or implied, is offered with this software. You use this software at your own risk. In case of loss, no person or entity owes you anything whatsoever. You have been warned.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
