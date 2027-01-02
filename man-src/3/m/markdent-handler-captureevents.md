---
title: "Markdent::Handler::CaptureEvents(3)"
name: "markdent-handler-captureevents"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-handler-captureevents/"
description: "Markdent::Handler::CaptureEvents – Captures events for replaying later"
---

<p>Markdent::Handler::CaptureEvents – Captures events for replaying later</p> <h2>VERSION</h2>
<p>version 0.40</p> <h2>DESCRIPTION</h2>
<p>This class implements an event receiver which simply captures events using Markdent::CapturedEvents. This can be used as a way to cache the results of parsing at an intermediate stage.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>Markdent::Handler::CapturedEvents-&gt;new</h3>
<p>This method creates a new handler.</p> <h3>$mhce-&gt;captured_events</h3>
<p>Returns a Markdent::CapturedEvents object containing all the events seen by this handler so far.</p> <h2>ROLES</h2>
<p>This class does the Markdent::Role::Handler role.</p> <h2>BUGS</h2>
<p>See Markdent for bug reporting details.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Markdent/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Markdent can be found at &lt;https://github.com/houseabsolute/Markdent&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
