---
title: "Mail::ListDetector::Detector::Onelist(3)"
name: "mail-listdetector-detector-onelist"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-listdetector-detector-onelist/"
description: "Mail::ListDetector::Detector::Onelist – ONElist message detector"
---

<p>Mail::ListDetector::Detector::Onelist – ONElist message detector</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::ListDetector::Detector::Onelist;</code></pre><h2>DESCRIPTION</h2>
<p>An implementation of a mailing list detector, for ONElist mailing lists. ONElist was eaten by eGroups which became Yahoo! Groups so this detector is really only useful for historical mail.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Inherited from Mail::ListDetector::Detector::Base.</p> <h3><b>match()</b></h3>
<p>Accepts a Mail::Internet object and returns either a Mail::ListDetector::List object if it is a post to a ONElist mailing list, or &quot;undef&quot;.</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Andrew Turner - turner@cpan.org Matthew Walker - matthew@walker.wattle.id.au</p>
