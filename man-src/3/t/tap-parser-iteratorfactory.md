---
title: "TAP::Parser::IteratorFactory(3)"
name: "tap-parser-iteratorfactory"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-iteratorfactory/"
description: "TAP::Parser::IteratorFactory – Figures out which SourceHandler objects to use for a given Source"
---

<p>TAP::Parser::IteratorFactory – Figures out which SourceHandler objects to use for a given Source</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code>  use TAP::Parser::IteratorFactory;
  my $factory = TAP::Parser::IteratorFactory-&gt;new({ %config });
  my $iterator  = $factory-&gt;make_iterator( $filename );</code></pre><h2>DESCRIPTION</h2>
<p>This is a factory class that takes a TAP::Parser::Source and runs it through all the registered TAP::Parser::SourceHandlers to see which one should handle the source.</p>
<p>If you're a plugin author, you'll be interested in how to &quot;register_handler&quot;s, how &quot;detect_source&quot; works.</p> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p>
<p>Creates a new factory class:</p>

<pre>  my $sf = TAP::Parser::IteratorFactory-&gt;new( $config );
</pre>
<p>$config is optional. If given, sets &quot;config&quot; and calls &quot;load_handlers&quot;.</p>
<p><i>&quot;register_handler&quot;</i><i></i></p>
<p>Registers a new TAP::Parser::SourceHandler with this factory.</p>

<pre>  __PACKAGE__-&gt;register_handler( $handler_class );
</pre>
<p><i>&quot;handlers&quot;</i><i></i></p>
<p>List of handlers that have been registered.</p> <h3>Instance Methods</h3>
<p><i>&quot;config&quot;</i><i></i></p>

<pre> my $cfg = $sf-&gt;config;
 $sf-&gt;config({ Perl =&gt; { %config } });
</pre>
<p>Chaining getter/setter for the configuration of the available source handlers. This is a hashref keyed on handler class whose values contain config to be passed onto the handlers during detection &amp; creation. Class names may be fully qualified or abbreviated, eg:</p>

<pre>  # these are equivalent
  $sf-&gt;config({ 'TAP::Parser::SourceHandler::Perl' =&gt; { %config } });
  $sf-&gt;config({ 'Perl' =&gt; { %config } });
</pre>
<p><i>&quot;load_handlers&quot;</i><i></i></p>

<pre> $sf-&gt;load_handlers;
</pre>
<p>Loads the handler classes defined in &quot;config&quot;. For example, given a config:</p>

<pre>  $sf-&gt;config({
    MySourceHandler =&gt; { some =&gt; 'config' },
  });
</pre>
<p>&quot;load_handlers&quot; will attempt to load the &quot;MySourceHandler&quot; class by looking in @INC for it in this order:</p>

<pre>  TAP::Parser::SourceHandler::MySourceHandler
  MySourceHandler
</pre>
<p>&quot;croak&quot;s on error.</p>
<p><i>&quot;make_iterator&quot;</i><i></i></p>

<pre>  my $iterator = $src_factory-&gt;make_iterator( $source );
</pre>
<p>Given a TAP::Parser::Source, finds the most suitable TAP::Parser::SourceHandler to use to create a TAP::Parser::Iterator (see &quot;detect_source&quot;). Dies on error.</p>
<p><i>&quot;detect_source&quot;</i><i></i></p>
<p>Given a TAP::Parser::Source, detects what kind of source it is and returns <i>one</i> TAP::Parser::SourceHandler (the most confident one). Dies on error.</p>
<p>The detection algorithm works something like this:</p>

<pre>  for (@registered_handlers) {
    # ask them how confident they are about handling this source
    $confidence{$handler} = $handler-&gt;can_handle( $source )
  }
  # choose the most confident handler
</pre>
<p>Ties are handled by choosing the first handler.</p> <h2>SUBCLASSING</h2>
<p>Please see &quot;SUBCLASSING&quot; in TAP::Parser for a subclassing overview.</p> <h3>Example</h3>
<p>If we've done things right, you'll probably want to write a new source, rather than sub-classing this (see TAP::Parser::SourceHandler for that).</p>
<p>But in case you find the need to...</p>

<pre>  package MyIteratorFactory;
  use strict;
  use base 'TAP::Parser::IteratorFactory';
  # override source detection algorithm
  sub detect_source {
    my ($self, $raw_source_ref, $meta) = @_;
    # do detective work, using $meta and whatever else...
  }
  1;
</pre> <h2>AUTHORS</h2>
<p>Steve Purkis</p> <h2>ATTRIBUTION</h2>
<p>Originally ripped off from Test::Harness.</p>
<p>Moved out of TAP::Parser &amp; converted to a factory class to support extensible TAP source detective work by Steve Purkis.</p> <h2>SEE ALSO</h2>
<p>TAP::Object, TAP::Parser, TAP::Parser::SourceHandler, TAP::Parser::SourceHandler::File, TAP::Parser::SourceHandler::Perl, TAP::Parser::SourceHandler::RawTAP, TAP::Parser::SourceHandler::Handle, TAP::Parser::SourceHandler::Executable</p>
