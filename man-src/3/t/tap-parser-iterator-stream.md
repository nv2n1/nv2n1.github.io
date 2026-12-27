---
title: "TAP::Parser::Iterator::Stream(3)"
name: "tap-parser-iterator-stream"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-iterator-stream/"
description: "TAP::Parser::Iterator::Stream – Iterator for filehandle-based TAP sources"
---

<p>TAP::Parser::Iterator::Stream – Iterator for filehandle-based TAP sources</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code>  use TAP::Parser::Iterator::Stream;
  open( TEST, 'test.tap' );
  my $it   = TAP::Parser::Iterator::Stream-&gt;new(\*TEST);
  my $line = $it-&gt;next;</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple iterator wrapper for reading from filehandles, used by TAP::Parser. Unless you're writing a plugin or subclassing, you probably won't need to use this module directly.</p> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p>
<p>Create an iterator. Expects one argument containing a filehandle.</p> <h3>Instance Methods</h3>
<p><i>&quot;next&quot;</i><i></i></p>
<p>Iterate through it, of course.</p>
<p><i>&quot;next_raw&quot;</i><i></i></p>
<p>Iterate raw input without applying any fixes for quirky input syntax.</p>
<p><i>&quot;wait&quot;</i><i></i></p>
<p>Get the wait status for this iterator. Always returns zero.</p>
<p><i>&quot;exit&quot;</i><i></i></p>
<p>Get the exit status for this iterator. Always returns zero.</p> <h2>ATTRIBUTION</h2>
<p>Originally ripped off from Test::Harness.</p> <h2>SEE ALSO</h2>
<p>TAP::Object, TAP::Parser, TAP::Parser::Iterator,</p>
