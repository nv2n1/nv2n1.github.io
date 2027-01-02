---
title: "FCGI::Async(3)"
name: "fcgi-async"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcgi-async/"
description: "\"FCGI::Async\" – use FastCGI with IO::Async"
---

<p>&quot;FCGI::Async&quot; – use FastCGI with IO::Async</p> <h2>SYNOPSIS</h2>
<pre><code> use FCGI::Async;
 use IO::Async::Loop;
 my $loop = IO::Async::Loop-&gt;new();
 my $fcgi = FCGI::Async-&gt;new(
    loop =&gt; $loop
    service =&gt; 1234,
    on_request =&gt; sub {
       my ( $fcgi, $req ) = @_;
       # Handle the request here
    }
 );
 $loop-&gt;loop_forever;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of Net::Async::FastCGI provides a slightly different API; where it can take an argument containing the IO::Async::Loop object, rather than be added as &quot;Notifier&quot; object within one. It is provided mostly as a backward-compatibility wrapper for older code using this interface; newer code ought to use the &quot;Net::Async::FastCGI&quot; interface directly.</p> <h2>CONSTRUCTOR</h2> <h3>$fcgi = FCGI::Async-&gt;new( %args )</h3>
<p>Returns a new instance of a &quot;FCGI::Async&quot; object.</p>
<p>If either a &quot;handle&quot; or &quot;service&quot; argument are passed to the constructor, then the newly-created object is added to the given &quot;IO::Async::Loop&quot;, then the &quot;listen&quot; method is invoked, passing the entire %args hash to it.</p>
<p>If either of the above arguments are given, then a &quot;IO::Async::Loop&quot; must also be provided:</p>
<dl> 
<dt>loop =&gt; IO::Async::Loop</dt> 
<dd>A reference to the &quot;IO::Async::Loop&quot; which will contain the listening sockets.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
