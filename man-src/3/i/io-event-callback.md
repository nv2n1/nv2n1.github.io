---
title: "IO::Event::Callback(3)"
name: "io-event-callback"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-event-callback/"
description: "IO::Event::Callback is a wrapper around IO::Event."
---

<pre> IO::Event::Callback - A closure based API for IO::Event
</pre> <h2>SYNOPSIS</h2>
<pre><code> use IO::Event::Callback;
 IO::Event::Callback-&gt;new($filehanle, %callbacks);
 use IO::Event::INET::Callback;
 IO::Event::INET::Callback-&gt;new(%socket_info, %callbacks);
 use IO::Event::UNIX::Callback;
 IO::Event::UNIX::Callback-&gt;new(%socket_info, %callbacks);</code></pre><h2>DESCRIPTION</h2>
<p>IO::Event::Callback is a wrapper around IO::Event. It provides an alternative interface to using IO::Event.</p>
<p>Instead of defining a class with methods like &quot;ie_input&quot;, you provide the callbacks as code references when you create the object.</p>
<p>The keys for the callbacks are the same as the callbacks for IO::Event with the &quot;ie_&quot; prefix removed.</p> <h2>EXAMPLE</h2>
<pre> use IO::Event::Callback;
 my $remote = IO::Event::Callback::INET-&gt;new(
        peeraddr        =&gt; '10.20.10.3',
        peerport        =&gt; '23',
        input           =&gt; sub { 
                # handle input
        },
        werror          =&gt; sub {
                # handdle error
        },
        eof             =&gt; sub {
                # handle end-of-file
        },
 );
</pre> <h2>SEE ALSO</h2>
<p>See the source for RPC::ToWorker for an exmaple use of IO::Event::Callback.</p>
