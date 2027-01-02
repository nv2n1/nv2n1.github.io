---
title: "Net::Z3950::ZOOM(3)"
name: "net-z3950-zoom"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-z3950-zoom/"
description: "Net::Z3950::ZOOM – Perl extension for invoking the ZOOM-C API."
---

<p>Net::Z3950::ZOOM – Perl extension for invoking the ZOOM-C API.</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::Z3950::ZOOM;
 $conn = Net::Z3950::ZOOM::connection_new($host, $port);
 $errcode = Net::Z3950::ZOOM::connection_error($conn, $errmsg, $addinfo);
 Net::Z3950::ZOOM::connection_option_set($conn, databaseName =&gt; "foo");
 # etc.</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple thin-layer through to the ZOOM-C functions in the YAZ toolkit for Z39.50 and SRW/U communication. You should not be using this very nasty, low-level API. You should be using the &quot;ZOOM&quot; module instead, which implements a nice, Perlish API on top of this module, conformant to the ZOOM Abstract API described at http://zoom.z3950.org/api/</p>
<p>To enforce the don't-use-this-module prohibition, I am not even going to document it. If you really, really, really want to use it, then it pretty much follows the API described in the ZOOM-C documentation at http://www.indexdata.com/yaz/doc/zoom.html</p>
<p>The only additional (non-ZOOM-C) function provided by this module is event_str(), which takes as its argument an event code such as &quot;Net::Z3950::ZOOM::EVENT_SEND_APDU&quot;, and returns a corresponding short string.</p> <h2>SEE ALSO</h2>
<p>The &quot;ZOOM&quot; module, included in the same distribution as this one.</p> <h2>AUTHOR</h2>
<p>Mike Taylor, &lt;mike@indexdata.com&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2005-2017 by Index Data.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.4 or, at your option, any later version of Perl 5 you may have available.</p>
