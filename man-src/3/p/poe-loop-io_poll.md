---
title: "POE::Loop::IO_Poll(3)"
name: "poe-loop-io_poll"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-loop-io_poll/"
description: "POE::Loop::IO_Poll – a bridge that allows POE to be driven by IO::Poll"
---

<p><br/>
sub skip_tests {
<br/> return &quot;IO::Poll is not 100% compatible with $^O&quot; if (
<br/> $^O eq &quot;MSWin32&quot; and not $ENV{POE_DANTIC}
<br/> );
<br/> return &quot;IO::Poll tests require the IO::Poll module&quot; if (
<br/> do { eval &quot;use IO::Poll&quot;; $@ }
<br/> ); }</p><h2>NAME</h2>
<p>POE::Loop::IO_Poll - a bridge that allows POE to be driven by IO::Poll</p> <h2>SYNOPSIS</h2>
<pre><code>See POE::Loop.</code></pre><h2>DESCRIPTION</h2>
<p>POE::Loop::IO_Poll implements the interface documented in POE::Loop. Therefore it has no documentation of its own. Please see POE::Loop for more details.</p> <h2>SEE ALSO</h2>
<p>POE, POE::Loop, IO::Poll, POE::Loop::PerlSignals</p> <h2>AUTHORS &amp; LICENSING</h2>
<p>Please see POE for more information about authors, contributors, and POE's licensing.</p>
