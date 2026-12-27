---
title: "File::Spec::Unix(3)"
name: "file-spec-unix"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-spec-unix/"
description: "File::Spec::Unix – File::Spec for Unix, base for other File::Spec modules"
---

<p>File::Spec::Unix – File::Spec for Unix, base for other File::Spec modules</p> <h2>SYNOPSIS</h2>
<pre><code> require File::Spec::Unix; # Done automatically by File::Spec</code></pre><h2>DESCRIPTION</h2>
<p>Methods for manipulating file specifications. Other File::Spec modules, such as File::Spec::Mac, inherit from File::Spec::Unix and override specific methods.</p> <h2>METHODS</h2>
<dl> 
<dt><b>canonpath()</b></dt> 
<dd>No physical check on the filesystem, but a logical cleanup of a path. On UNIX eliminates successive slashes and successive &quot;/.&quot;.  <pre>    $cpath = File::Spec-&gt;canonpath( $path ) ;
    </pre> <p>Note that this does *not* collapse <i>x/../y</i> sections into <i>y</i>. This is by design. If <i>/foo</i> on your system is a symlink to <i>/bar/baz</i>, then <i>/foo/../quux</i> is actually <i>/bar/quux</i>, not <i>/quux</i> as a naive <i>../</i>-removal would give you. If you want to do this kind of processing, you probably want &quot;Cwd&quot;'s realpath() function to actually traverse the filesystem cleaning up paths like this.</p> </dd> 
<dt><b>catdir()</b></dt> 
<dd>Concatenate two or more directory names to form a complete path ending with a directory. But remove the trailing slash from the resulting string, because it doesn't look good, isn't necessary and confuses OS2. Of course, if this is the root directory, don't cut off the trailing slash :-)</dd> 
<dt>catfile</dt> 
<dd>Concatenate one or more directory names and a filename to form a complete path ending with a filename</dd> 
<dt>curdir</dt> 
<dd>Returns a string representation of the current directory. &quot;.&quot; on UNIX.</dd> 
<dt>devnull</dt> 
<dd>Returns a string representation of the null device. &quot;/dev/null&quot; on UNIX.</dd> 
<dt>rootdir</dt> 
<dd>Returns a string representation of the root directory. &quot;/&quot; on UNIX.</dd> 
<dt>tmpdir</dt> 
<dd>Returns a string representation of the first writable directory from the following list or the current directory if none from the list are writable:  <pre>    $ENV{TMPDIR}
    /tmp
    </pre> <p>If running under taint mode, and if $ENV{TMPDIR} is tainted, it is not used.</p> </dd> 
<dt>updir</dt> 
<dd>Returns a string representation of the parent directory. &quot;..&quot; on UNIX.</dd> 
<dt>no_upwards</dt> 
<dd>Given a list of file names, strip out those that refer to a parent directory. (Does not strip symlinks, only '.', '..', and equivalents.)</dd> 
<dt>case_tolerant</dt> 
<dd>Returns a true or false value indicating, respectively, that alphabetic is not or is significant when comparing file specifications.</dd> 
<dt>file_name_is_absolute</dt> 
<dd>Takes as argument a path and returns true if it is an absolute path. <p>This does not consult the local filesystem on Unix, Win32, OS/2 or Mac OS (Classic). It does consult the working environment for VMS (see &quot;file_name_is_absolute&quot; in File::Spec::VMS).</p> </dd> 
<dt>path</dt> 
<dd>Takes no argument, returns the environment variable PATH as an array.</dd> 
<dt>join</dt> 
<dd>join is the same as catfile.</dd> 
<dt>splitpath</dt> 
<dd> <pre>    ($volume,$directories,$file) = File::Spec-&gt;splitpath( $path );
    ($volume,$directories,$file) = File::Spec-&gt;splitpath( $path,
                                                          $no_file );
    </pre> <p>Splits a path into volume, directory, and filename portions. On systems with no concept of volume, returns '' for volume.</p> <p>For systems with no syntax differentiating filenames from directories, assumes that the last file is a path unless $no_file is true or a trailing separator or /. or /.. is present. On Unix this means that $no_file true makes this return ( '', $path, '' ).</p> <p>The directory portion may or may not be returned with a trailing '/'.</p> <p>The results can be passed to &quot;<b>catpath()</b>&quot; to get back a path equivalent to (usually identical to) the original path.</p> </dd> 
<dt>splitdir</dt> 
<dd>The opposite of &quot;<b>catdir()</b>&quot;.  <pre>    @dirs = File::Spec-&gt;splitdir( $directories );
    </pre> <p>$directories must be only the directory portion of the path on systems that have the concept of a volume or that have path syntax that differentiates files from directories.</p> <p>Unlike just splitting the directories on the separator, empty directory names ('') can be returned, because these are significant on some OSs.</p> <p>On Unix,</p>  <pre>    File::Spec-&gt;splitdir( &quot;/a/b//c/&quot; );
    </pre> <p>Yields:</p>  <pre>    ( '', 'a', 'b', '', 'c', '' )
    </pre> </dd> 
<dt><b>catpath()</b></dt> 
<dd>Takes volume, directory and file portions and returns an entire path. Under Unix, $volume is ignored, and directory and file are concatenated. A '/' is inserted if needed (though if the directory portion doesn't start with '/' it is not added). On other OSs, $volume is significant.</dd> 
<dt>abs2rel</dt> 
<dd>Takes a destination path and an optional base path returns a relative path from the base path to the destination path:  <pre>    $rel_path = File::Spec-&gt;abs2rel( $path ) ;
    $rel_path = File::Spec-&gt;abs2rel( $path, $base ) ;
    </pre> <p>If $base is not present or '', then <b>cwd()</b> is used. If $base is relative, then it is converted to absolute form using &quot;<b>rel2abs()</b>&quot;. This means that it is taken to be relative to <b>cwd()</b>.</p> <p>On systems that have a grammar that indicates filenames, this ignores the $base filename. Otherwise all path components are assumed to be directories.</p> <p>If $path is relative, it is converted to absolute form using &quot;<b>rel2abs()</b>&quot;. This means that it is taken to be relative to <b>cwd()</b>.</p> <p>No checks against the filesystem are made, so the result may not be correct if $base contains symbolic links. (Apply <b>Cwd::abs_path()</b> beforehand if that is a concern.) On VMS, there is interaction with the working environment, as logicals and macros are expanded.</p> <p>Based on code written by Shigio Yamaguchi.</p> </dd> 
<dt><b>rel2abs()</b></dt> 
<dd>Converts a relative path to an absolute path.  <pre>    $abs_path = File::Spec-&gt;rel2abs( $path ) ;
    $abs_path = File::Spec-&gt;rel2abs( $path, $base ) ;
    </pre> <p>If $base is not present or '', then <b>cwd()</b> is used. If $base is relative, then it is converted to absolute form using &quot;<b>rel2abs()</b>&quot;. This means that it is taken to be relative to <b>cwd()</b>.</p> <p>On systems that have a grammar that indicates filenames, this ignores the $base filename. Otherwise all path components are assumed to be directories.</p> <p>If $path is absolute, it is cleaned up and returned using &quot;<b>canonpath()</b>&quot;.</p> <p>No checks against the filesystem are made. On VMS, there is interaction with the working environment, as logicals and macros are expanded.</p> <p>Based on code written by Shigio Yamaguchi.</p> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 by the Perl 5 Porters. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Please submit bug reports at &lt;https://github.com/Perl/perl5/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>File::Spec</p>
