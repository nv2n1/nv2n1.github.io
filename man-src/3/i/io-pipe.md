---
title: "IO::Pipe(3)"
name: "io-pipe"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-pipe/"
description: "IO::Pipe – supply object methods for pipes"
---

<p>IO::Pipe – supply object methods for pipes</p> <h2>SYNOPSIS</h2>
<pre><code>        use IO::Pipe;
        $pipe = IO::Pipe-&gt;new();
        if($pid = fork()) { # Parent
            $pipe-&gt;reader();
            while(&lt;$pipe&gt;) {
                ...
            }
        }
        elsif(defined $pid) { # Child
            $pipe-&gt;writer();
            print $pipe ...
        }
        or
        $pipe = IO::Pipe-&gt;new();
        $pipe-&gt;reader(qw(ls -l));
        while(&lt;$pipe&gt;) {
            ...
        }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;IO::Pipe&quot; provides an interface to creating pipes between processes.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( [READER, WRITER] )</dt> 
<dd>Creates an &quot;IO::Pipe&quot;, which is a reference to a newly created symbol (see the Symbol package). &quot;IO::Pipe::new&quot; optionally takes two arguments, which should be objects blessed into &quot;IO::Handle&quot;, or a subclass thereof. These two objects will be used for the system call to &quot;pipe&quot;. If no arguments are given then method &quot;handles&quot; is called on the new &quot;IO::Pipe&quot; object. <p>These two handles are held in the array part of the GLOB until either &quot;reader&quot; or &quot;writer&quot; is called.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>reader ([ARGS])</dt> 
<dd>The object is re-blessed into a sub-class of &quot;IO::Handle&quot;, and becomes a handle at the reading end of the pipe. If &quot;ARGS&quot; are given then &quot;fork&quot; is called and &quot;ARGS&quot; are passed to exec.</dd> 
<dt>writer ([ARGS])</dt> 
<dd>The object is re-blessed into a sub-class of &quot;IO::Handle&quot;, and becomes a handle at the writing end of the pipe. If &quot;ARGS&quot; are given then &quot;fork&quot; is called and &quot;ARGS&quot; are passed to exec.</dd> 
<dt>handles ()</dt> 
<dd>This method is called during construction by &quot;IO::Pipe::new&quot; on the newly created &quot;IO::Pipe&quot; object. It returns an array of two objects blessed into &quot;IO::Pipe::End&quot;, or a subclass thereof.</dd>
</dl> <h2>SEE ALSO</h2>
<p>IO::Handle</p> <h2>AUTHOR</h2>
<p>Graham Barr. Currently maintained by the Perl Porters. Please report all bugs at &lt;https://github.com/Perl/perl5/issues&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1996-8 Graham Barr &lt;gbarr@pobox.com&gt;. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
