---
title: "File::Spec::AmigaOS(3)"
name: "file-spec-amigaos"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-spec-amigaos/"
description: "File::Spec::AmigaOS – File::Spec for AmigaOS"
---

<p>File::Spec::AmigaOS – File::Spec for AmigaOS</p> <h2>SYNOPSIS</h2>
<pre><code> require File::Spec::AmigaOS; # Done automatically by File::Spec
                              # if needed</code></pre><h2>DESCRIPTION</h2>
<p>Methods for manipulating file specifications.</p> <h2>METHODS</h2>
<dl> 
<dt>tmpdir</dt> 
<dd>Returns $ENV{TMPDIR} or if that is unset, &quot;/t&quot;.</dd> 
<dt>file_name_is_absolute</dt> 
<dd>Returns true if there's a colon in the file name, or if it begins with a slash.</dd>
</dl>
<p>All the other methods are from File::Spec::Unix.</p>
