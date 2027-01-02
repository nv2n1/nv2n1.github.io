---
title: "Archive::Any::Plugin(3)"
name: "archive-any-plugin"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive-any-plugin/"
description: "Archive::Any::Plugin – Anatomy of an Archive::Any plugin."
---

<p>Archive::Any::Plugin – Anatomy of an Archive::Any plugin.</p> <h2>VERSION</h2>
<p>version 0.0946</p> <h2>SYNOPSIS</h2>
<pre><code>Explains what is required for a working plugin to Archive::Any.</code></pre><h2>PLUGINS</h2>
<p>Archive::Any requires that your plugin define three methods, all of which are passed the absolute filename of the file. This module uses the source of Archive::Any::Plugin::Tar as an example.</p>
<dl> 
<dt><b>Subclass Archive::Any::Plugin</b></dt> 
<dd> <pre> use base 'Archive::Any::Plugin';
    </pre> </dd> 
<dt><b>can_handle</b></dt> 
<dd>This returns an array of mime types that the plugin can handle.  <pre> sub can_handle {
    return(
           'application/x-tar',
           'application/x-gtar',
           'application/x-gzip',
          );
 }
    </pre> </dd> 
<dt><b>files</b></dt> 
<dd>Return a list of items inside the archive.  <pre> sub files {
    my( $self, $file ) = @_;
    my $t = Archive::Tar-&gt;new( $file );
    return $t-&gt;list_files;
 }
    </pre> </dd> 
<dt><b>extract</b></dt> 
<dd>This method should extract the contents of $file to the current directory. Archive::Any::Plugin handles negotiating directories for you.  <pre> sub extract {
    my ( $self, $file ) = @_;
    my $t = Archive::Tar-&gt;new( $file );
    return $t-&gt;extract;
 }
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Archive::Any</p> <h2>AUTHORS</h2>
<ul> <li>Clint Moore</li> <li>Michael G Schwern (author emeritus)</li> <li>Olaf Alders (current maintainer)</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Michael G Schwern, Clint Moore, Olaf Alders.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
