---
title: "Archive::Any(3)"
name: "archive-any"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive-any/"
description: "Archive::Any – Single interface to deal with file archives."
---

<p>Archive::Any – Single interface to deal with file archives.</p> <h2>VERSION</h2>
<p>version 0.0946</p> <h2>SYNOPSIS</h2>
<pre><code>    use Archive::Any;
    my $archive = Archive::Any-&gt;new( 'archive_file.zip' );
    my @files = $archive-&gt;files;
    $archive-&gt;extract;
    my $type = $archive-&gt;type;
    $archive-&gt;is_impolite;
    $archive-&gt;is_naughty;</code></pre><h2>DESCRIPTION</h2>
<p>This module is a single interface for manipulating different archive formats. Tarballs, zip files, etc.</p>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>    my $archive = Archive::Any-&gt;new( $archive_file );
    my $archive_with_type = Archive::Any-&gt;new( $archive_file, $type );
    </pre> <p>$type is optional. It lets you force the file type in case Archive::Any can't figure it out.</p> </dd> 
<dt><b>extract</b></dt> 
<dd> <pre>    $archive-&gt;extract;
    $archive-&gt;extract( $directory );
    </pre> <p>Extracts the files in the archive to the given $directory. If no $directory is given, it will go into the current working directory.</p> </dd> 
<dt><b>files</b></dt> 
<dd> <pre>    my @file = $archive-&gt;files;
    </pre> <p>A list of files in the archive.</p> </dd> 
<dt><b>mime_type</b></dt> 
<dd> <pre>    my $mime_type = $archive-&gt;mime_type();
    </pre> <p>Returns the mime type of the archive.</p> </dd> 
<dt><b>is_impolite</b></dt> 
<dd> <pre>    my $is_impolite = $archive-&gt;is_impolite;
    </pre> <p>Checks to see if this archive is going to unpack into the current directory rather than create its own.</p> </dd> 
<dt><b>is_naughty</b></dt> 
<dd> <pre>    my $is_naughty = $archive-&gt;is_naughty;
    </pre> <p>Checks to see if this archive is going to unpack <b>outside</b> the current directory.</p> </dd>
</dl> <h2>DEPRECATED</h2>
<dl> 
<dt><b>type</b></dt> 
<dd> <pre>    my $type = $archive-&gt;type;
    </pre> <p>Returns the type of archive. This method is provided for backwards compatibility in the Tar and Zip plugins and will be going away <b>soon</b> in favor of &quot;mime_type&quot;.</p> </dd>
</dl> <h2>PLUGINS</h2>
<p>For detailed information on writing plugins to work with Archive::Any, please see the pod documentation for Archive::Any::Plugin.</p> <h2>SEE ALSO</h2>
<p>Archive::Any::Plugin</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Archive::Any
</pre>
<p>You can also look for information at:</p>
<ul> <li>MetaCPAN <p>&lt;https://metacpan.org/module/Archive::Any&gt;</p> </li> <li>Issue tracker <p>&lt;https://github.com/oalders/archive-any/issues&gt;</p> </li>
</ul> <h2>AUTHORS</h2>
<ul> <li>Clint Moore</li> <li>Michael G Schwern (author emeritus)</li> <li>Olaf Alders (current maintainer)</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Michael G Schwern, Clint Moore, Olaf Alders.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
