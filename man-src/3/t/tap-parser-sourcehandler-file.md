---
title: "TAP::Parser::SourceHandler::File(3)"
name: "tap-parser-sourcehandler-file"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-sourcehandler-file/"
description: "TAP::Parser::SourceHandler::File – Stream TAP from a text file."
---

<p>TAP::Parser::SourceHandler::File – Stream TAP from a text file.</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code>  use TAP::Parser::Source;
  use TAP::Parser::SourceHandler::File;
  my $source = TAP::Parser::Source-&gt;new-&gt;raw( \'file.tap' );
  $source-&gt;assemble_meta;
  my $class = 'TAP::Parser::SourceHandler::File';
  my $vote  = $class-&gt;can_handle( $source );
  my $iter  = $class-&gt;make_iterator( $source );</code></pre><h2>DESCRIPTION</h2>
<p>This is a <i>raw TAP stored in a file</i> TAP::Parser::SourceHandler - it has 2 jobs:</p>
<p>1. Figure out if the <i>raw</i> source it's given is a file containing raw TAP output. See TAP::Parser::IteratorFactory for more details.</p>
<p>2. Takes raw TAP from the text file given, and converts into an iterator.</p>
<p>Unless you're writing a plugin or subclassing TAP::Parser, you probably won't need to use this module directly.</p> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;can_handle&quot;</i><i></i></p>

<pre>  my $vote = $class-&gt;can_handle( $source );
</pre>
<p>Only votes if $source looks like a regular file. Casts the following votes:</p>

<pre>  0.9 if it's a .tap file
  0.9 if it has an extension matching any given in user config.
</pre>
<p><i>&quot;make_iterator&quot;</i><i></i></p>

<pre>  my $iterator = $class-&gt;make_iterator( $source );
</pre>
<p>Returns a new TAP::Parser::Iterator::Stream for the source. &quot;croak&quot;s on error.</p>
<p><i>&quot;iterator_class&quot;</i><i></i></p>
<p>The class of iterator to use, override if you're sub-classing. Defaults to TAP::Parser::Iterator::Stream.</p> <h2>CONFIGURATION</h2>
<pre>  {
   extensions =&gt; [ @case_insensitive_exts_to_match ]
  }
</pre> <h2>SUBCLASSING</h2>
<p>Please see &quot;SUBCLASSING&quot; in TAP::Parser for a subclassing overview.</p> <h2>SEE ALSO</h2>
<p>TAP::Object, TAP::Parser, TAP::Parser::SourceHandler, TAP::Parser::SourceHandler::Executable, TAP::Parser::SourceHandler::Perl, TAP::Parser::SourceHandler::Handle, TAP::Parser::SourceHandler::RawTAP</p>
