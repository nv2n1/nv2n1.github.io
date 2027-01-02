---
title: "Mail::ListDetector::Detector::Fml(3)"
name: "mail-listdetector-detector-fml"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-listdetector-detector-fml/"
description: "Mail::ListDetector::Detector::Fml – FML message detector"
---

<p>Mail::ListDetector::Detector::Fml – FML message detector</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::ListDetector::Detector::Fml;</code></pre><h2>DESCRIPTION</h2>
<p>Mail::ListDetector::Detector::Fml is an implementation of a mailing list detector, for FML. See http://www.fml.org/ for details about FML.</p>
<p>When used, this module installs itself to Mail::ListDetector. FML maling list message is RFC2369 compliant, so can be matched with RFC2369 detector, but this module allows you to parse more FML specific information about the mailing list.</p> <h2>METHODS</h2>
<dl> 
<dt>new, match</dt> 
<dd>Inherited from Mail::ListDetector::Detector::Base</dd>
</dl> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Mail::ListDetector</p>
