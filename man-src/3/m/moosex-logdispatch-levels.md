---
title: "MooseX::LogDispatch::Levels(3)"
name: "moosex-logdispatch-levels"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-logdispatch-levels/"
description: "MooseX::LogDispatch::Levels – like MooseX::LogDispatch but with methods for log levels"
---

<p>MooseX::LogDispatch::Levels – like MooseX::LogDispatch but with methods for log levels</p> <h2>SYNOPSIS</h2>
<pre><code> package MyLogger;
 use Moose;
 with 'MooseX::LogDispatch::Levels';
 # Optional configuration attribute would go here.
 # Elsewhere...
 my $logger = MyLogger-&gt;new;
 $logger-&gt;debug("Something to log");
 $logger-&gt;logger-&gt;debug("This also works");</code></pre><h2>DESCRIPTION</h2>
<p>Like MooseX::LogDispatch, but with methods for the various log levels added directly to your class.</p>
<p>Configuration is done in the exact same way as for MooseX::LogDispatch.</p> <h2>METHODS</h2> <h3>log</h3> <h3>debug</h3> <h3>info</h3> <h3>notice</h3> <h3>warning</h3> <h3>error</h3> <h3>critical</h3> <h3>alert</h3> <h3>emergency</h3> <h2>AUTHOR</h2>
<p>Ash Berlin &quot;&lt;ash@cpan.org&gt;&quot;.</p> <h2>LICENCE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
