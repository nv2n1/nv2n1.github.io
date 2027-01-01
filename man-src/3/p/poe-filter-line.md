---
title: "POE::Filter::Line(3)"
name: "poe-filter-line"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-filter-line/"
description: "POE::Filter::Line – serialize and parse terminated records (lines)"
---

<p>POE::Filter::Line – serialize and parse terminated records (lines)</p> <h2>SYNOPSIS</h2>
<pre><code>  #!perl
  use POE qw(Wheel::FollowTail Filter::Line);
  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        $_[HEAP]{tailor} = POE::Wheel::FollowTail-&gt;new(
          Filename =&gt; "/var/log/system.log",
          InputEvent =&gt; "got_log_line",
          Filter =&gt; POE::Filter::Line-&gt;new(),
        );
      },
      got_log_line =&gt; sub {
        print "Log: $_[ARG0]\n";
      }
    }
  );
  POE::Kernel-&gt;run();
  exit;</code></pre><h2>DESCRIPTION</h2>
<p>POE::Filter::Line parses stream data into terminated records. The default parser interprets newlines as the record terminator, and the default serializer appends network newlines (CR/LF, or &quot;\x0D\x0A&quot;) to outbound records.</p>
<p>Record terminators are removed from the data POE::Filter::Line returns.</p>
<p>POE::Filter::Line supports a number of other ways to parse lines. Constructor parameters may specify literal newlines, regular expressions, or that the filter should detect newlines on its own.</p> <h2>PUBLIC FILTER METHODS</h2>
<p>POE::Filter::Line's <b>new()</b> method has some interesting parameters.</p> <h3>new</h3>
<p><b>new()</b> accepts a list of named parameters.</p>
<p>In all cases, the data interpreted as the record terminator is stripped from the data POE::Filter::Line returns.</p>
<p>&quot;InputLiteral&quot; may be used to parse records that are terminated by some literal string. For example, POE::Filter::Line may be used to parse and emit C-style lines, which are terminated with an ASCII NUL:</p>

<pre>  my $c_line_filter = POE::Filter::Line-&gt;new(
    InputLiteral =&gt; chr(0),
    OutputLiteral =&gt; chr(0),
  );
</pre>
<p>&quot;OutputLiteral&quot; allows a filter to <b>put()</b> records with a different record terminator than it parses. This can be useful in applications that must translate record terminators.</p>
<p>&quot;Literal&quot; is a shorthand for the common case where the input and output literals are identical. The previous example may be written as:</p>

<pre>  my $c_line_filter = POE::Filter::Line-&gt;new(
    Literal =&gt; chr(0),
  );
</pre>
<p>An application can also allow POE::Filter::Line to figure out which newline to use. This is done by specifying &quot;InputLiteral&quot; to be undef:</p>

<pre>  my $whichever_line_filter = POE::Filter::Line-&gt;new(
    InputLiteral =&gt; undef,
    OutputLiteral =&gt; &quot;\n&quot;,
  );
</pre>
<p>&quot;InputRegexp&quot; may be used in place of &quot;InputLiteral&quot; to recognize line terminators based on a regular expression. In this example, input is terminated by two or more consecutive newlines. On output, the paragraph separator is &quot;---&quot; on a line by itself.</p>

<pre>  my $paragraph_filter = POE::Filter::Line-&gt;new(
    InputRegexp =&gt; &quot;([\x0D\x0A]{2,})&quot;,
    OutputLiteral =&gt; &quot;\n---\n&quot;,
  );
</pre>
<p>&quot;MaxBuffer&quot; sets the maximum amount of data that the filter will hold onto while trying to find a line ending. Defaults to 512 MB.</p>
<p>&quot;MaxLength&quot; sets the maximum length of a line. Defaults to 64 MB.</p>
<p>If either the &quot;MaxLength&quot; or &quot;MaxBuffer&quot; constraint is exceeded, &quot;POE::Filter::Line&quot; will throw an exception.</p> <h2>PUBLIC FILTER METHODS</h2>
<p>POE::Filter::Line has no additional public methods.</p> <h2>SUBCLASSING</h2>
<p>POE::Filter::Line exports the FIRST_UNUSED constant. This points to the first unused element in the $self array reference. Subclasses should store their own data beginning here, and they should export their own FIRST_UNUSED constants to help future subclassers.</p> <h2>SEE ALSO</h2>
<p>Please see POE::Filter for documentation regarding the base interface.</p>
<p>The SEE ALSO section in POE contains a table of contents covering the entire POE distribution.</p> <h2>BUGS</h2>
<p>The default input newline parser is a regexp that has an unfortunate race condition. First the regular expression:</p>

<pre>  /(\x0D\x0A?|\x0A\x0D?)/
</pre>
<p>While it quickly recognizes most forms of newline, it can sometimes detect an extra blank line. This happens when a two-byte newline character is broken between two reads. Consider this situation:</p>

<pre>  some stream dataCR
  LFother stream data
</pre>
<p>The regular expression will see the first CR without its corresponding LF. The filter will properly return &quot;some stream data&quot; as a line. When the next packet arrives, the leading &quot;LF&quot; will be treated as the terminator for a 0-byte line. The filter will faithfully return this empty line.</p>
<p><b>It is advised to specify literal newlines or use the autodetect</b> <b>feature in applications where blank lines are significant.</b></p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>Please see POE for more information about authors and contributors.</p>
