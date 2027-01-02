---
title: "Path::Class::URI(3)"
name: "path-class-uri"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-class-uri/"
description: "Path::Class::URI – Serializes and deserializes Path::Class objects as file:// URI"
---

<p>Path::Class::URI – Serializes and deserializes Path::Class objects as file:// URI</p> <h2>SYNOPSIS</h2>
<pre><code>  use Path::Class;
  use Path::Class::URI;
  my $file = file('bob', 'john.txt');
  my $uri  = $file-&gt;uri; # file:bob/john.txt
  file('', 'tmp', 'bar.txt')-&gt;uri; # file:///tmp/bar.txt
  my $file = file_from_uri("file:///tmp/bar.txt"); # or URI::file object
  $fh = $file-&gt;open;</code></pre><h2>DESCRIPTION</h2>
<p>Path::Class::URI is an extension to Path::Class to serialize file path from and to <i>file://</i> form URI objects.</p>
<p>This module encodes and decodes non URI-safe characters using its literal byte encodings. If you call <i>uri</i> methods on Win32 Path::File objects, you'll get local filename encodings.</p>
<p>If you want to avoid that and always use UTF-8 filename encodings in URI, see Path::Class::Unicode bundled in this distribution.</p> <h2>METHODS</h2>
<dl> 
<dt>uri (Path::Class::Entity)</dt> 
<dd> <pre>  $uri = $file-&gt;uri;
  $uri = $dir-&gt;uri;
    </pre> <p>returns URI object representing Path::Class file and directory.</p> </dd> 
<dt>from_uri (Path::Class::Entity)</dt> 
<dd> <pre>  $file = Path::Class::File-&gt;from_uri($uri);
  $dir  = Path::Class::Dir-&gt;from_uri($uri);
    </pre> <p>Deserializes URI object (or string) into Path::Class objects.</p> </dd> 
<dt>file_from_uri, dir_from_uri</dt> 
<dd>Shortcuts for those <i>from_uri</i> methods. Exported by default.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Path::Class, URI::file</p>
