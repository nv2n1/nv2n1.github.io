---
title: "TAP::Parser::SourceHandler::Perl(3)"
name: "tap-parser-sourcehandler-perl"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-sourcehandler-perl/"
description: "TAP::Parser::SourceHandler::Perl – Stream TAP from a Perl executable"
---

<p>TAP::Parser::SourceHandler::Perl – Stream TAP from a Perl executable</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code>  use TAP::Parser::Source;
  use TAP::Parser::SourceHandler::Perl;
  my $source = TAP::Parser::Source-&gt;new-&gt;raw( \'script.pl' );
  $source-&gt;assemble_meta;
  my $class = 'TAP::Parser::SourceHandler::Perl';
  my $vote  = $class-&gt;can_handle( $source );
  my $iter  = $class-&gt;make_iterator( $source );</code></pre><h2>DESCRIPTION</h2>
<p>This is a <i>Perl</i> TAP::Parser::SourceHandler - it has 2 jobs:</p>
<p>1. Figure out if the TAP::Parser::Source it's given is actually a Perl script (&quot;can_handle&quot;).</p>
<p>2. Creates an iterator for Perl sources (&quot;make_iterator&quot;).</p>
<p>Unless you're writing a plugin or subclassing TAP::Parser, you probably won't need to use this module directly.</p> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;can_handle&quot;</i><i></i></p>

<pre>  my $vote = $class-&gt;can_handle( $source );
</pre>
<p>Only votes if $source looks like a file. Casts the following votes:</p>

<pre>  0.9  if it has a shebang ala &quot;#!...perl&quot;
  0.3  if it has any shebang
  0.8  if it's a .t file
  0.9  if it's a .pl file
  0.75 if it's in a 't' directory
  0.25 by default (backwards compat)
</pre>
<p><i>&quot;make_iterator&quot;</i><i></i></p>

<pre>  my $iterator = $class-&gt;make_iterator( $source );
</pre>
<p>Constructs &amp; returns a new TAP::Parser::Iterator::Process for the source. Assumes &quot;$source-&gt;raw&quot; contains a reference to the perl script. &quot;croak&quot;s if the file could not be found.</p>
<p>The command to run is built as follows:</p>

<pre>  $perl @switches $perl_script @test_args
</pre>
<p>The perl command to use is determined by &quot;get_perl&quot;. The command generated is guaranteed to preserve:</p>

<pre>  PERL5LIB
  PERL5OPT
  Taint Mode, if set in the script's shebang
</pre>
<p><i>Note:</i> the command generated will <i>not</i> respect any shebang line defined in your Perl script. This is only a problem if you have compiled a custom version of Perl or if you want to use a specific version of Perl for one test and a different version for another, for example:</p>

<pre>  #!/path/to/a/custom_perl --some --args
  #!/usr/local/perl-5.6/bin/perl -w
</pre>
<p>Currently you need to write a plugin to get around this.</p>
<p><i>&quot;get_taint&quot;</i><i></i></p>
<p>Decode any taint switches from a Perl shebang line.</p>

<pre>  # $taint will be 't'
  my $taint = TAP::Parser::SourceHandler::Perl-&gt;get_taint( '#!/usr/bin/perl -t' );
  # $untaint will be undefined
  my $untaint = TAP::Parser::SourceHandler::Perl-&gt;get_taint( '#!/usr/bin/perl' );
</pre>
<p><i>&quot;get_perl&quot;</i><i></i></p>
<p>Gets the version of Perl currently running the test suite.</p> <h2>SUBCLASSING</h2>
<p>Please see &quot;SUBCLASSING&quot; in TAP::Parser for a subclassing overview.</p> <h3>Example</h3>
<pre>  package MyPerlSourceHandler;
  use strict;
  use TAP::Parser::SourceHandler::Perl;
  use base 'TAP::Parser::SourceHandler::Perl';
  # use the version of perl from the shebang line in the test file
  sub get_perl {
      my $self = shift;
      if (my $shebang = $self-&gt;shebang( $self-&gt;{file} )) {
          $shebang =~ /^#!(.*\bperl.*?)(?:(?:\s)|(?:$))/;
          return $1 if $1;
      }
      return $self-&gt;SUPER::get_perl(@_);
  }
</pre> <h2>SEE ALSO</h2>
<p>TAP::Object, TAP::Parser, TAP::Parser::IteratorFactory, TAP::Parser::SourceHandler, TAP::Parser::SourceHandler::Executable, TAP::Parser::SourceHandler::File, TAP::Parser::SourceHandler::Handle, TAP::Parser::SourceHandler::RawTAP</p>
