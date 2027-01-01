---
title: "POE::Filter::Map(3)"
name: "poe-filter-map"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-filter-map/"
description: "POE::Filter::Map – transform input and/or output within a filter stack"
---

<p>POE::Filter::Map – transform input and/or output within a filter stack</p> <h2>SYNOPSIS</h2>
<pre><code>  #!perl
  use POE qw(
    Wheel::FollowTail
    Filter::Line Filter::Map Filter::Stackable
  );
  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        my $parse_input_as_lines = POE::Filter::Line-&gt;new();
        my $redact_some_lines = POE::Filter::Map-&gt;new(
          Code =&gt; sub {
            my $input = shift;
            $input = "[REDACTED]" unless $input =~ /sudo\[\d+\]/i;
            return $input;
          },
        );
        my $filter_stack = POE::Filter::Stackable-&gt;new(
          Filters =&gt; [
            $parse_input_as_lines, # first on get, last on put
            $redact_some_lines, # first on put, last on get
          ]
        );
        $_[HEAP]{tailor} = POE::Wheel::FollowTail-&gt;new(
          Filename =&gt; "/var/log/system.log",
          InputEvent =&gt; "got_log_line",
          Filter =&gt; $filter_stack,
        );
      },
      got_log_line =&gt; sub {
        print "Log: $_[ARG0]\n";
      }
    }
  );
  POE::Kernel-&gt;run();
  exit;</code></pre><h2>DESCRIPTION</h2>
<p>POE::Filter::Map transforms data inside the filter stack. It may be used to transform input, output, or both depending on how it is constructed. This filter is named and modeled after Perl's built-in <b>map()</b> function.</p>
<p>POE::Filter::Map is designed to be combined with other filters through POE::Filter::Stackable. In the &quot;SYNOPSIS&quot; example, a filter stack is created to parse logs as lines and redact all entries that don't pertain to a sudo process.</p> <h2>PUBLIC FILTER METHODS</h2>
<p>In addition to the usual POE::Filter methods, POE::Filter::Map also supports the following.</p> <h3>new</h3>
<p><b>new()</b> constructs a new POE::Filter::Map object. It must either be called with a single Code parameter, or both a Put and a Get parameter. The values for Code, Put and Get are code references that, when invoked, return transformed versions of their sole parameters. A Code function will be used for both input and output, while Get and Put functions allow input and output to be filtered in different ways.</p>

<pre>  # Decrypt rot13.
  sub decrypt_rot13 {
    my $encrypted = shift;
    $encrypted =~ tr[a-zA-Z][n-za-mN-ZA-M];
    return $encrypted;
  }
  # Encrypt rot13.
  sub encrypt_rot13 {
    my $plaintext = shift;
    $plaintext =~ tr[a-zA-Z][n-za-mN-ZA-M];
    return $plaintext;
  }
  # Decrypt rot13 on input, and encrypt it on output.
  my $rot13_transcrypter = POE::Filter::Map-&gt;new(
    Get =&gt; \&amp;decrypt_rot13,
    Put =&gt; \&amp;encrypt_rot13,
  );
</pre>
<p>Rot13 is symmetric, so the above example can be simplified to use a single Code function.</p>

<pre>  my $rot13_transcrypter = POE::Filter::Map-&gt;new(
    Code =&gt; sub {
      local $_ = shift;
      tr[a-zA-Z][n-za-mN-ZA-M];
      return $_;
    }
  );
</pre> <h3>modify</h3>
<p><b>modify()</b> changes a POE::Filter::Map object's behavior at run-time. It accepts the same parameters as <b>new()</b>, and it replaces the existing transforms with new ones.</p>

<pre>  # Switch to &quot;reverse&quot; encryption for testing.
  $rot13_transcrypter-&gt;modify(
    Code =&gt; sub { return scalar reverse shift }
  );
</pre> <h2>SEE ALSO</h2>
<p>POE::Filter for more information about filters in general.</p>
<p>POE::Filter::Stackable for more details on stacking filters.</p> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>The Map filter was contributed by Dieter Pearcey. Documentation is provided by Rocco Caputo.</p>
<p>Please see the POE manpage for more information about authors and contributors.</p>
