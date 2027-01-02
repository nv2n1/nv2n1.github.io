---
title: "Mail::ListDetector::Detector::Listar(3)"
name: "mail-listdetector-detector-listar"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-listdetector-detector-listar/"
description: "Mail::ListDetector::Detector::Listar – Listar message detector"
---

<p>Mail::ListDetector::Detector::Listar – Listar message detector</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::ListDetector::Detector::Listar;</code></pre><h2>DESCRIPTION</h2>
<p>An implementation of a mailing list detector, for Listar.</p>
<p>Listar can be configured for rfc2369 compliance, however often this is not done. If an Listar list is configured to be rfc2369 compliant then it will be recognized by that detector instead.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Inherited from Mail::ListDetector::Detector::Base.</p> <h3><b>match()</b></h3>
<p>Accepts a Mail::Internet object and returns either a Mail::ListDetector::List object if it is a post to a listar mailing list, or &quot;undef&quot;.</p> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHOR</h2>
<p>Michael Stevens - michael@etla.org.</p>
