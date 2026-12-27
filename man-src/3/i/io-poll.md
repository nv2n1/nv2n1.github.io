---
title: "IO::Poll(3)"
name: "io-poll"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-poll/"
description: "IO::Poll – Object interface to system poll call"
---

<p>IO::Poll – Object interface to system poll call</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Poll qw(POLLRDNORM POLLWRNORM POLLIN POLLHUP);
    $poll = IO::Poll-&gt;new();
    $poll-&gt;mask($input_handle =&gt; POLLIN);
    $poll-&gt;mask($output_handle =&gt; POLLOUT);
    $poll-&gt;poll($timeout);
    $ev = $poll-&gt;events($input);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;IO::Poll&quot; is a simple interface to the system level poll routine.</p> <h2>METHODS</h2>
<dl> 
<dt>mask ( IO [, EVENT_MASK ] )</dt> 
<dd>If EVENT_MASK is given, then, if EVENT_MASK is non-zero, IO is added to the list of file descriptors and the next call to poll will check for any event specified in EVENT_MASK. If EVENT_MASK is zero then IO will be removed from the list of file descriptors. <p>If EVENT_MASK is not given then the return value will be the current event mask value for IO.</p> </dd> 
<dt>poll ( [ TIMEOUT ] )</dt> 
<dd>Call the system level poll routine. If TIMEOUT is not specified then the call will block. Returns the number of handles which had events happen, or -1 on error.</dd> 
<dt>events ( IO )</dt> 
<dd>Returns the event mask which represents the events that happened on IO during the last call to &quot;poll&quot;.</dd> 
<dt>remove ( IO )</dt> 
<dd>Remove IO from the list of file descriptors for the next poll.</dd> 
<dt>handles( [ EVENT_MASK ] )</dt> 
<dd>Returns a list of handles. If EVENT_MASK is not given then a list of all handles known will be returned. If EVENT_MASK is given then a list of handles will be returned which had one of the events specified by EVENT_MASK happen during the last call to &quot;poll&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), IO::Handle, IO::Select</p> <h2>AUTHOR</h2>
<p>Graham Barr. Currently maintained by the Perl Porters. Please report all bugs at &lt;https://github.com/Perl/perl5/issues&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-8 Graham Barr &lt;gbarr@pobox.com&gt;. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
