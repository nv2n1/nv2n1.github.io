---
title: "Mail::ListDetector::Detector::LetterRip(3)"
name: "mail-listdetector-detector-letterrip"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-listdetector-detector-letterrip/"
description: "Mail::ListDetector::Detector::LetterRip – LetterRip message detector"
---

<p>Mail::ListDetector::Detector::LetterRip – LetterRip message detector</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::ListDetector::Detector::LetterRip;</code></pre><h2>DESCRIPTION</h2>
<p>An implementation of a mailing list detector, for LetterRip and LetterRip Pro mailing lists, LetterRip is a commercial mailing list manager from LetterRip Software, see http://www.letterrip.com/ for details about LetterRip.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Inherited from Mail::ListDetector::Detector::Base.</p> <h3><b>match()</b></h3>
<p>Accepts a Mail::Internet object and returns either a Mail::ListDetector::List object if it is a post to a LetterRip mailing list, or &quot;undef&quot;.</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Matthew Walker - matthew@walker.wattle.id.au, Michael Stevens - michael@etla.org, Peter Oliver - p.d.oliver@mavit.freeserve.co.uk. Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
