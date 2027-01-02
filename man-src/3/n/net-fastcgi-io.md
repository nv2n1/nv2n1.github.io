---
title: "Net::FastCGI::IO(3)"
name: "net-fastcgi-io"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-fastcgi-io/"
description: "Net::FastCGI::IO – Provides functions to read and write FastCGI messages."
---

<p>Net::FastCGI::IO – Provides functions to read and write FastCGI messages.</p> <h2>SYNOPSIS</h2>
<pre><code>    # FCGI_Header
    @values = read_header($fh);
    $header = read_header($fh);
    $result = write_header($fh, $type, $request_id, $content_length, $padding_length);
    
    # FCGI_Record
    @values = read_record($fh);
    $record = read_record($fh);
    $result = write_record($fh, $type, $request_id);
    $result = write_record($fh, $type, $request_id, $content);
    
    # FCGI_Record Stream
    $result = write_stream($fh, $type, $request_id, $content);
    $result = write_stream($fh, $type, $request_id, $content, $terminate);
    
    # I/O ready
    $result = can_read($fh, $timeout);
    $result = can_write($fh, $timeout);</code></pre><h2>DESCRIPTION</h2>
<p>Provides unbuffered blocking I/O functions to read and write FastCGI messages.</p> <h2>FUNCTIONS</h2> <h3>read_header</h3>
<p>Attempts to read a &quot;FCGI_Header&quot; from file handle $fh.</p>
<p><i>Usage</i></p>

<pre>    ($type, $request_id, $content_length, $padding_length)
      = read_header($fh);
    
    $header = read_header($fh);
    say $header-&gt;{type};
    say $header-&gt;{request_id};
    say $header-&gt;{content_length};
    say $header-&gt;{padding_length};
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$fh</dt> 
<dd>The file handle to read from. Must be a file handle with a file descriptor. File handle mode should be set to binary.</dd>
</dl>
<p><i>Returns</i></p>
<p>Upon successful completion, the return value of &quot;parse_header&quot; in Net::FastCGI::Protocol. Otherwise, a false value (&quot;undef&quot; in scalar context and an empty list in list context).</p>
<p>If &quot;read_header&quot; reaches end-of-file before reading any octets, it returns a false value. If unsuccessful, &quot;read_header&quot; returns a false value and $! contains the error from the &quot;sysread&quot; call. If &quot;read_header&quot; encounters end-of-file after some but not all of the needed octets, the function returns a false value and sets $! to &quot;EPIPE&quot;.</p>
<p><i>Implementation</i></p>
<p>The implementation calls &quot;sysread&quot; in a loop, restarting if &quot;sysread&quot; returns &quot;undef&quot; with $! set to &quot;EINTR&quot;. If &quot;sysread&quot; does not provide all the requested octets, &quot;read_header&quot; continues to call &quot;sysread&quot; until either all the octets have been read, reaches end-of-file or an error occurs.</p> <h3>read_record</h3>
<p>Attempts to read a &quot;FCGI_Record&quot; from file handle $fh.</p>
<p><i>Usage</i></p>

<pre>    ($type, $request_id, $content)
      = read_record($fh);
    
    $record = read_record($fh);
    say $record-&gt;{type};
    say $record-&gt;{request_id};
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$fh</dt> 
<dd>The file handle to read from. Must be a file handle with a file descriptor. File handle mode should be set to binary.</dd>
</dl>
<p><i>Returns</i></p>
<p>Upon successful completion, the return value of &quot;parse_record&quot; in Net::FastCGI::Protocol. Otherwise, a false value (&quot;undef&quot; in scalar context and an empty list in list context).</p>
<p>If &quot;read_record&quot; reaches end-of-file before reading any octets, it returns a false value. If unsuccessful, &quot;read_record&quot; returns a false value and $! contains the error from the &quot;sysread&quot; call. If &quot;read_record&quot; encounters end-of-file after some but not all of the needed octets, the function returns a false value and sets $! to &quot;EPIPE&quot;.</p>
<p><i>Implementation</i></p>
<p>The implementation calls &quot;sysread&quot; in a loop, restarting if &quot;sysread&quot; returns &quot;undef&quot; with $! set to &quot;EINTR&quot;. If &quot;sysread&quot; does not provide all the requested octets, &quot;read_record&quot; continues to call &quot;sysread&quot; until either all the octets have been read, reaches end-of-file or an error occurs.</p> <h3>write_header</h3>
<p>Attempts to write a &quot;FCGI_Header&quot; to file handle $fh.</p>
<p><i>Usage</i></p>

<pre>    $result = write_header($fh, $type, $request_id, $content_length, $padding_length);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$fh</dt> 
<dd>The file handle to write to. Must be a file handle with a file descriptor. File handle mode should be set to binary.</dd> 
<dt>$type</dt> 
<dd>An unsigned 8-bit integer.</dd> 
<dt>$request_id</dt> 
<dd>An unsigned 16-bit integer.</dd> 
<dt>$content_length</dt> 
<dd>An unsigned 16-bit integer.</dd> 
<dt>$padding_length</dt> 
<dd>An unsigned 8-bit integer.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$result</dt> 
<dd>Upon successful completion, the number of octets actually written. Otherwise, &quot;undef&quot; and $! contains the error from the &quot;syswrite&quot; call.</dd>
</dl>
<p><i>Implementation</i></p>
<p>The implementation calls &quot;syswrite&quot; in a loop, restarting if &quot;syswrite&quot; returns &quot;undef&quot; with $! set to &quot;EINTR&quot;. If &quot;syswrite&quot; does not output all the requested octets, &quot;write_header&quot; continues to call &quot;syswrite&quot; until all the octets have been written or an error occurs.</p> <h3>write_record</h3>
<p>Attempts to write a &quot;FCGI_Record&quot; to file handle $fh.</p>
<p><i>Usage</i></p>

<pre>    $result = write_record($fh, $type, $request_id);
    $result = write_record($fh, $type, $request_id, $content);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$fh</dt> 
<dd>The file handle to write to. Must be a file handle with a file descriptor. File handle mode should be set to binary.</dd> 
<dt>$type</dt> 
<dd>An unsigned 8-bit integer.</dd> 
<dt>$request_id</dt> 
<dd>An unsigned 16-bit integer.</dd> 
<dt>$content (optional)</dt> 
<dd>A string of octets containing the content, cannot exceed 65535 octets in length.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$result</dt> 
<dd>Upon successful completion, the number of octets actually written. Otherwise, &quot;undef&quot; and $! contains the error from the &quot;syswrite&quot; call.</dd>
</dl>
<p><i>Implementation</i></p>
<p>The implementation calls &quot;syswrite&quot; in a loop, restarting if &quot;syswrite&quot; returns &quot;undef&quot; with $! set to &quot;EINTR&quot;. If &quot;syswrite&quot; does not output all the requested octets, &quot;write_record&quot; continues to call &quot;syswrite&quot; until all the octets have been written or an error occurs.</p> <h3>write_stream</h3>
<p>Attempts to write a &quot;FCGI_Record&quot; stream to file handle $fh.</p>
<p><i>Usage</i></p>

<pre>    $result = write_stream($fh, $type, $request_id, $content);
    $result = write_stream($fh, $type, $request_id, $content, $terminate);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$fh</dt> 
<dd>The file handle to write to. Must be a file handle with a file descriptor. File handle mode should be set to binary.</dd> 
<dt>$type</dt> 
<dd>An unsigned 8-bit integer.</dd> 
<dt>$request_id</dt> 
<dd>An unsigned 16-bit integer.</dd> 
<dt>$content</dt> 
<dd>A string of octets containing the stream content.</dd> 
<dt>$terminate (optional)</dt> 
<dd>A boolean indicating whether or not the stream should be terminated. Defaults to false.</dd>
</dl>
<p><i>Returns</i></p>
<dl> 
<dt>$result</dt> 
<dd>Upon successful completion, the number of octets actually written. Otherwise, &quot;undef&quot; and $! contains the error from the &quot;syswrite&quot; call.</dd>
</dl>
<p><i>Implementation</i></p>
<p>The implementation calls &quot;syswrite&quot; in a loop, restarting if &quot;syswrite&quot; returns &quot;undef&quot; with $! set to &quot;EINTR&quot;. If &quot;syswrite&quot; does not output all the requested octets, &quot;write_stream&quot; continues to call &quot;syswrite&quot; until all the octets have been written or an error occurs.</p> <h3>can_read</h3>
<p>Determines whether or not the given file handle $fh is ready for reading within the given timeout $timeout.</p>
<p><i>Usage</i></p>

<pre>    $result = can_read($fh, $timeout);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$fh</dt> 
<dd>The file handle to test for readiness. Must be a file handle with a file descriptor.</dd> 
<dt>$timeout</dt> 
<dd>Maximum interval to wait. Can be set to either a non-negative numeric value or &quot;undef&quot; for infinite wait.</dd>
</dl>
<p><i>Returns</i></p>
<p>Upon successful completion, 0 or 1. Otherwise, &quot;undef&quot; and $! contains the &quot;select&quot; error.</p>
<p><i>Implementation</i></p>
<p>The implementation calls &quot;select&quot; in a loop, restarting if &quot;select&quot; returns &quot;-1&quot; with $! set to &quot;EINTR&quot; and $timeout has not elapsed.</p> <h3>can_write</h3>
<p>Determines whether or not the given file handle $fh is ready for writing within the given timeout $timeout.</p>
<p><i>Usage</i></p>

<pre>    $result = can_write($fh, $timeout);
</pre>
<p><i>Arguments</i></p>
<dl> 
<dt>$fh</dt> 
<dd>The file handle to test for readiness. Must be a file handle with a file descriptor.</dd> 
<dt>$timeout</dt> 
<dd>Maximum interval to wait. Can be set to either a non-negative numeric value or &quot;undef&quot; for infinite wait.</dd>
</dl>
<p><i>Returns</i></p>
<p>Upon successful completion, 0 or 1. Otherwise, &quot;undef&quot; and $! contains the &quot;select&quot; error.</p>
<p><i>Implementation</i></p>
<p>The implementation calls &quot;select&quot; in a loop, restarting if &quot;select&quot; returns &quot;-1&quot; with $! set to &quot;EINTR&quot; and $timeout has not elapsed.</p> <h2>EXPORTS</h2>
<p>None by default. All functions can be exported using the &quot;:all&quot; tag or individually.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>(F)</b> Usage: %s</dt> 
<dd>Subroutine called with wrong number of arguments.</dd> 
<dt><b>(W Net::FastCGI::IO)</b> FastCGI: Could not read %s</dt> 
 
<dt><b>(W Net::FastCGI::IO)</b> FastCGI: Could not write %s</dt> 

</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>FastCGI Specification Version 1.0</dt> 
<dd>&lt;http://www.fastcgi.com/devkit/doc/fcgi-spec.html&gt;</dd> 
<dt>The Common Gateway Interface (CGI) Version 1.1</dt> 
<dd>&lt;http://tools.ietf.org/html/rfc3875&gt;</dd> 
<dt>Net::FastCGI::Constant</dt> 
 
<dt>Net::FastCGI::Protocol</dt> 

</dl> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2010 by Christian Hansen.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
