---
title: "Cwd::Guard(3)"
name: "cwd-guard"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cwd-guard/"
description: "Cwd::Guard – Temporary changing working directory (chdir)"
---

<p>Cwd::Guard – Temporary changing working directory (chdir)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cwd::Guard qw/cwd_guard/;
  use Cwd;
  my $dir = getcwd;
  MYBLOCK: {
      my $guard = cwd_guard('/tmp/xxxxx') or die "failed chdir: $Cwd::Guard::Error";
      # chdir to /tmp/xxxxx
  }
  # back to $dir</code></pre><h2>DESCRIPTION</h2>
<p>CORE::chdir Cwd:: Guard can change the current directory (chdir) using a limited scope.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>cwd_guard($dir);</dt> 
<dd>chdir to $dir and returns Cwd::Guard object. return to current working directory, if this object destroyed. if failed to chdir, cwd_guard return undefined value. You can get error messages with $Gwd::Guard::Error.</dd>
</dl> <h2>AUTHOR</h2>
<p>Masahiro Nagano &lt;kazeburo {at} gmail.com&gt;</p> <h2>SEE ALSO</h2>
<p>File::chdir, File::pushd</p> <h2>LICENSE</h2>
<p>Copyright (C) Masahiro Nagano</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
