---
title: "File::MimeInfo::Cookbook(3)"
name: "file-mimeinfo-cookbook"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-mimeinfo-cookbook/"
description: "File::MimeInfo::Cookbook – various code snippets"
---

<p>File::MimeInfo::Cookbook – various code snippets</p> <h2>DESCRIPTION</h2>
<p>Some code snippets for non-basic uses of the File::MimeInfo module:</p>
<dl> 
<dt><b>Matching an extension</b></dt> 
<dd>A file does not have to actually exist in order to get a mimetype for it. This means that the following will work:  <pre>  my $extension = '*.txt';
  my $mimetype = mimetype( $extension );
    </pre> </dd> 
<dt><b>Mimetyping an scalar</b></dt> 
<dd>If you want to find the mimetype of a scalar value you need magic mimetyping; after all a scalar doesn't have a filename or inode. What you need to do is to use IO::Scalar :  <pre>  use File::MimeInfo::Magic;
  use IO::Scalar;
  my $io_scalar = new IO::Scalar \$data;
  my $mimetype = mimetype( $io_scalar );
    </pre> <p>In fact most other &quot;IO::&quot; will work as long as they support the seek() and read() methods. Of course if you want really obscure things to happen you can always write your own IO object and feed it in there.</p> <p>Be aware that when using a filehandle like this you need to set the &quot;:utf8&quot; binmode yourself if appropriate.</p> </dd> 
<dt><b>Mimetyping a filehandle</b></dt> 
<dd>Regrettably for non-seekable filehandles like STDIN simply using an &quot;IO::&quot; object will not work. You will need to buffer enough of the data for a proper mimetyping. For example you could mimetype data from STDIN like this:  <pre>  use File::MimeInfo::Magic;
  use IO::Scalar;
  my $data;
  read(STDIN, $data, $File::MimeInfo::Magic::max_buffer);
  my $io_scalar = new IO::Scalar \$data;
  my $mimetype = mimetype( $io_scalar );
    </pre> <p>Be aware that when using a filehandle like this you need to set the &quot;:utf8&quot; binmode yourself if appropriate.</p> </dd> 
<dt><b>Creating a new filename</b></dt> 
<dd>Say you have a temporary file that you want to save with a more proper filename.  <pre>  use File::MimeInfo::Magic qw#mimetype extensions#;
  use File::Copy;
  my $tmpfile = '/tmp/foo';
  my $mimetype = mimetype($tmpfile);
  my $extension = extensions($mimetype);
  my $newfile = 'untitled1';
  $newfile .= '.'.$extension if length $extension;
  move($tmpfile, $newfile);
    </pre> </dd> 
<dt><b>Force the use of a certain database directory</b></dt> 
<dd>Normally you just need to add the dir where your mime database lives to either the XDG_DATA_HOME or XDG_DATA_DIRS environment variables for it to be found. But in some rare cases you may want to by-pass this system all together. Try one of the following:  <pre>  @File::MimeInfo::DIRS = ('/home/me/share/mime');
  eval 'use File::MimeInfo';
  die if $@;
    </pre> <p>or:</p>  <pre>  use File::MimeInfo;
  @File::MimeInfo::DIRS = ('/home/me/share/mime');
  File::MimeInfo-&gt;rehash();
    </pre> <p>This can also be used for switching between databases at run time while leaving other XDG configuration stuff alone.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Jaap Karssenberg &lt;pardus@cpan.org&gt; Maintained by Michiel Beijen &lt;mb@x14.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005, 2012 Jaap G Karssenberg. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>File::MimeInfo</p>
