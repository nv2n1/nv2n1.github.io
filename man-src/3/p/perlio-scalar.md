---
title: "PerlIO::scalar(3)"
name: "perlio-scalar"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlio-scalar/"
description: "PerlIO::scalar – in-memory IO, scalar IO"
---

<p>PerlIO::scalar – in-memory IO, scalar IO</p> <h2>SYNOPSIS</h2>
<pre><code>   my $scalar = '';
   ...
   open my $fh, "&lt;",  \$scalar or die;
   open my $fh, "&gt;",  \$scalar or die;
   open my $fh, "&gt;&gt;", \$scalar or die;</code></pre><p>or</p><pre><code>   my $scalar = '';
   ...
   open my $fh, "&lt;:scalar",  \$scalar or die;
   open my $fh, "&gt;:scalar",  \$scalar or die;
   open my $fh, "&gt;&gt;:scalar", \$scalar or die;</code></pre><h2>DESCRIPTION</h2>
<p>A filehandle is opened but the file operations are performed &quot;in-memory&quot; on a scalar variable. All the normal file operations can be performed on the handle. The scalar is considered a stream of bytes. Currently fileno($fh) returns -1.</p>
<p>Attempting to open a read-only scalar for writing will fail, and if warnings are enabled, produce a warning.</p> <h2>IMPLEMENTATION NOTE</h2>
<p>&quot;PerlIO::scalar&quot; only exists as a stub. One does not need to explicitly &quot;use PerlIO::scalar&quot;.</p>
