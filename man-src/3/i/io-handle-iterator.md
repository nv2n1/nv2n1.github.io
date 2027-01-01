---
title: "IO::Handle::Iterator(3)"
name: "io-handle-iterator"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-handle-iterator/"
description: "IO::Handle::Iterator – Iterator based read handle"
---

<p>IO::Handle::Iterator – Iterator based read handle</p> <h2>SYNOPSIS</h2>
<pre><code>    IO::Handle::Iterator-&gt;new(sub {
        return $next_line; # or undef on eof
    });</code></pre><h2>DESCRIPTION</h2>
<p>This class lets you define a read handle with a few fallback methods (like &quot;read&quot;) using a single callback that behaves like &quot;getline&quot;.</p>
<p>This is similar but much simpler than:</p>

<pre>    IO::Handle::Prototype::Fallback-&gt;new(
        __read =&gt; sub { ... },
    );
</pre>
<p>The reason being that the IO::Handle::Prototype::Fallback implementation will try its very best to behave correctly (i.e. respect the value of $/), whereas this implementation assumes it's fine to return things that aren't exactly lines from &quot;getline&quot;, so the values are just passed through.</p> <h2>READ BUFFERING</h2>
<p>When a method that requires buffering is invoked the handle is reblessed to a subclass which handles buffering.</p>
<p>Calling &quot;getline&quot; again on this object will return the value of the buffer and return to the normal iterator class.</p>
