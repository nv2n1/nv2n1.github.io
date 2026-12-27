---
title: "File::Spec::VMS(3)"
name: "file-spec-vms"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-spec-vms/"
description: "File::Spec::VMS – methods for VMS file specs"
---

<p>File::Spec::VMS – methods for VMS file specs</p> <h2>SYNOPSIS</h2>
<pre><code> require File::Spec::VMS; # Done internally by File::Spec if needed</code></pre><h2>DESCRIPTION</h2>
<p>See File::Spec::Unix for a documentation of the methods provided there. This package overrides the implementation of these methods, not the semantics.</p>
<p>The default behavior is to allow either VMS or Unix syntax on input and to return VMS syntax on output unless Unix syntax has been explicitly requested via the &quot;DECC$FILENAME_UNIX_REPORT&quot; CRTL feature.</p>
<dl> 
<dt>canonpath (override)</dt> 
<dd>Removes redundant portions of file specifications and returns results in native syntax unless Unix filename reporting has been enabled.</dd> 
<dt>catdir (override)</dt> 
<dd>Concatenates a list of file specifications, and returns the result as a native directory specification unless the Unix filename reporting feature has been enabled. No check is made for &quot;impossible&quot; cases (e.g. elements other than the first being absolute filespecs).</dd> 
<dt>catfile (override)</dt> 
<dd>Concatenates a list of directory specifications with a filename specification to build a path.</dd> 
<dt>curdir (override)</dt> 
<dd>Returns a string representation of the current directory: '[]' or '.'</dd> 
<dt>devnull (override)</dt> 
<dd>Returns a string representation of the null device: '_NLA0:' or '/dev/null'</dd> 
<dt>rootdir (override)</dt> 
<dd>Returns a string representation of the root directory: 'SYS$DISK:[000000]' or '/'</dd> 
<dt>tmpdir (override)</dt> 
<dd>Returns a string representation of the first writable directory from the following list or '' if none are writable:  <pre>    /tmp if C&lt;DECC$FILENAME_UNIX_REPORT&gt; is enabled.
    sys$scratch:
    $ENV{TMPDIR}
    </pre> <p>If running under taint mode, and if $ENV{TMPDIR} is tainted, it is not used.</p> </dd> 
<dt>updir (override)</dt> 
<dd>Returns a string representation of the parent directory: '[-]' or '..'</dd> 
<dt>case_tolerant (override)</dt> 
<dd>VMS file specification syntax is case-tolerant.</dd> 
<dt>path (override)</dt> 
<dd>Translate logical name DCL$PATH as a searchlist, rather than trying to &quot;split&quot; string value of $ENV{'PATH'}.</dd> 
<dt>file_name_is_absolute (override)</dt> 
<dd>Checks for VMS directory spec as well as Unix separators.</dd> 
<dt>splitpath (override)</dt> 
<dd> <pre>   ($volume,$directories,$file) = File::Spec-&gt;splitpath( $path );
   ($volume,$directories,$file) = File::Spec-&gt;splitpath( $path,
                                                         $no_file );
    </pre> <p>Passing a true value for $no_file indicates that the path being split only contains directory components, even on systems where you can usually (when not supporting a foreign syntax) tell the difference between directories and files at a glance.</p> </dd> 
<dt>splitdir (override)</dt> 
<dd>Split a directory specification into the components.</dd> 
<dt>catpath (override)</dt> 
<dd>Construct a complete filespec.</dd> 
<dt>abs2rel (override)</dt> 
<dd>Attempt to convert an absolute file specification to a relative specification.</dd> 
<dt>rel2abs (override)</dt> 
<dd>Return an absolute file specification from a relative one.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004-14 by the Perl 5 Porters. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>See File::Spec and File::Spec::Unix. This package overrides the implementation of these methods, not the semantics.</p>
<p>An explanation of VMS file specs can be found at &lt;http://h71000.www7.hp.com/doc/731FINAL/4506/4506pro_014.html#apps_locating_naming_files&gt;.</p>
