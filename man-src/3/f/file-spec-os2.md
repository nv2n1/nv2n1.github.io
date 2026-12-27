---
title: "File::Spec::OS2(3)"
name: "file-spec-os2"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-spec-os2/"
description: "File::Spec::OS2 – methods for OS/2 file specs"
---

<p>File::Spec::OS2 – methods for OS/2 file specs</p> <h2>SYNOPSIS</h2>
<pre><code> require File::Spec::OS2; # Done internally by File::Spec if needed</code></pre><h2>DESCRIPTION</h2>
<p>See File::Spec and File::Spec::Unix. This package overrides the implementation of these methods, not the semantics.</p>
<p>Amongst the changes made for OS/2 are...</p>
<dl> 
<dt>tmpdir</dt> 
<dd>Modifies the list of places temp directory information is looked for.  <pre>    $ENV{TMPDIR}
    $ENV{TEMP}
    $ENV{TMP}
    /tmp
    /
    </pre> </dd> 
<dt>splitpath</dt> 
<dd>Volumes can be drive letters or UNC sharenames (\\server\share).</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 by the Perl 5 Porters. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
