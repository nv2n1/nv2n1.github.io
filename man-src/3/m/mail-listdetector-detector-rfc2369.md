---
title: "Mail::ListDetector::Detector::RFC2369(3)"
name: "mail-listdetector-detector-rfc2369"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-listdetector-detector-rfc2369/"
description: "Mail::ListDetector::Detector::RFC2369 – RFC2369 message detector"
---

<p>Mail::ListDetector::Detector::RFC2369 – RFC2369 message detector</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::ListDetector::Detector::RFC2369;</code></pre><h2>DESCRIPTION</h2>
<p>An implementation of a mailing list detector, for RFC2369 compliant mailing lists.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Inherited from Mail::ListDetector::Detector::Base.</p> <h3><b>match()</b></h3>
<p>Accepts a Mail::Internet object and returns either a Mail::ListDetector::List object if it is a post to a RFC2369 compliant mailing list, or &quot;undef&quot;.</p>
<p>The RFC2369 standard does not REQUIRE all the information we wish to extract to be present - therefore this module may not be able to return full information for all RFC2369 compliant lists.</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Michael Stevens - michael@etla.org.</p>
