---
title: "POE::Component::Client::MPD::Message(3)"
name: "poe-component-client-mpd-message"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-client-mpd-message/"
description: "POE::Component::Client::MPD::Message – a message from POCOCM"
---

<p>POE::Component::Client::MPD::Message – a message from POCOCM</p> <h2>VERSION</h2>
<p>version 2.001</p> <h2>SYNOPSIS</h2>
<pre><code>    print $msg-&gt;data . "\n";</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::Client::MPD::Message is more a placeholder for a hash ref with some pre-defined keys.</p> <h2>PUBLIC METHODS</h2>
<p>This module has a new() constructor, which should only be called by one of the &quot;POCOCM&quot;'s modules.</p>
<p>The other public methods are the following accessors:</p>
<ul> <li><b>request()</b> <p>The event sent to POCOCM.</p> </li> <li><b>params()</b> <p>The params of the event to POCOCM, as sent by client.</p> </li> <li><b>status()</b> <p>The status of the request. True for success, False in case of error.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
