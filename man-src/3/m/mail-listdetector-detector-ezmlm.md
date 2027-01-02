---
title: "Mail::ListDetector::Detector::Ezmlm(3)"
name: "mail-listdetector-detector-ezmlm"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-listdetector-detector-ezmlm/"
description: "Mail::ListDetector::Detector::Ezmlm – Ezmlm message detector"
---

<p>Mail::ListDetector::Detector::Ezmlm – Ezmlm message detector</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::ListDetector::Detector::Ezmlm;</code></pre><h2>DESCRIPTION</h2>
<p>An implementation of a mailing list detector, for ezmlm.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Inherited from Mail::ListDetector::Detector::Base.</p> <h3><b>match()</b></h3>
<p>Accepts a Mail::Internet object and returns either a Mail::ListDetector::List object if it is a post to an ezmlm mailing list, or &quot;undef&quot;.</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Michael Stevens - michael@etla.org.</p>
