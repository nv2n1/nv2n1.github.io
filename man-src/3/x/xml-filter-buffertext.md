---
title: "XML::Filter::BufferText(3)"
name: "xml-filter-buffertext"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-filter-buffertext/"
description: "XML::Filter::BufferText – Filter to put all characters() in one event"
---

<p>XML::Filter::BufferText – Filter to put all characters() in one event</p> <h2>SYNOPSIS</h2>
<pre><code>  my $h = SomeHandler-&gt;new;
  my $f = XML::Filter::BufferText-&gt;new( Handler =&gt; $h );
  my $p = SomeParser-&gt;new( Handler =&gt; $f );
  $p-&gt;parse;</code></pre><h2>DESCRIPTION</h2>
<p>This is a very simple filter. One common cause of grief (and programmer error) is that XML parsers aren't required to provide character events in one chunk. They can, but are not forced to, and most don't. This filter does the trivial but oft-repeated task of putting all characters into a single event.</p>
<p>Note that this won't help you cases such as:</p>

<pre>  &lt;foo&gt; blah &lt;!-- comment --&gt; phubar &lt;/foo&gt;
</pre>
<p>In the above case, given the interleaving comment, there will be two &quot;character()&quot; events. This may be worked around in the future if there is demand for it.</p>
<p>An interesting way to use this filter, instead of telling users to use it, is to return it from your handler's constructor, already configured and all. That'll make the buffering totally transparent to them (&quot;XML::SAX::Writer&quot; does that).</p> <h2>AUTHOR</h2>
<p>Robin Berjon, robin@knowscape.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-2002 Robin Berjon. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>XML::SAX::*, XML::Generator::*, XML::Handler::*, XML::Filter::*</p>
