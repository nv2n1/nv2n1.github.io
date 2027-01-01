---
title: "Archive::Any::Lite(3)"
name: "archive-any-lite"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive-any-lite/"
description: "Archive::Any::Lite – simple CPAN package extractor"
---

<p>Archive::Any::Lite – simple CPAN package extractor</p> <h2>SYNOPSIS</h2>
<pre><code>    use strict;
    use warnings;
    use Archive::Any::Lite;
    local $Archive::Any::Lite::IGNORE_SYMLINK = 1; # for safety
    my $tarball = 'foo.tar.gz';
    my $archive = Archive::Any::Lite-&gt;new($tarball);
    $archive-&gt;extract('into/some/directory/');</code></pre><h2>DESCRIPTION</h2>
<p>This is a fork of Archive::Any by Michael Schwern and Clint Moore. The main difference is this works properly even when you <b>fork()</b>, and may require less memory to extract a tarball. On the other hand, this isn't pluggable (this only supports file formats used in the CPAN toolchains), and this doesn't check mime types (at least as of this writing).</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $archive = Archive::Any::Lite-&gt;new($archive_file);
  my $archive = Archive::Any::Lite-&gt;new($archive_file, {tar_filter =&gt; qr/foo/});
</pre>
<p>Creates an object. You can pass an optional hash reference for finer control.</p> <h3>extract</h3>
<pre>  $archive-&gt;extract;
  $archive-&gt;extract($directory);
  $archive-&gt;extract($directory, {tar_filter =&gt; qr/foo/});
</pre>
<p>Extracts the files in the archive to the given $directory. If no $directory is given, it will go into the current working directory.</p>
<p>You can pass an optional hash reference for finer control. If passed, options passed in &quot;new&quot; will be ignored.</p> <h3>files</h3>
<pre>  my @file = $archive-&gt;files;
</pre>
<p>A list of files in the archive.</p> <h3>is_impolite</h3>
<pre>  my $is_impolite = $archive-&gt;is_impolite;
</pre>
<p>Checks to see if this archive is going to unpack into the current directory rather than create its own.</p> <h3>is_naughty</h3>
<pre>  my $is_naughty = $archive-&gt;is_naughty;
</pre>
<p>Checks to see if this archive is going to unpack outside the current directory.</p> <h3>type</h3>
<p>Deprecated. For backward compatibility only.</p> <h2>GLOBAL VARIABLE</h2> <h3>$IGNORE_SYMLINK</h3>
<p>If set to true, symlinks (and hardlinks for tarball) will be ignored.</p> <h2>SEE ALSO</h2>
<p>Archive::Any, Archive::Tar::Streamed</p> <h2>AUTHOR</h2>
<p>Archive::Any is written by Michael G Schwern and Clint Moore.</p>
<p>Kenichi Ishigaki, &lt;ishigaki@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2012 by Kenichi Ishigaki.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
