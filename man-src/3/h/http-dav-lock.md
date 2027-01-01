---
title: "HTTP::DAV::Lock(3)"
name: "http-dav-lock"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-dav-lock/"
description: "HTTP::DAV::Lock – Represents a WebDAV Lock."
---

<p>HTTP::DAV::Lock – Represents a WebDAV Lock.</p> <h2>SYNOPSIS</h2>
<pre><code> Need example</code></pre> <h2>ACCESSOR METHODS</h2>
<dl> 
<dt>Timeout This parameter can take an absolute or relative timeout. The following forms are all valid for the -timeout field:</dt> 
<dd>Timeouts in: <br/> 300 <br/> 30s 30 seconds from now <br/> 10m ten minutes from now <br/> 1h one hour from now <br/> 1d tomorrow <br/> 3M in three months <br/> 10y in ten years time Timeout at: <br/> 2000-02-31 00:40:33 at the indicated time &amp; date <br/> For more time and date formats that are handled see HTTP::Date <p>RFC2518 states that the timeout value MUST NOT be greater than 2^32-1. If this occurs it will simply set the timeout to infinity</p> </dd> 
<dt>$r-&gt;<b>as_string()</b></dt> 
<dd>Method returning a textual representation of the request. Mainly useful for debugging purposes. It takes no arguments.</dd>
</dl> <h2>SEE ALSO</h2>
<p>HTTP::Headers, HTTP::Message, HTTP::Request::Common</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000 Patrick Collins.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
