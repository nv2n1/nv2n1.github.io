---
title: "TAP::Parser::SourceHandler::Executable(3)"
name: "tap-parser-sourcehandler-executable"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-sourcehandler-executable/"
description: "TAP::Parser::SourceHandler::Executable – Stream output from an executable TAP source"
---

<p>TAP::Parser::SourceHandler::Executable – Stream output from an executable TAP source</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code>  use TAP::Parser::Source;
  use TAP::Parser::SourceHandler::Executable;
  my $source = TAP::Parser::Source-&gt;new-&gt;raw(['/usr/bin/ruby', 'mytest.rb']);
  $source-&gt;assemble_meta;
  my $class = 'TAP::Parser::SourceHandler::Executable';
  my $vote  = $class-&gt;can_handle( $source );
  my $iter  = $class-&gt;make_iterator( $source );</code></pre><h2>DESCRIPTION</h2>
<p>This is an <i>executable</i> TAP::Parser::SourceHandler - it has 2 jobs:</p>
<p>1. Figure out if the TAP::Parser::Source it's given is an executable <br/> command (&quot;can_handle&quot;).</p>
<p>2. Creates an iterator for executable commands (&quot;make_iterator&quot;).</p>
<p>Unless you're writing a plugin or subclassing TAP::Parser, you probably won't need to use this module directly.</p> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;can_handle&quot;</i><i></i></p>

<pre>  my $vote = $class-&gt;can_handle( $source );
</pre>
<p>Only votes if $source looks like an executable file. Casts the following votes:</p>

<pre>  0.9  if it's a hash with an 'exec' key
  0.8  if it's a .bat file
  0.75 if it's got an execute bit set
</pre>
<p><i>&quot;make_iterator&quot;</i><i></i></p>

<pre>  my $iterator = $class-&gt;make_iterator( $source );
</pre>
<p>Returns a new TAP::Parser::Iterator::Process for the source. &quot;$source-&gt;raw&quot; must be in one of the following forms:</p>

<pre>  { exec =&gt; [ @exec ] }
  [ @exec ]
  $file
</pre>
<p>&quot;croak&quot;s on error.</p>
<p><i>&quot;iterator_class&quot;</i><i></i></p>
<p>The class of iterator to use, override if you're sub-classing. Defaults to TAP::Parser::Iterator::Process.</p> <h2>SUBCLASSING</h2>
<p>Please see &quot;SUBCLASSING&quot; in TAP::Parser for a subclassing overview.</p> <h3>Example</h3>
<pre>  package MyRubySourceHandler;
  use strict;
  use Carp qw( croak );
  use TAP::Parser::SourceHandler::Executable;
  use base 'TAP::Parser::SourceHandler::Executable';
  # expect $handler-&gt;(['mytest.rb', 'cmdline', 'args']);
  sub make_iterator {
    my ($self, $source) = @_;
    my @test_args = @{ $source-&gt;test_args };
    my $rb_file   = $test_args[0];
    croak(&quot;error: Ruby file '$rb_file' not found!&quot;) unless (-f $rb_file);
    return $self-&gt;SUPER::raw_source(['/usr/bin/ruby', @test_args]);
  }
</pre> <h2>SEE ALSO</h2>
<p>TAP::Object, TAP::Parser, TAP::Parser::IteratorFactory, TAP::Parser::SourceHandler, TAP::Parser::SourceHandler::Perl, TAP::Parser::SourceHandler::File, TAP::Parser::SourceHandler::Handle, TAP::Parser::SourceHandler::RawTAP</p>
