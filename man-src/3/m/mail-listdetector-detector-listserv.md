---
title: "Mail::ListDetector::Detector::Listserv(3)"
name: "mail-listdetector-detector-listserv"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-listdetector-detector-listserv/"
description: "Mail::ListDetector::Detector::Listserv – Listserv message detector"
---

<p>Mail::ListDetector::Detector::Listserv – Listserv message detector</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::ListDetector::Detector::Listserv;</code></pre><h2>DESCRIPTION</h2>
<p>An implementation of a mailing list detector, for LISTSERV(R) mailing lists, LISTSERV(R) is commercial email list management software, see &lt;http://www.lsoft.com/&gt; for details.</p>
<p>There is very little to go on to detect a LISTSERV(R) message, this detector needs to be called close to last.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Inherited from Mail::ListDetector::Detector::Base.</p> <h3><b>match()</b></h3>
<p>Accepts a Mail::Internet object and returns either a Mail::ListDetector::List object if it is a post to a Listserv mailing list, or &quot;undef&quot;.</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Matthew Walker - matthew@walker.wattle.id.au, Michael Stevens - michael@etla.org, Peter Oliver - p.d.oliver@mavit.freeserve.co.uk. Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
