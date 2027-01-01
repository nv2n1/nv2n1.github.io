---
title: "POE::Filter::Stackable(3)"
name: "poe-filter-stackable"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-filter-stackable/"
description: "POE::Filter::Stackable – combine multiple POE::Filter objects"
---

<p>POE::Filter::Stackable – combine multiple POE::Filter objects</p> <h2>SYNOPSIS</h2>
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
<p>POE::Filter::Stackable combines multiple filters together in such a way that they appear to be a single filter. All the usual POE::Filter methods work, but data is secretly passed through the stacked filters before it is returned. POE::Wheel objects and stand-alone programs need no modifications to work with a filter stack.</p>
<p>In the &quot;SYNOPSIS&quot;, POE::Filter::Line and POE::Filter::Grep are combined into one filter that only returns a particular kind of line. This can be more efficient than filtering lines in application space, as fewer events may need to be dispatched and handled.</p>
<p>Internally, filters are stored in an array.</p>
<p>Data added by <b>get_one_start()</b> will flow through the filter array in increasing index order. Filter #0 will have first crack at it, followed by filter #1 and so. The <b>get_one()</b> call will return an item after it has passed through the last filter.</p>
<p><b>put()</b> passes data through the filters in descending index order. Data will go through the filter with the highest index first, and <b>put()</b> will return the results after data has passed through filter #0.</p> <h2>PUBLIC FILTER METHODS</h2>
<p>In addition to the usual POE::Filter methods, POE::Filter::Stackable also supports the following.</p> <h3>new</h3>
<p>By default, <b>new()</b> creates an empty filter stack that behaves like POE::Filter::Stream. It may be given optional parameters to initialize the stack with an array of filters.</p>

<pre>  my $sudo_lines = POE::Filter::Stackable-&gt;new(
    Filters =&gt; [
      POE::Filter::Line-&gt;new(),
      POE::Filter::Grep-&gt;new(
        Put =&gt; sub { 1 }, # put all items
        Get =&gt; sub { shift() =~ /sudo\[\d+\]/i },
      ),
    ]
  );
</pre> <h3>pop</h3>
<p>Behaves like Perl's built-in <b>pop()</b> for the filter stack. The highest-indexed filter is removed from the stack and returned. Any data remaining in the filter's input buffer is lost, but an application may always call &quot;get_pending&quot; in POE::Filter on the returned filter.</p>

<pre>  my $last_filter = $stackable-&gt;pop();
  my $last_buffer = $last_filter-&gt;get_pending();
</pre> <h3>shift</h3>
<p>Behaves like Perl's built-in <b>shift()</b> for the filter stack. The 0th filter is removed from the stack and returned. Any data remaining in the filter's input buffer is passed to the new head of the stack, or it is lost if the stack becomes empty. An application may also call &quot;get_pending&quot; in POE::Filter on the returned filter to examine the filter's input buffer.</p>

<pre>  my $first_filter = $stackable-&gt;shift();
  my $first_buffer = $first_filter-&gt;get_pending();
</pre> <h3>push FILTER[, FILTER]</h3>
<p><b>push()</b> adds one or more new FILTERs to the end of the stack. The newly pushed FILTERs will process input last, and they will handle output first.</p>

<pre>  # Reverse data read through the stack.
  # rot13 encode data sent through the stack.
  $stackable-&gt;push(
    POE::Filter::Map-&gt;(
      Get =&gt; sub { return scalar reverse shift() },
      Put =&gt; sub { local $_ = shift(); tr[a-zA-Z][n-za-mN-ZA-M]; $_ },
    )
  );
</pre> <h3>unshift FILTER[, FILTER]</h3>
<p><b>unshift()</b> adds one or more new FILTERs to the beginning of the stack. The newly unshifted FILTERs will process input first, and they will handle output last.</p> <h3>filters</h3>
<p><b>filters()</b> returns a list of the filters inside the Stackable filter, in the stack's native order.</p>
<p>Calling &quot;$filter_stack-&gt;filters()&quot; in the &quot;SYNOPSIS&quot; would return a list of two filter objects:</p>

<pre>  POE::Filter::Line=ARRAY(0x8b5ee0)
  POE::Filter::Grep=ARRAY(0x8b5f7c)
</pre> <h3>filter_types</h3>
<p><b>filter_types()</b> returns a list of class names for each filter in the stack, in the stack's native order.</p>
<p>Calling &quot;$filter_stack-&gt;filter_types()&quot; in the &quot;SYNOPSIS&quot; would return a list of two class names:</p>

<pre>  POE::FIlter::Line
  POE::Filter::Grep
</pre>
<p>It could easily be replaced by:</p>

<pre>  my @filter_types = map { ref } $filter_stack-&gt;filters;
</pre> <h2>SEE ALSO</h2>
<p>POE::Filter for more information about filters in general.</p>
<p>Specific filters, amongst which are: POE::Filter::Block, POE::Filter::Grep, POE::Filter::HTTPD, POE::Filter::Line, POE::Filter::Map, POE::Filter::RecordBlock, POE::Filter::Reference, POE::Filter::Stream</p> <h2>BUGS</h2>
<p>None currently known.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>The Stackable filter was contributed by Dieter Pearcey. Documentation provided by Rocco Caputo.</p>
<p>Please see the POE manpage for more information about authors and contributors.</p>
