---
title: "Feersum::Connection::Handle(3)"
name: "feersum-connection-handle"
section: "3"
letter: "f"
url: "/docs/linux/man/3-feersum-connection-handle/"
description: "Feersum::Connection::Handle – PSGI-style reader/writer objects."
---

<p>Feersum::Connection::Handle – PSGI-style reader/writer objects.</p> <h2>SYNOPSIS</h2>
<p>For read handles:</p><pre><code>    my $buf;
    my $r = delete $env{'psgi.input'};
    $r-&gt;read($buf, 1, 1); # read the second byte of input without moving offset
    $r-&gt;read($buf, $env{CONTENT_LENGTH}); # append the whole input
    $r-&gt;close(); # discards any un-read() data
    # assuming the handle is "open":
    $r-&gt;seek(2,SEEK_CUR); # returns 1, discards skipped bytes
    $r-&gt;seek(-1,SEEK_CUR); # returns 0, can't seek back
    
    # not yet supported, throws exception:
    # $r-&gt;poll_cb(sub { .... });</code></pre><p>For write handles:</p><pre><code>    $w-&gt;write("scalar");
    $w-&gt;write(\"scalar ref");
    $w-&gt;write_array(\@some_stuff);
    $w-&gt;poll_cb(sub {
        # use $_[0] instead of $w to avoid a closure
        $_[0]-&gt;write(\"some data");
        # can close() or unregister the poll_cb in here
        $_[0]-&gt;close();
    });</code></pre><p>For both:</p><pre><code>    $h-&gt;response_guard(guard { response_is_complete() });</code></pre><h2>DESCRIPTION</h2>
<p>See the PSGI spec for more information on how read/write handles are used (The Delayed Response and Streaming Body section has details on the writer).</p> <h2>METHODS</h2> <h3>Reader methods</h3>
<p>The reader is obtained via &quot;$env-&gt;{'psgi.input'}&quot;.</p>
<dl> 
<dt>&quot;$r-&gt;read($buf, $len)&quot;</dt> 
<dd>Read the first $len bytes of the request body into the buffer specified by $buf (similar to how sysread works). <p>The calls to &quot;$r-&gt;read()&quot; will never block. Currently, the entire body is read into memory (or perhaps to a temp file) before the Feersum request handler is even called. This behaviour <b>MAY</b> change. Regardless, Feersum will be doing some buffering so &quot;psgix.input.buffered&quot; is set in the PSGI env hash.</p> </dd> 
<dt>&quot;$r-&gt;seek(...)&quot;</dt> 
<dd>Seeking is partially supported. Feersum discards skipped-over bytes to conserve memory.  <pre>    $r-&gt;seek(0,SEEK_CUR);  # returns 1
    $r-&gt;seek(-1,SEEK_CUR); # returns 0
    $r-&gt;seek(-1,SEEK_SET); # returns 0
    $r-&gt;seek(2,SEEK_CUR); # returns 1, discards skipped bytes
    $r-&gt;seek(42,SEEK_SET); # returns 1 if room, discards skipped bytes
    $r-&gt;seek(-8,SEEK_END); # returns 1 if room, discards skipped bytes
    </pre> </dd> 
<dt>&quot;$r-&gt;close()&quot;</dt> 
<dd>Discards the remainder of the input buffer.</dd> 
<dt>&quot;$r-&gt;poll_cb(sub { .... })&quot;</dt> 
<dd><b>NOT YET SUPPORTED</b>. PSGI only defined poll_cb for the Writer object.</dd>
</dl> <h3>Writer methods.</h3>
<p>The writer is obtained under PSGI by sending a code/headers pair to the &quot;starter&quot; callback. Under Feersum, calls to &quot;$req-&gt;start_streaming&quot; return one.</p>
<dl> 
<dt>&quot;$w-&gt;write(&quot;scalar&quot;)&quot;</dt> 
<dd>Send the scalar as a &quot;T-E: chunked&quot; chunk. <p>The calls to &quot;$w-&gt;write()&quot; will never block and data is buffered until transmitted. This behaviour is indicated by &quot;psgix.output.buffered&quot; in the PSGI env hash (Twiggy supports this too, for example).</p> </dd> 
<dt>&quot;$w-&gt;write(\&quot;scalar ref&quot;)&quot;</dt> 
<dd>Works just like write(&quot;scalar&quot;) above. This extension is indicated by &quot;psgix.body.scalar_refs&quot; in the PSGI env hash.</dd> 
<dt>&quot;$w-&gt;write_array(\@array)&quot;</dt> 
<dd>Pass in an array-ref and it works much like the two write() calls above, except it's way more efficient than calling write() over and over. Undefined elements of the array are ignored.</dd> 
<dt>&quot;$w-&gt;close()&quot;</dt> 
<dd>Close the HTTP response (which triggers the &quot;T-E: chunked&quot; terminating chunk to be sent). This method is implicitly called when the last reference to the writer is dropped.</dd> 
<dt>&quot;$w-&gt;poll_cb(sub { .... })&quot;</dt> 
<dd>Register a callback to be called when the write buffer is empty. Pass in &quot;undef&quot; to unset. The sub can call close(). <p>A reference to the writer is passed in as the first and only argument to the sub. It's recommended that you use $_[0] rather than closing-over on $w to prevent a circular reference.</p> </dd>
</dl> <h3>Common methods.</h3>
<p>Methods in common to both types of handles.</p>
<dl> 
<dt>&quot;$h-&gt;response_guard($guard)&quot;</dt> 
<dd>Register a guard to be triggered when the response is completely sent and the socket is closed. A &quot;guard&quot; in this context is some object that will do something interesting in its DESTROY/DEMOLISH method. For example, Guard. <p>The guard is *not* attached to this handle object; the guard is attached to the response.</p> <p>&quot;psgix.output.guard&quot; is the PSGI-env extension that indicates this method.</p> </dd> 
<dt>&quot;$h-&gt;fileno&quot;</dt> 
<dd>Returns the file descriptor number for this connection.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeremy Stashewsky, &quot;stash@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Jeremy Stashewsky &amp; Socialtext Inc.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.7 or, at your option, any later version of Perl 5 you may have available.</p>
