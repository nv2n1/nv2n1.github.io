---
title: "Mail::ListDetector::Detector::Listbox(3)"
name: "mail-listdetector-detector-listbox"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-listdetector-detector-listbox/"
description: "Mail::ListDetector::Detector::Listbox – Listbox message detector"
---

<p>Mail::ListDetector::Detector::Listbox – Listbox message detector</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::ListDetector::Detector::Listbox;</code></pre><h2>DESCRIPTION</h2>
<p>An implementation of a mailing list detector, for Listbox mailing lists, Listbox is a commercial list hosting service, see http://www.listbox.com/ for details about Listbox.</p>
<p>Listbox mailing list messages look like RFC2919 messages to the current RFC2919 detector (although they are not compliant) but this module provides more information and does not test for their full compliance (like a future RFC2919 module might). For this reason this module must be installed before the RFC2919 module.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Inherited from Mail::ListDetector::Detector::Base.</p> <h3><b>match()</b></h3>
<p>Accepts a Mail::Internet object and returns either a Mail::ListDetector::List object if it is a post to a Listbox mailing list, or &quot;undef&quot;.</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>NOTES</h2>
<p>Thanks to Mark Overmeer &lt;Mark@Overmeer.net&gt; for asking and Meng Weng Wong &lt;mengwong@pobox.com&gt; for adding the List-Software header to Listbox mails to make this detector more robust.</p> <h2>AUTHOR</h2>
<p>Matthew Walker - matthew@walker.wattle.id.au, Michael Stevens - michael@etla.org, Peter Oliver - p.d.oliver@mavit.freeserve.co.uk. Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
