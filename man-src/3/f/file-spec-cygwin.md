---
title: "File::Spec::Cygwin(3)"
name: "file-spec-cygwin"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-spec-cygwin/"
description: "File::Spec::Cygwin – methods for Cygwin file specs"
---

<p>File::Spec::Cygwin – methods for Cygwin file specs</p> <h2>SYNOPSIS</h2>
<pre><code> require File::Spec::Cygwin; # Done internally by File::Spec if needed</code></pre><h2>DESCRIPTION</h2>
<p>See File::Spec and File::Spec::Unix. This package overrides the implementation of these methods, not the semantics.</p>
<p>This module is still in beta. Cygwin-knowledgeable folks are invited to offer patches and suggestions.</p>
<dl> 
<dt>canonpath</dt> 
<dd>Any &quot;\&quot; (backslashes) are converted to &quot;/&quot; (forward slashes), and then File::Spec::Unix <b>canonpath()</b> is called on the result.</dd> 
<dt>file_name_is_absolute</dt> 
<dd>True is returned if the file name begins with &quot;drive_letter:&quot;, and if not, File::Spec::Unix <b>file_name_is_absolute()</b> is called.</dd> 
<dt>tmpdir (override)</dt> 
<dd>Returns a string representation of the first existing directory from the following list:  <pre>    $ENV{TMPDIR}
    /tmp
    $ENV{'TMP'}
    $ENV{'TEMP'}
    C:/temp
    </pre> <p>If running under taint mode, and if the environment variables are tainted, they are not used.</p> </dd> 
<dt>case_tolerant</dt> 
<dd>Override Unix. Cygwin case-tolerance depends on managed mount settings and as with MsWin32 on <b>GetVolumeInformation()</b> $ouFsFlags == FS_CASE_SENSITIVE, indicating the case significance when comparing file specifications. Default: 1</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004,2007 by the Perl 5 Porters. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
