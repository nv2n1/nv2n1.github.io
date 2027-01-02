---
title: "PerlIO::via::Timeout(3)"
name: "perlio-via-timeout"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlio-via-timeout/"
description: "PerlIO::via::Timeout – a PerlIO layer that adds read & write timeout to a handle"
---

<p>PerlIO::via::Timeout – a PerlIO layer that adds read &amp; write timeout to a handle</p> <h2>VERSION</h2>
<p>version 0.32</p> <h2>SYNOPSIS</h2>
<pre><code>  use Errno qw(ETIMEDOUT);
  use PerlIO::via::Timeout qw(:all);
  open my $fh, '&lt;:via(Timeout)', 'foo.html';
  # set the timeout layer to be 0.5 second read timeout
  read_timeout($fh, 0.5);
  my $line = &lt;$fh&gt;;
  if ($line == undef &amp;&amp; 0+$! == ETIMEDOUT) {
    # timed out
    ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>This package implements a PerlIO layer, that adds read / write timeout. This can be useful to avoid blocking while accessing a handle (file, socket, ...), and fail after some time.</p>
<p>The timeout is implemented by using &quot;&lt;select&quot;&gt; on the handle before reading/writing.</p>
<p><b>WARNING</b> the handle won't timeout if you use &quot;sysread&quot; or &quot;syswrite&quot; on it, because these functions works at a lower level. However if you're trying to implement a timeout for a socket, see IO::Socket::Timeout that implements exactly that.</p> <h2>FUNCTIONS</h2> <h3>read_timeout</h3>
<pre>  # set a read timeout of 2.5 seconds
  read_timeout($fh, 2.5);
  # get the current read timeout
  my $secs = read_timeout($fh);
</pre>
<p>Getter / setter of the read timeout value.</p> <h3>write_timeout</h3>
<pre>  # set a write timeout of 2.5 seconds
  write_timeout($fh, 2.5);
  # get the current write timeout
  my $secs = write_timeout($fh);
</pre>
<p>Getter / setter of the write timeout value.</p> <h3>enable_timeout</h3>
<pre>  enable_timeout($fh);
</pre>
<p>Equivalent to setting timeout_enabled to 1</p> <h3>disable_timeout</h3>
<pre>  disable_timeout($fh);
</pre>
<p>Equivalent to setting timeout_enabled to 0</p> <h3>timeout_enabled</h3>
<pre>  # disable timeout
  timeout_enabled($fh, 0);
  # enable timeout
  timeout_enabled($fh, 1);
  # get the current status
  my $is_enabled = timeout_enabled($fh);
</pre>
<p>Getter / setter of the timeout enabled flag.</p> <h3>has_timeout_layer</h3>
<pre>  if (has_timeout_layer($fh)) {
    # set a write timeout of 2.5 seconds
    write_timeout($fh, 2.5);
  }
</pre>
<p>Returns whether the given filehandle is managed by PerlIO::via::Timeout.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>PerlIO::via</dt> 

</dl> <h2>THANKS TO</h2>
<dl> 
<dt>Vincent Pit</dt> 
 
<dt>Christian Hansen</dt> 
 
<dt>Leon Timmmermans</dt> 

</dl> <h2>AUTHOR</h2>
<p>Damien &quot;dams&quot; Krotkine</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Damien &quot;dams&quot; Krotkine.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
