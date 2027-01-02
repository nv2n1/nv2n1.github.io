---
title: "Mail::ListDetector::Detector::Yahoogroups(3)"
name: "mail-listdetector-detector-yahoogroups"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-listdetector-detector-yahoogroups/"
description: "Mail::ListDetector::Detector::Yahoogroups – Yahoo! Groups message detector"
---

<p>Mail::ListDetector::Detector::Yahoogroups – Yahoo! Groups message detector</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::ListDetector::Detector::Yahoogroups;</code></pre><h2>DESCRIPTION</h2>
<p>An implementation of a mailing list detector, for Yahoo! Groups.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Inherited from Mail::ListDetector::Detector::Base.</p> <h3><b>match()</b></h3>
<p>Accepts a Mail::Internet object and returns either a Mail::ListDetector::List object if it is a post to a Yahoo! Groups mailing list, or &quot;undef&quot;.</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Andrew Turner - turner@cpan.org</p>
