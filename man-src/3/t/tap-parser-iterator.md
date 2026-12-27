---
title: "TAP::Parser::Iterator(3)"
name: "tap-parser-iterator"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-iterator/"
description: "TAP::Parser::Iterator – Base class for TAP source iterators"
---

<p>TAP::Parser::Iterator – Base class for TAP source iterators</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code>  # to subclass:
  use TAP::Parser::Iterator ();
  use base 'TAP::Parser::Iterator';
  sub _initialize {
    # see TAP::Object...
  }
  sub next_raw { ... }
  sub wait     { ... }
  sub exit     { ... }</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple iterator base class that defines TAP::Parser's iterator API. Iterators are typically created from TAP::Parser::SourceHandlers.</p> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p>
<p>Create an iterator. Provided by TAP::Object.</p> <h3>Instance Methods</h3>
<p><i>&quot;next&quot;</i><i></i></p>

<pre> while ( my $item = $iter-&gt;next ) { ... }
</pre>
<p>Iterate through it, of course.</p>
<p><i>&quot;next_raw&quot;</i><i></i></p>
<p><b>Note:</b> this method is abstract and should be overridden.</p>

<pre> while ( my $item = $iter-&gt;next_raw ) { ... }
</pre>
<p>Iterate raw input without applying any fixes for quirky input syntax.</p>
<p><i>&quot;handle_unicode&quot;</i><i></i></p>
<p>If necessary switch the input stream to handle unicode. This only has any effect for I/O handle based streams.</p>
<p>The default implementation does nothing.</p>
<p><i>&quot;get_select_handles&quot;</i><i></i></p>
<p>Return a list of filehandles that may be used upstream in a <b>select()</b> call to signal that this Iterator is ready. Iterators that are not handle-based should return an empty list.</p>
<p>The default implementation does nothing.</p>
<p><i>&quot;wait&quot;</i><i></i></p>
<p><b>Note:</b> this method is abstract and should be overridden.</p>

<pre> my $wait_status = $iter-&gt;wait;
</pre>
<p>Return the &quot;wait&quot; status for this iterator.</p>
<p><i>&quot;exit&quot;</i><i></i></p>
<p><b>Note:</b> this method is abstract and should be overridden.</p>

<pre> my $wait_status = $iter-&gt;exit;
</pre>
<p>Return the &quot;exit&quot; status for this iterator.</p> <h2>SUBCLASSING</h2>
<p>Please see &quot;SUBCLASSING&quot; in TAP::Parser for a subclassing overview.</p>
<p>You must override the abstract methods as noted above.</p> <h3>Example</h3>
<p>TAP::Parser::Iterator::Array is probably the easiest example to follow. There's not much point repeating it here.</p> <h2>SEE ALSO</h2>
<p>TAP::Object, TAP::Parser, TAP::Parser::Iterator::Array, TAP::Parser::Iterator::Stream, TAP::Parser::Iterator::Process,</p>
