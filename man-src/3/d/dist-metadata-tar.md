---
title: "Dist::Metadata::Tar(3)"
name: "dist-metadata-tar"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-metadata-tar/"
description: "Dist::Metadata::Tar – Enable Dist::Metadata for tar files"
---

<p>Dist::Metadata::Tar – Enable Dist::Metadata for tar files</p> <h2>VERSION</h2>
<p>version 0.927</p> <h2>SYNOPSIS</h2>
<pre><code>  my $dist = Dist::Metadata-&gt;new(file =&gt; $path_to_archive);</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of Dist::Metadata::Dist (actually of Dist::Metadata::Archive) to enable determining the metadata from a tar file.</p>
<p>This is probably the most useful subclass.</p>
<p>It's probably not very useful on it's own though, and should be used from &quot;new&quot; in Dist::Metadata.</p> <h2>AUTHOR</h2>
<p>Randy Stauner &lt;rwstauner@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Randy Stauner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
