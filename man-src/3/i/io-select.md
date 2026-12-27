---
title: "IO::Select(3)"
name: "io-select"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-select/"
description: "IO::Select – OO interface to the \"select\" system call"
---

<p>IO::Select – OO interface to the &quot;select&quot; system call</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Select;
    my $s = IO::Select-&gt;new();
    $s-&gt;add(\*STDIN);
    $s-&gt;add($some_handle);
    my @ready1 = $s-&gt;can_read($timeout);
    my @ready2 = IO::Select-&gt;new(@handles)-&gt;can_read(0);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;IO::Select&quot; package implements an object approach to the system &quot;select&quot; function call. It allows the user to see what IO handles, see IO::Handle, are ready for reading, writing or have an exception pending.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( [ HANDLES ] )</dt> 
<dd>The constructor creates a new object and optionally initialises it with a set of handles.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>add ( HANDLES )</dt> 
<dd>Add the list of handles to the &quot;IO::Select&quot; object. It is these values that will be returned when an event occurs. &quot;IO::Select&quot; keeps these values in a cache which is indexed by the &quot;fileno&quot; of the handle, so if more than one handle with the same &quot;fileno&quot; is specified then only the last one is cached. <p>Each handle can be an &quot;IO::Handle&quot; object, an integer or an array reference where the first element is an &quot;IO::Handle&quot; or an integer.</p> </dd> 
<dt>remove ( HANDLES )</dt> 
<dd>Remove all the given handles from the object. This method also works by the &quot;fileno&quot; of the handles. So the exact handles that were added need not be passed, just handles that have an equivalent &quot;fileno&quot;</dd> 
<dt>exists ( HANDLE )</dt> 
<dd>Returns a true value (actually the handle itself) if it is present. Returns undef otherwise.</dd> 
<dt>handles</dt> 
<dd>Return an array of all registered handles.</dd> 
<dt>can_read ( [ TIMEOUT ] )</dt> 
<dd>Return an array of handles that are ready for reading. &quot;TIMEOUT&quot; is the maximum amount of time to wait before returning an empty list (with $! unchanged), in seconds, possibly fractional. If &quot;TIMEOUT&quot; is not given and any handles are registered then the call will block indefinitely. Upon error, an empty list is returned, with $! set to indicate the error. To distinguish between timeout and error, set $! to zero before calling this method, and check it after an empty list is returned.</dd> 
<dt>can_write ( [ TIMEOUT ] )</dt> 
<dd>Same as &quot;can_read&quot; except check for handles that can be written to.</dd> 
<dt>has_exception ( [ TIMEOUT ] )</dt> 
<dd>Same as &quot;can_read&quot; except check for handles that have an exception condition, for example pending out-of-band data.</dd> 
<dt>count ()</dt> 
<dd>Returns the number of handles that the object will check for when one of the &quot;can_&quot; methods is called or the object is passed to the &quot;select&quot; static method.</dd> 
<dt><b>bits()</b></dt> 
<dd>Return the bit string suitable as argument to the core <b>select()</b> call.</dd> 
<dt>select ( READ, WRITE, EXCEPTION [, TIMEOUT ] )</dt> 
<dd>&quot;select&quot; is a static method, that is you call it with the package name like &quot;new&quot;. &quot;READ&quot;, &quot;WRITE&quot; and &quot;EXCEPTION&quot; are either &quot;undef&quot; or &quot;IO::Select&quot; objects. &quot;TIMEOUT&quot; is optional and has the same effect as for the core select call. <p>If at least one handle is ready for the specified kind of operation, the result will be an array of 3 elements, each a reference to an array which will hold the handles that are ready for reading, writing and have exceptions respectively. Upon timeout, an empty list is returned, with $! unchanged. Upon error, an empty list is returned, with $! set to indicate the error. To distinguish between timeout and error, set $! to zero before calling this method, and check it after an empty list is returned.</p> </dd>
</dl> <h2>EXAMPLE</h2>
<p>Here is a short example which shows how &quot;IO::Select&quot; could be used to write a server which communicates with several sockets while also listening for more connections on a listen socket</p>

<pre>    use IO::Select;
    use IO::Socket;
    my $lsn = IO::Socket::INET-&gt;new(Listen =&gt; 1, LocalPort =&gt; 8080);
    my $sel = IO::Select-&gt;new( $lsn );
    while(my @ready = $sel-&gt;can_read) {
        foreach my $fh (@ready) {
            if($fh == $lsn) {
                # Create a new socket
                my $new = $lsn-&gt;accept;
                $sel-&gt;add($new);
            }
            else {
                # Process socket
                # Maybe we have finished with the socket
                $sel-&gt;remove($fh);
                $fh-&gt;close;
            }
        }
    }
</pre> <h2>AUTHOR</h2>
<p>Graham Barr. Currently maintained by the Perl Porters. Please report all bugs at &lt;https://github.com/Perl/perl5/issues&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-8 Graham Barr &lt;gbarr@pobox.com&gt;. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
