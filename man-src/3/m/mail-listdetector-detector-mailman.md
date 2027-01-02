---
title: "Mail::ListDetector::Detector::Mailman(3)"
name: "mail-listdetector-detector-mailman"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-listdetector-detector-mailman/"
description: "Mail::ListDetector::Detector::Mailman – Mailman message detector"
---

<p>Mail::ListDetector::Detector::Mailman – Mailman message detector</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::ListDetector::Detector::Mailman;</code></pre><h2>DESCRIPTION</h2>
<p>An implementation of a mailing list detector, for GNU Mailman.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Inherited from Mail::ListDetector::Detector::Base.</p> <h3><b>match()</b></h3>
<p>Accepts a Mail::Internet object and returns either a Mail::ListDetector::List object if it is a post to a Mailman mailing list, or &quot;undef&quot;.</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Michael Stevens - michael@etla.org.</p>
