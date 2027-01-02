---
title: "Markdent::CapturedEvents(3)"
name: "markdent-capturedevents"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-capturedevents/"
description: "Markdent::CapturedEvents – Represents a series of captured events"
---

<p>Markdent::CapturedEvents – Represents a series of captured events</p> <h2>VERSION</h2>
<p>version 0.40</p> <h2>DESCRIPTION</h2>
<p>This represents a series of captured parser events, and can be used to replay them with a handle.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>Markdent::CapturedEvents-&gt;new( events =&gt; \@events );</h3>
<p>Creates a new Markdent::CapturedEvents object.</p> <h3>$captured-&gt;events</h3>
<p>Returns the captured events as an array.</p> <h3>$captured-&gt;capture_events(@events)</h3>
<p>Captures one or more events.</p> <h3>$captured-&gt;replay_events($handler)</h3>
<p>Given an object which does the Markdent::Role::Handler role, this method will replay all the captured events to that handler.</p> <h2>BUGS</h2>
<p>See Markdent for bug reporting details.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Markdent/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Markdent can be found at &lt;https://github.com/houseabsolute/Markdent&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
