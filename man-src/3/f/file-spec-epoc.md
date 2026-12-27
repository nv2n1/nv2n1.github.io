---
title: "File::Spec::Epoc(3)"
name: "file-spec-epoc"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-spec-epoc/"
description: "File::Spec::Epoc – methods for Epoc file specs"
---

<p>File::Spec::Epoc – methods for Epoc file specs</p> <h2>SYNOPSIS</h2>
<pre><code> require File::Spec::Epoc; # Done internally by File::Spec if needed</code></pre><h2>DESCRIPTION</h2>
<p>See File::Spec::Unix for a documentation of the methods provided there. This package overrides the implementation of these methods, not the semantics.</p>
<p>This package is still a work in progress. ;-)</p>
<dl> 
<dt><b>canonpath()</b></dt> 
<dd>No physical check on the filesystem, but a logical cleanup of a path. On UNIX eliminated successive slashes and successive &quot;/.&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>o.flebbe@gmx.de</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 by the Perl 5 Porters. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>See File::Spec and File::Spec::Unix. This package overrides the implementation of these methods, not the semantics.</p>
