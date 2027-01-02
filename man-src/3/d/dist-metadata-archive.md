---
title: "Dist::Metadata::Archive(3)"
name: "dist-metadata-archive"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-metadata-archive/"
description: "Dist::Metadata::Archive – Base class for Dist::Metadata archive files"
---

<p>Dist::Metadata::Archive – Base class for Dist::Metadata archive files</p> <h2>VERSION</h2>
<p>version 0.927</p> <h2>SYNOPSIS</h2>
<pre><code>  my $dist = Dist::Metadata-&gt;new(file =&gt; $path_to_archive);</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of Dist::Metadata::Dist to enable determining the metadata from an archive file.</p>
<p>It is a base class for archive file formats:</p>
<ul> <li>Dist::Metadata::Tar</li> <li>Dist::Metadata::Zip</li>
</ul>
<p>It's not useful on it's own and should be used from &quot;new&quot; in Dist::Metadata.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  $dist = Dist::Metadata::Archive-&gt;new(file =&gt; $path);
</pre>
<p>Accepts a single &quot;file&quot; argument that should be a path to a file.</p>
<p>If called from this base class &quot;new()&quot; will delegate to a subclass based on the filename and return a blessed instance of that subclass.</p> <h3>archive</h3>
<p>Returns an object representing the archive file.</p> <h3>default_file_spec</h3>
<p>Returns &quot;Unix&quot; since most archive files are be in unix format.</p> <h3>determine_name_and_version</h3>
<p>Attempts to parse name and version from file name.</p> <h3>file</h3>
<p>The &quot;file&quot; attribute passed to the constructor, used to load &quot;archive&quot;.</p> <h3>read_archive</h3>
<pre>  $dist-&gt;read_archive($file);
</pre>
<p>Returns a format-specific object representing the specified file.</p>
<p>This <b>must</b> be defined by subclasses.</p> <h2>AUTHOR</h2>
<p>Randy Stauner &lt;rwstauner@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Randy Stauner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
