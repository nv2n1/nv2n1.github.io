---
title: "SOAP::Transport::LOOPBACK(3)"
name: "soap-transport-loopback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-transport-loopback/"
description: "SOAP::Transport::LOOPBACK – Test loopback transport backend (Client only)"
---

<p>SOAP::Transport::LOOPBACK – Test loopback transport backend (Client only)</p> <h2>DESCRIPTION</h2>
<p>SOAP::Transport::LOOPBACK is a test transport backend for SOAP::Lite.</p>
<p>It just returns the XML request as response, thus allowing to test the complete application stack of client applications from the front end down to the transport layer without actually sending data over the wire.</p>
<p>Using this transport backend is triggered by setting a loopback:// URL.</p>
<p>Sending requests through this transport backend alway succeeds with the following states:</p>

<pre> status: 200 OK
 code: 200
 message: OK
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007 Martin Kutter. All rights reserved.</p>
<p>This file is part of SOAP-Lite, Copyright (C) 2000-2001 Paul Kulchenko.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p>
