---
title: "Mail::ListDetector::Detector::GoogleGroups(3)"
name: "mail-listdetector-detector-googlegroups"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-listdetector-detector-googlegroups/"
description: "Mail::ListDetector::Detector::GoogleGroups – Google Groups message detector"
---

<p>Mail::ListDetector::Detector::GoogleGroups – Google Groups message detector</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::ListDetector::Detector::GoogleGroups;</code></pre><h2>DESCRIPTION</h2>
<p>An implementation of a mailing list detector, for Google Groups mailing lists, See http://groups-beta.google.com for information about Google Groups</p>
<p>Google Groups mailing list messages are RFC2919 compliant but this module provides more information.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Inherited from Mail::ListDetector::Detector::Base.</p> <h3><b>match()</b></h3>
<p>Accepts a Mail::Internet object and returns either a Mail::ListDetector::List object if it is a post to a Google Groups mailing list, or &quot;undef&quot;.</p>
<p>Mail::ListDetector::Detector::RFC2919 is used to extract the information about the list, we just munge it so we know it is a Google Groups list.</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Matthew Walker - matthew@walker.wattle.id.au, Michael Stevens - michael@etla.org, Peter Oliver - p.d.oliver@mavit.freeserve.co.uk. Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
