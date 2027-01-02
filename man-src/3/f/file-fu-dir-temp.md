---
title: "File::Fu::Dir::Temp(3)"
name: "file-fu-dir-temp"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-fu-dir-temp/"
description: "File::Fu::Dir::Temp – temporary directories"
---

<p>File::Fu::Dir::Temp – temporary directories</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::Fu;
  my $dir = File::Fu-&gt;temp_dir;</code></pre><h3>new</h3><pre><code>  my $tmp = File::Fu::Dir::Temp-&gt;new($dir, 'foo');</code></pre><h3>chdir</h3><pre><code>  my $dir = $dir-&gt;chdir;</code></pre><h3>rename</h3><pre><code>Same as the base rename(), but promotes the temp dir to a regular Dir object (prevents any cleanup actions.)
  $temp = $temp-&gt;rename($dest);</code></pre><h3>nocleanup</h3><p>Disable autocleanup.</p><pre><code>  $dir-&gt;nocleanup;</code></pre><h3>DESTROY</h3><p>Called automatically when the object goes out of scope.</p><pre><code>  $dir-&gt;DESTROY;</code></pre><h2>AUTHOR</h2>
<p>Eric Wilhelm @ &lt;ewilhelm at cpan dot org&gt;</p>
<p>http://scratchcomputing.com/</p> <h2>BUGS</h2>
<p>If you found this module on CPAN, please report any bugs or feature requests through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>
<p>If you pulled this development version from my /svn/, please contact me directly.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008 Eric L. Wilhelm, All Rights Reserved.</p> <h2>NO WARRANTY</h2>
<p>Absolutely, positively NO WARRANTY, neither express or implied, is offered with this software. You use this software at your own risk. In case of loss, no person or entity owes you anything whatsoever. You have been warned.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
