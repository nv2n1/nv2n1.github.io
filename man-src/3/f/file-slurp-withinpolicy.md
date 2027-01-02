---
title: "File::Slurp::WithinPolicy(3)"
name: "file-slurp-withinpolicy"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-slurp-withinpolicy/"
description: "File::Slurp::WithinPolicy – Applies filesystem policies to File::Slurp"
---

<p>File::Slurp::WithinPolicy – Applies filesystem policies to File::Slurp</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::Slurp::WithinPolicy qw(:all);
  my $text = read_file( 'filename' );
  my @lines = read_file( 'filename' );
  write_file( 'filename', $text );
  append_file( 'filename', $more_text );
  overwrite_file( 'filename', $text );
  my @files = read_dir( '/path/to/dir' );</code></pre><h2>DESCRIPTION</h2>
<p>This provides the File::Slurp interface within a policy defined by File::Policy. By default, File::Policy is a no-op and this behaves identically to File::Slurp. System administrators may want to override the default File::Policy implementation to enforce a local filesystem policy (see File::Policy).</p> <h2>FUNCTIONS</h2> <h3>read_dir</h3>
<p>See &quot;read_dir&quot; in File::Slurp</p> <h3>read_file</h3>
<p>See &quot;read_file&quot; in File::Slurp</p> <h3>write_file</h3>
<p>See &quot;write_file&quot; in File::Slurp</p> <h3>append_file</h3>
<p>See &quot;append_file&quot; in File::Slurp</p> <h3>overwrite_file</h3>
<p>See &quot;overwrite_file&quot; in File::Slurp</p> <h2>EXPORTS</h2>
<p>By default, nothing is exported. The &quot;:all&quot; tag can be used to export everything. Individual methods can also be exported.</p> <h2>SEE ALSO</h2>
<p>File::Slurp, File::Policy</p> <h2>VERSION</h2>
<p>$Revision: 1.4 $ on $Date: 2005/06/15 10:40:21 $ by $Author: simonf $</p> <h2>AUTHOR</h2>
<p>John Alden &lt;cpan _at_ bbc _dot_ co _dot_ uk&gt;</p> <h2>COPYRIGHT</h2>
<p>(c) BBC 2005. This program is free software; you can redistribute it and/or modify it under the GNU GPL.</p>
<p>See the file COPYING in this distribution, or http://www.gnu.org/licenses/gpl.txt</p>
