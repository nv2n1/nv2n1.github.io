---
title: "POE::Loop::Tk(3)"
name: "poe-loop-tk"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-loop-tk/"
description: "POE::Loop::Tk – a bridge that allows POE to be driven by Tk"
---

<p><br/>
sub skip_tests {
<br/> return &quot;Tk needs a DISPLAY (set one today, okay?)&quot; unless (
<br/> (defined $ENV{DISPLAY} and length $ENV{DISPLAY}) or $^O eq &quot;MSWin32&quot;
<br/> );
<br/> my $test_name = shift;
<br/> if ($test_name eq &quot;k_signals_rerun&quot; and $^O eq &quot;MSWin32&quot;) {
<br/> return &quot;This test crashes Perl when run with Tk on $^O&quot;;
<br/> }
<br/> return &quot;Tk tests require the Tk module&quot; if do { eval &quot;use Tk&quot;; $@ };
<br/> my $m = eval { Tk::MainWindow-&gt;<b>new()</b> };
<br/> if ($@) {
<br/> my $why = $@;
<br/> $why =~ s/ at .*//;
<br/> return &quot;Tk couldn't be initialized: $why&quot;;
<br/> }
<br/> return; }</p><h2>NAME</h2>
<p>POE::Loop::Tk - a bridge that allows POE to be driven by Tk</p> <h2>SYNOPSIS</h2>
<p>See POE::Loop.</p><pre><code>  use Tk;
  use POE;
  # Rest of your program here.</code></pre><h2>DESCRIPTION</h2>
<p>POE::Loop::Tk replaces POE's internal event loop with the Tk module. This allows programs to use both POE and Tk at the same time.</p>
<p>POE::Loop::Tk implements the interface documented in POE::Loop. Therefore it has no documentation of its own. Please see POE::Loop for more details.</p>
<p>POE::Loop::Tk is one of two versions of the Tk event loop bridge. The other, POE::Loop::TkActiveState accommodates behavior differences in ActiveState's build of Tk. Both versions share common code in POE::Loop::TkCommon. POE::Loop::Tk dynamically selects the appropriate event loop bridge based on the runtime environment.</p> <h2>SEE ALSO</h2>
<p>POE, POE::Loop, Tk, POE::Loop::TkCommon, POE::Loop::PerlSignals.</p> <h2>AUTHORS &amp; LICENSING</h2>
<p>POE::Loop::Tk is Copyright 1998-2013 Rocco Caputo. All rights reserved. POE::Loop::Tk is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
