---
title: "Mail::ListDetector::Detector::Majordomo(3)"
name: "mail-listdetector-detector-majordomo"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-listdetector-detector-majordomo/"
description: "Mail::ListDetector::Detector::Majordomo – Majordomo message detector"
---

<p>Mail::ListDetector::Detector::Majordomo – Majordomo message detector</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::ListDetector::Detector::Majordomo;</code></pre><h2>DESCRIPTION</h2>
<p>An implementation of a mailing list detector, for majordomo.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Inherited from Mail::ListDetector::Detector::Base.</p> <h3><b>match()</b></h3>
<p>Accepts a Mail::Internet object and returns either a Mail::ListDetector::List object if it is a post to a majordomo mailing list, or &quot;undef&quot;.</p> <h2>BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>This module needs to guess a little about whether a message is a post to a majordomo mailing list, as majordomo puts so little information in the message headers.</dd>
</dl> <h2>AUTHOR</h2>
<p>Michael Stevens - michael@etla.org.</p>
