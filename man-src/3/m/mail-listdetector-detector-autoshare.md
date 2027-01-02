---
title: "Mail::ListDetector::Detector::AutoShare(3)"
name: "mail-listdetector-detector-autoshare"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-listdetector-detector-autoshare/"
description: "Mail::ListDetector::Detector::AutoShare – AutoShare message detector"
---

<p>Mail::ListDetector::Detector::AutoShare – AutoShare message detector</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::ListDetector::Detector::AutoShare;</code></pre><h2>DESCRIPTION</h2>
<p>An implementation of a mailing list detector, for AutoShare mailing lists, AutoShare is a freeware Macintosh list server by Mikael Hansen, see http://home.comcast.net/~autoshare/autoshare/ for details about AutoShare.</p>
<p>Some AutoShare mailing list messages are RFC2919 compliant and all are RFC2369 compliant but this module provides more information.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Inherited from Mail::ListDetector::Detector::Base.</p> <h3><b>match()</b></h3>
<p>Accepts a Mail::Internet object and returns either a Mail::ListDetector::List object if it is a post to a AutoShare mailing list, or &quot;undef&quot;.</p>
<p>Since later version of AutoShare specifies a (mostly) unique ID for a mailing list in the format of RFC2919, Mail::ListDetector::Detector::RFC2919 is used to attempt to extract this information about the list.</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Matthew Walker - matthew@walker.wattle.id.au, Michael Stevens - michael@etla.org, Peter Oliver - p.d.oliver@mavit.freeserve.co.uk. Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
