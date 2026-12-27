---
title: "TAP::Parser::SourceHandler::RawTAP(3)"
name: "tap-parser-sourcehandler-rawtap"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-sourcehandler-rawtap/"
description: "TAP::Parser::SourceHandler::RawTAP – Stream output from raw TAP in a scalar/array ref."
---

<p>TAP::Parser::SourceHandler::RawTAP – Stream output from raw TAP in a scalar/array ref.</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code>  use TAP::Parser::Source;
  use TAP::Parser::SourceHandler::RawTAP;
  my $source = TAP::Parser::Source-&gt;new-&gt;raw( \"1..1\nok 1\n" );
  $source-&gt;assemble_meta;
  my $class = 'TAP::Parser::SourceHandler::RawTAP';
  my $vote  = $class-&gt;can_handle( $source );
  my $iter  = $class-&gt;make_iterator( $source );</code></pre><h2>DESCRIPTION</h2>
<p>This is a <i>raw TAP output</i> TAP::Parser::SourceHandler - it has 2 jobs:</p>
<p>1. Figure out if the TAP::Parser::Source it's given is raw TAP output (&quot;can_handle&quot;).</p>
<p>2. Creates an iterator for raw TAP output (&quot;make_iterator&quot;).</p>
<p>Unless you're writing a plugin or subclassing TAP::Parser, you probably won't need to use this module directly.</p> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;can_handle&quot;</i><i></i></p>

<pre>  my $vote = $class-&gt;can_handle( $source );
</pre>
<p>Only votes if $source is an array, or a scalar with newlines. Casts the following votes:</p>

<pre>  0.9  if it's a scalar with '..' in it
  0.7  if it's a scalar with 'ok' in it
  0.3  if it's just a scalar with newlines
  0.5  if it's an array
</pre>
<p><i>&quot;make_iterator&quot;</i><i></i></p>

<pre>  my $iterator = $class-&gt;make_iterator( $source );
</pre>
<p>Returns a new TAP::Parser::Iterator::Array for the source. &quot;$source-&gt;raw&quot; must be an array ref, or a scalar ref.</p>
<p>&quot;croak&quot;s on error.</p> <h2>SUBCLASSING</h2>
<p>Please see &quot;SUBCLASSING&quot; in TAP::Parser for a subclassing overview.</p> <h2>SEE ALSO</h2>
<p>TAP::Object, TAP::Parser, TAP::Parser::IteratorFactory, TAP::Parser::SourceHandler, TAP::Parser::SourceHandler::Executable, TAP::Parser::SourceHandler::Perl, TAP::Parser::SourceHandler::File, TAP::Parser::SourceHandler::Handle</p>
