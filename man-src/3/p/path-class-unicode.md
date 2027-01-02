---
title: "Path::Class::Unicode(3)"
name: "path-class-unicode"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-class-unicode/"
description: "Path::Class::Unicode – Maps Unicode filenames to local encoding and code pages"
---

<p>Path::Class::Unicode – Maps Unicode filenames to local encoding and code pages</p> <h2>SYNOPSIS</h2>
<pre><code>  use Path::Class::Unicode;
  # Use ufile() to create Unicode objects
  my $fn   = "\x{55ed}.txt";
  my $file = ufile("path", $fn);
  my $fh = $file-&gt;open;
  my $fn   = "\x{55ed}.txt";
  my $file = ufile("/path", $fn);
  my $uri  = $file-&gt;uri;  # file:///path/%E5%97%AD.txt (always utf-8)
  my $fh   = ufile_from_uri($uri)-&gt;open;</code></pre><h2>DESCRIPTION</h2>
<p>Path::Class::Unicode is a Path::Class extension to handle Unicode file names by mapping them to local encodings when stringified. It maps to UTF-8 for all UNIX systems including Mac OS X and uses Windows code page (like cp932 for Japanese) in Win32 systems.</p>
<p>It's very useful if you store file paths using URI representation like &lt;file://&gt; and uses URI escaped UTF-8 characters for non-ASCII characters. See Path::Class::URI for details.</p> <h2>TODO</h2>
<p>It would be nice if we could proxy filehandles using Win32API::File.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@cpan.org&gt;</p>
<p>mattn</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
