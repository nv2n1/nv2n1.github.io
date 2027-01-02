---
title: "Archive::Peek(3)"
name: "archive-peek"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive-peek/"
description: "Archive::Peek – Peek into archives without extracting them"
---

<p>Archive::Peek – Peek into archives without extracting them</p> <h2>SYNOPSIS</h2>
<pre><code>  use Archive::Peek;
  my $peek = Archive::Peek-&gt;new( filename =&gt; 'archive.tgz' );
  my @files = $peek-&gt;files();
  my $contents = $peek-&gt;file('README.txt')</code></pre><h2>DESCRIPTION</h2>
<p>This module lets you peek into archives without extracting them. It currently supports tar files and zip files. To support Bzip2- compressed files, you should install IO::Uncompress::Bunzip2.</p> <h2>METHODS</h2> <h3>new</h3>
<p>The constructor takes the filename of the archive to peek into:</p>

<pre>  my $peek = Archive::Peek-&gt;new( filename =&gt; 'archive.tgz' );
</pre> <h3>files</h3>
<p>Returns the files in the archive:</p>

<pre>  my @files = $peek-&gt;files();
</pre> <h3>file</h3>
<p>Returns the contents of a file in the archive:</p>

<pre>  my $contents = $peek-&gt;file('README.txt')
</pre> <h2>AUTHOR</h2>
<p>Leon Brocard &lt;acme@astray.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008, Leon Brocard.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
