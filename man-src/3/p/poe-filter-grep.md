---
title: "POE::Filter::Grep(3)"
name: "poe-filter-grep"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-filter-grep/"
description: "POE::Filter::Grep – select or remove items based on simple rules"
---

<p>POE::Filter::Grep – select or remove items based on simple rules</p> <h2>SYNOPSIS</h2>
<pre><code>  #!perl
  use POE qw(
    Wheel::FollowTail
    Filter::Line Filter::Grep Filter::Stackable
  );
  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        my $parse_input_as_lines = POE::Filter::Line-&gt;new();
        my $select_sudo_log_lines = POE::Filter::Grep-&gt;new(
          Put =&gt; sub { 1 },
          Get =&gt; sub {
            my $input = shift;
            return $input =~ /sudo\[\d+\]/i;
          },
        );
        my $filter_stack = POE::Filter::Stackable-&gt;new(
          Filters =&gt; [
            $parse_input_as_lines, # first on get, last on put
            $select_sudo_log_lines, # first on put, last on get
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
<p>POE::Filter::Grep selects or removes items based on simple tests. It may be used to filter input, output, or both. This filter is named and modeled after Perl's built-in <b>grep()</b> function.</p>
<p>POE::Filter::Grep is designed to be combined with other filters through POE::Filter::Stackable. In the &quot;SYNOPSIS&quot; example, a filter stack is created to parse logs as lines and remove all entries that don't pertain to a sudo process. (Or if your glass is half full, the stack only selects entries that DO mention sudo.)</p> <h2>PUBLIC FILTER METHODS</h2>
<p>In addition to the usual POE::Filter methods, POE::Filter::Grep also supports the following.</p> <h3>new</h3>
<p><b>new()</b> constructs a new POE::Filter::Grep object. It must either be called with a single Code parameter, or both a Put and a Get parameter. The values for Code, Put, and Get are code references that, when invoked, return true to select an item or false to reject it. A Code function will be used for both input and output, while Get and Put functions allow input and output to be filtered in different ways. The item in question will be passed as the function's sole parameter.</p>

<pre>  sub reject_bidoofs {
    my $pokemon = shift;
    return 1 if $pokemon ne &quot;bidoof&quot;;
    return;
  }
  my $gotta_catch_nearly_all = POE::Filter::Grep-&gt;new(
    Code =&gt; \&amp;reject_bidoofs,
  );
</pre>
<p>Enforce read-only behavior:</p>

<pre>  my $read_only = POE::Filter::Grep-&gt;new(
    Get =&gt; sub { 1 },
    Put =&gt; sub { 0 },
  );
</pre> <h3>modify</h3>
<p><b>modify()</b> changes a POE::Filter::Grep object's behavior at run-time. It accepts the same parameters as <b>new()</b>, and it replaces the existing tests with new ones.</p>

<pre>  # Don't give away our Dialgas.
  $gotta_catch_nearly_all-&gt;modify(
    Get =&gt; sub { 1 },
    Put =&gt; sub { return shift() ne &quot;dialga&quot; },
  );
</pre> <h2>SEE ALSO</h2>
<p>POE::Filter for more information about filters in general.</p>
<p>POE::Filter::Stackable for more details on stacking filters.</p> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>The Grep filter was contributed by Dieter Pearcey. Documentation is provided by Rocco Caputo.</p>
<p>Please see the POE manpage for more information about authors and contributors.</p>
