---
title: "POE::Filter::Stream(3)"
name: "poe-filter-stream"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-filter-stream/"
description: "POE::Filter::Stream – a no-op filter that passes data through unchanged"
---

<p>POE::Filter::Stream – a no-op filter that passes data through unchanged</p> <h2>SYNOPSIS</h2>
<pre><code>  #!perl
  use Term::ReadKey;
  use POE qw(Wheel::ReadWrite Filter::Stream);
  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        ReadMode "ultra-raw";
        $_[HEAP]{io} = POE::Wheel::ReadWrite-&gt;new(
          InputHandle =&gt; \*STDIN,
          OutputHandle =&gt; \*STDOUT,
          InputEvent =&gt; "got_some_data",
          Filter =&gt; POE::Filter::Stream-&gt;new(),
        );
      },
      got_some_data =&gt; sub {
        $_[HEAP]{io}-&gt;put("&lt;$_[ARG0]&gt;");
        delete $_[HEAP]{io} if $_[ARG0] eq "\cC";
      },
      _stop =&gt; sub {
        ReadMode "restore";
        print "\n";
      },
    }
  );
  POE::Kernel-&gt;run();
  exit;</code></pre><h2>DESCRIPTION</h2>
<p>POE::Filter::Stream passes data through without changing it. It follows POE::Filter's API and implements no new functionality.</p>
<p>In the &quot;SYNOPSIS&quot;, POE::Filter::Stream is used to collect keystrokes without any interpretation and display output without any embellishments.</p> <h2>SEE ALSO</h2>
<p>POE::Filter for more information about filters in general.</p>
<p>The SEE ALSO section in POE contains a table of contents covering the entire POE distribution.</p> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>Please see POE for more information about authors and contributors.</p>
