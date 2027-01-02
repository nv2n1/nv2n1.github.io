---
title: "Archive::Any::Create(3)"
name: "archive-any-create"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive-any-create/"
description: "Archive::Any::Create – Abstract API to create archives (tar.gz and zip)"
---

<p>Archive::Any::Create – Abstract API to create archives (tar.gz and zip)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Archive::Any::Create;
  my $archive = Archive::Any::Create-&gt;new;
  $archive-&gt;container('foo');               # top-level directory
  $archive-&gt;add_file('bar.txt', $data);     # foo/bar.txt
  $archive-&gt;add_file('bar/baz.txt', $data); # foo/bar/baz.txt
  $archive-&gt;write_file('foo.tar.gz');
  $archive-&gt;write_file('foo.zip');
  $archive-&gt;write_filehandle(\*STDOUT, 'tar.gz');</code></pre><h2>DESCRIPTION</h2>
<p>Archive::Any::Create is a wrapper module to create tar/tar.gz/zip files with a single easy-to-use API.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Create new Archive::Any::Create object. No parameters.</dd> 
<dt>container($dir)</dt> 
<dd>Specify a top-level directory (or folder) to contain multiple files. Not necessary but recommended to create a good-manner archive file.</dd> 
<dt>add_file($file, $data)</dt> 
<dd>Add a file that contains $data as its content. $file can be a file in the nested subdirectory.</dd> 
<dt>write_file($filename)</dt> 
<dd>Write an archive file named $filename. This method is DWIMmy, in the sense that it automatically dispatches archiving module based on its filename. So, &quot;$archive-&gt;write_file(&quot;foo.tar.gz&quot;)&quot; will create a tarball and &quot;$archive-&gt;write_file(&quot;foo.zip&quot;)&quot; will create a zip file with the same contents.</dd> 
<dt>write_filehandle($fh, $format)</dt> 
<dd>Write an archive data stream into filehandle. $format is either, <i>tar</i>, <i>tar.gz</i> or <i>zip</i>.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Archive::Any, Archive::Tar, Archive::Zip</p>
