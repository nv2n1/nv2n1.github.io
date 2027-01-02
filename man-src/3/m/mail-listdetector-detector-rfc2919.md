---
title: "Mail::ListDetector::Detector::RFC2919(3)"
name: "mail-listdetector-detector-rfc2919"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-listdetector-detector-rfc2919/"
description: "Mail::ListDetector::Detector::RFC2919 – RFC2919 message detector"
---

<p>Mail::ListDetector::Detector::RFC2919 – RFC2919 message detector</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::ListDetector::Detector::RFC2919;</code></pre><h2>DESCRIPTION</h2>
<p>An implementation of a mailing list detector, for RFC2919 compliant mailing lists, i.e., those with List-ID lines in the header.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Inherited from Mail::ListDetector::Detector::Base.</p> <h3><b>match()</b></h3>
<p>Accepts a Mail::Internet object and returns either a Mail::ListDetector::List object if it is a post to a RFC2919 compliant mailing list, or &quot;undef&quot;.</p>
<p>Since RFC2919 only specifies a (mostly) unique ID for a mailing list, Mail::ListDetector::Detector::RFC2369 is used to attempt to extract further information about the list.</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Michael Stevens - michael@etla.org, Peter Oliver - p.d.oliver@mavit.freeserve.co.uk.</p>
