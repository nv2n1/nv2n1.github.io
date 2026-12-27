---
title: "File::Spec::Win32(3)"
name: "file-spec-win32"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-spec-win32/"
description: "File::Spec::Win32 – methods for Win32 file specs"
---

<p>File::Spec::Win32 – methods for Win32 file specs</p> <h2>SYNOPSIS</h2>
<pre><code> require File::Spec::Win32; # Done internally by File::Spec if needed</code></pre><h2>DESCRIPTION</h2>
<p>See File::Spec::Unix for a documentation of the methods provided there. This package overrides the implementation of these methods, not the semantics.</p>
<dl> 
<dt>devnull</dt> 
<dd>Returns a string representation of the null device.</dd> 
<dt>tmpdir</dt> 
<dd>Returns a string representation of the first existing directory from the following list:  <pre>    $ENV{TMPDIR}
    $ENV{TEMP}
    $ENV{TMP}
    SYS:/temp
    C:\system\temp
    C:/temp
    /tmp
    /
    </pre> <p>The SYS:/temp is preferred in Novell NetWare and the C:\system\temp for Symbian (the File::Spec::Win32 is used also for those platforms).</p> <p>If running under taint mode, and if the environment variables are tainted, they are not used.</p> </dd> 
<dt>case_tolerant</dt> 
<dd>MSWin32 case-tolerance depends on <b>GetVolumeInformation()</b> $ouFsFlags == FS_CASE_SENSITIVE, indicating the case significance when comparing file specifications. Since XP FS_CASE_SENSITIVE is effectively disabled for the NT subsubsystem. See &lt;http://cygwin.com/ml/cygwin/2007-07/msg00891.html&gt; Default: 1</dd> 
<dt>file_name_is_absolute</dt> 
<dd>As of right now, this returns 2 if the path is absolute with a volume, 1 if it's absolute with no volume, 0 otherwise.</dd> 
<dt>catfile</dt> 
<dd>Concatenate one or more directory names and a filename to form a complete path ending with a filename</dd> 
<dt>canonpath</dt> 
<dd>No physical check on the filesystem, but a logical cleanup of a path. On UNIX eliminated successive slashes and successive &quot;/.&quot;. On Win32 makes  <pre>        dir1\dir2\dir3\..\..\dir4 -&gt; \dir\dir4 and even
        dir1\dir2\dir3\...\dir4   -&gt; \dir\dir4
    </pre> </dd> 
<dt>splitpath</dt> 
<dd> <pre>   ($volume,$directories,$file) = File::Spec-&gt;splitpath( $path );
   ($volume,$directories,$file) = File::Spec-&gt;splitpath( $path,
                                                         $no_file );
    </pre> <p>Splits a path into volume, directory, and filename portions. Assumes that the last file is a path unless the path ends in '\\', '\\.', '\\..' or $no_file is true. On Win32 this means that $no_file true makes this return ( $volume, $path, '' ).</p> <p>Separators accepted are \ and /.</p> <p>Volumes can be drive letters or UNC sharenames (\\server\share).</p> <p>The results can be passed to &quot;catpath&quot; to get back a path equivalent to (usually identical to) the original path.</p> </dd> 
<dt>splitdir</dt> 
<dd>The opposite of <b>catdir()</b>.  <pre>    @dirs = File::Spec-&gt;splitdir( $directories );
    </pre> <p>$directories must be only the directory portion of the path on systems that have the concept of a volume or that have path syntax that differentiates files from directories.</p> <p>Unlike just splitting the directories on the separator, leading empty and trailing directory entries can be returned, because these are significant on some OSs. So,</p>  <pre>    File::Spec-&gt;splitdir( &quot;/a/b//c/&quot; );
    </pre> <p>Yields:</p>  <pre>    ( '', 'a', 'b', '', 'c', '' )
    </pre> </dd> 
<dt>catpath</dt> 
<dd>Takes volume, directory and file portions and returns an entire path. Under Unix, $volume is ignored, and this is just like <b>catfile()</b>. On other OSs, the $volume become significant.</dd>
</dl> <h3>Note For File::Spec::Win32 Maintainers</h3>
<p>Novell NetWare inherits its File::Spec behaviour from File::Spec::Win32.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004,2007 by the Perl 5 Porters. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>See File::Spec and File::Spec::Unix. This package overrides the implementation of these methods, not the semantics.</p>
