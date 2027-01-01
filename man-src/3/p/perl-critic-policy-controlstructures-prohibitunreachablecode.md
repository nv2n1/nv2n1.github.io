---
title: "Perl::Critic::Policy::ControlStructures::ProhibitUnreachableCode(3)"
name: "perl-critic-policy-controlstructures-prohibitunreachablecode"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-controlstructures-prohibitunreachablecode/"
description: "Perl::Critic::Policy::ControlStructures::ProhibitUnreachableCode – Don't write code after an unconditional \"die, exit, or next\"."
---

<p>Perl::Critic::Policy::ControlStructures::ProhibitUnreachableCode – Don't write code after an unconditional &quot;die, exit, or next&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>This policy prohibits code following a statement which unconditionally alters the program flow. This includes calls to &quot;exit&quot;, &quot;die&quot;, &quot;return&quot;, &quot;next&quot;, &quot;last&quot; and &quot;goto&quot;. Due to common usage, &quot;croak&quot; and &quot;confess&quot; from Carp are also included.</p>
<p>Code is reachable if any of the following conditions are true:</p>
<ul> <li>Flow-altering statement has a conditional attached to it</li> <li>Statement is on the right side of an operator &quot;&amp;&amp;&quot;, &quot;||&quot;, &quot;//&quot;, &quot;and&quot;, &quot;or&quot;, or &quot;err&quot;.</li> <li>Code is prefixed with a label (can potentially be reached via &quot;goto&quot;)</li> <li>Code is a subroutine</li>
</ul> <h2>EXAMPLES</h2>
<pre>  # not ok
  exit;
  print &quot;123\n&quot;;
  # ok
  exit if !$xyz;
  print &quot;123\n&quot;;
  # not ok
  for ( 1 .. 10 ) {
      next;
      print 1;
  }
  # ok
  for ( 1 .. 10 ) {
      next if $_ == 5;
      print 1;
  }
  # not ok
  sub foo {
      my $bar = shift;
      return;
      print 1;
  }
  # ok
  sub foo {
      my $bar = shift;
      return if $bar-&gt;baz();
      print 1;
  }
  # not ok
  die;
  print &quot;123\n&quot;;
  # ok
  die;
  LABEL: print &quot;123\n&quot;;
  # not ok
  croak;
  do_something();
  # ok
  croak;
  sub do_something {}
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::ControlStructures::ProhibitPostfixControls</p> <h2>AUTHOR</h2>
<p>Peter Guzis &lt;pguzis@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2011 Peter Guzis. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
