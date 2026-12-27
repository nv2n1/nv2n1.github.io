---
title: "TAP::Parser::SourceHandler(3)"
name: "tap-parser-sourcehandler"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-sourcehandler/"
description: "TAP::Parser::SourceHandler – Base class for different TAP source handlers"
---

<p>TAP::Parser::SourceHandler – Base class for different TAP source handlers</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code>  # abstract class - don't use directly!
  # see TAP::Parser::IteratorFactory for general usage
  # must be sub-classed for use
  package MySourceHandler;
  use base 'TAP::Parser::SourceHandler';
  sub can_handle    { return $confidence_level }
  sub make_iterator { return $iterator }
  # see example below for more details</code></pre><h2>DESCRIPTION</h2>
<p>This is an abstract base class for TAP::Parser::Source handlers / handlers.</p>
<p>A &quot;TAP::Parser::SourceHandler&quot; does whatever is necessary to produce &amp; capture a stream of TAP from the <i>raw</i> source, and package it up in a TAP::Parser::Iterator for the parser to consume.</p>
<p>&quot;SourceHandlers&quot; must implement the <i>source detection &amp; handling</i> interface used by TAP::Parser::IteratorFactory. At 2 methods, the interface is pretty simple: &quot;can_handle&quot; and &quot;make_source&quot;.</p>
<p>Unless you're writing a new TAP::Parser::SourceHandler, a plugin, or subclassing TAP::Parser, you probably won't need to use this module directly.</p> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;can_handle&quot;</i><i></i></p>
<p><i>Abstract method</i>.</p>

<pre>  my $vote = $class-&gt;can_handle( $source );
</pre>
<p>$source is a TAP::Parser::Source.</p>
<p>Returns a number between 0 &amp; 1 reflecting how confidently the raw source can be handled. For example, 0 means the source cannot handle it, 0.5 means it may be able to, and 1 means it definitely can. See &quot;detect_source&quot; in TAP::Parser::IteratorFactory for details on how this is used.</p>
<p><i>&quot;make_iterator&quot;</i><i></i></p>
<p><i>Abstract method</i>.</p>

<pre>  my $iterator = $class-&gt;make_iterator( $source );
</pre>
<p>$source is a TAP::Parser::Source.</p>
<p>Returns a new TAP::Parser::Iterator object for use by the TAP::Parser. &quot;croak&quot;s on error.</p> <h2>SUBCLASSING</h2>
<p>Please see &quot;SUBCLASSING&quot; in TAP::Parser for a subclassing overview, and any of the subclasses that ship with this module as an example. What follows is a quick overview.</p>
<p>Start by familiarizing yourself with TAP::Parser::Source and TAP::Parser::IteratorFactory. TAP::Parser::SourceHandler::RawTAP is the easiest sub-class to use as an example.</p>
<p>It's important to point out that if you want your subclass to be automatically used by TAP::Parser you'll have to and make sure it gets loaded somehow. If you're using prove you can write an App::Prove plugin. If you're using TAP::Parser or TAP::Harness directly (e.g. through a custom script, ExtUtils::MakeMaker, or Module::Build) you can use the &quot;config&quot; option which will cause &quot;load_sources&quot; in TAP::Parser::IteratorFactory to load your subclass).</p>
<p>Don't forget to register your class with &quot;register_handler&quot; in TAP::Parser::IteratorFactory.</p> <h3>Example</h3>
<pre>  package MySourceHandler;
  use strict;
  use MySourceHandler; # see TAP::Parser::SourceHandler
  use TAP::Parser::IteratorFactory;
  use base 'TAP::Parser::SourceHandler';
  TAP::Parser::IteratorFactory-&gt;register_handler( __PACKAGE__ );
  sub can_handle {
      my ( $class, $src ) = @_;
      my $meta   = $src-&gt;meta;
      my $config = $src-&gt;config_for( $class );
      if ($config-&gt;{accept_all}) {
          return 1.0;
      } elsif (my $file = $meta-&gt;{file}) {
          return 0.0 unless $file-&gt;{exists};
          return 1.0 if $file-&gt;{lc_ext} eq '.tap';
          return 0.9 if $file-&gt;{shebang} &amp;&amp; $file-&gt;{shebang} =~ /^#!.+tap/;
          return 0.5 if $file-&gt;{text};
          return 0.1 if $file-&gt;{binary};
      } elsif ($meta-&gt;{scalar}) {
          return 0.8 if $$raw_source_ref =~ /\d\.\.\d/;
          return 0.6 if $meta-&gt;{has_newlines};
      } elsif ($meta-&gt;{array}) {
          return 0.8 if $meta-&gt;{size} &lt; 5;
          return 0.6 if $raw_source_ref-&gt;[0] =~ /foo/;
          return 0.5;
      } elsif ($meta-&gt;{hash}) {
          return 0.6 if $raw_source_ref-&gt;{foo};
          return 0.2;
      }
      return 0;
  }
  sub make_iterator {
      my ($class, $source) = @_;
      # this is where you manipulate the source and
      # capture the stream of TAP in an iterator
      # either pick a TAP::Parser::Iterator::* or write your own...
      my $iterator = TAP::Parser::Iterator::Array-&gt;new([ 'foo', 'bar' ]);
      return $iterator;
  }
  1;
</pre> <h2>AUTHORS</h2>
<p>TAPx Developers.</p>
<p>Source detection stuff added by Steve Purkis</p> <h2>SEE ALSO</h2>
<p>TAP::Object, TAP::Parser, TAP::Parser::Source, TAP::Parser::Iterator, TAP::Parser::IteratorFactory, TAP::Parser::SourceHandler::Executable, TAP::Parser::SourceHandler::Perl, TAP::Parser::SourceHandler::File, TAP::Parser::SourceHandler::Handle, TAP::Parser::SourceHandler::RawTAP</p>
