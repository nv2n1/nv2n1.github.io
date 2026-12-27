---
title: "TAP::Parser::SourceHandler::Handle(3)"
name: "tap-parser-sourcehandler-handle"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-sourcehandler-handle/"
description: "TAP::Parser::SourceHandler::Handle – Stream TAP from an IO::Handle or a GLOB."
---

<p>TAP::Parser::SourceHandler::Handle – Stream TAP from an IO::Handle or a GLOB.</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code>  use TAP::Parser::Source;
  use TAP::Parser::SourceHandler::Executable;
  my $source = TAP::Parser::Source-&gt;new-&gt;raw( \*TAP_FILE );
  $source-&gt;assemble_meta;
  my $class = 'TAP::Parser::SourceHandler::Handle';
  my $vote  = $class-&gt;can_handle( $source );
  my $iter  = $class-&gt;make_iterator( $source );</code></pre><h2>DESCRIPTION</h2>
<p>This is a <i>raw TAP stored in an IO Handle</i> TAP::Parser::SourceHandler class. It has 2 jobs:</p>
<p>1. Figure out if the TAP::Parser::Source it's given is an IO::Handle or GLOB containing raw TAP output (&quot;can_handle&quot;).</p>
<p>2. Creates an iterator for IO::Handle's &amp; globs (&quot;make_iterator&quot;).</p>
<p>Unless you're writing a plugin or subclassing TAP::Parser, you probably won't need to use this module directly.</p> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;can_handle&quot;</i><i></i></p>

<pre>  my $vote = $class-&gt;can_handle( $source );
</pre>
<p>Casts the following votes:</p>

<pre>  0.9 if $source is an IO::Handle
  0.8 if $source is a glob
</pre>
<p><i>&quot;make_iterator&quot;</i><i></i></p>

<pre>  my $iterator = $class-&gt;make_iterator( $source );
</pre>
<p>Returns a new TAP::Parser::Iterator::Stream for the source.</p>
<p><i>&quot;iterator_class&quot;</i><i></i></p>
<p>The class of iterator to use, override if you're sub-classing. Defaults to TAP::Parser::Iterator::Stream.</p> <h2>SUBCLASSING</h2>
<p>Please see &quot;SUBCLASSING&quot; in TAP::Parser for a subclassing overview.</p> <h2>SEE ALSO</h2>
<p>TAP::Object, TAP::Parser, TAP::Parser::Iterator, TAP::Parser::Iterator::Stream, TAP::Parser::IteratorFactory, TAP::Parser::SourceHandler, TAP::Parser::SourceHandler::Executable, TAP::Parser::SourceHandler::Perl, TAP::Parser::SourceHandler::File, TAP::Parser::SourceHandler::RawTAP</p>
