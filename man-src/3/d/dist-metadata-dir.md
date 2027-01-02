---
title: "Dist::Metadata::Dir(3)"
name: "dist-metadata-dir"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-metadata-dir/"
description: "Dist::Metadata::Dir – Enable Dist::Metadata for a directory"
---

<p>Dist::Metadata::Dir – Enable Dist::Metadata for a directory</p> <h2>VERSION</h2>
<p>version 0.927</p> <h2>SYNOPSIS</h2>
<pre><code>  my $dm = Dist::Metadata-&gt;new(dir =&gt; $path_to_dir);</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of Dist::Metadata::Dist to enable getting the dists metadata from a directory.</p>
<p>This can be useful if you already have a dist extracted into a directory.</p>
<p>It's probably not very useful on it's own though, and should be used from &quot;new&quot; in Dist::Metadata.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  $dist = Dist::Metadata::Struct-&gt;new(dir =&gt; $path);
</pre>
<p>Accepts a single 'dir' argument that should be a path to a directory.</p> <h3>determine_name_and_version</h3>
<p>Attempts to parse name and version from directory name.</p> <h3>dir</h3>
<p>Returns the &quot;dir&quot; attribute specified in the constructor.</p> <h3>file_content</h3>
<p>Returns the content for the specified file.</p> <h3>find_files</h3>
<p>Returns a list of the file names beneath the directory (relative to the directory).</p> <h3>physical_directory</h3>
<p>Returns the &quot;dir&quot; attribute since this is already a directory containing the desired files.</p> <h2>AUTHOR</h2>
<p>Randy Stauner &lt;rwstauner@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Randy Stauner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
