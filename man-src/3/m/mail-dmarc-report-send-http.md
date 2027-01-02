---
title: "Mail::DMARC::Report::Send::HTTP(3)"
name: "mail-dmarc-report-send-http"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dmarc-report-send-http/"
description: "Mail::DMARC::Report::Send::HTTP – utility methods to send reports by HTTP"
---

<p>Mail::DMARC::Report::Send::HTTP – utility methods to send reports by HTTP</p> <h2>VERSION</h2>
<p>version 1.20260306</p> <h2>12.2.2. HTTP</h2>
<p>Where an &quot;http&quot; or &quot;https&quot; method is requested in a Domain Owner's URI list, the Mail Receiver MAY encode the data using the &quot;application/gzip&quot; media type ([GZIP]) or MAY send the Appendix C data uncompressed or unencoded.</p>
<p>The header portion of the POST or PUT request SHOULD contain a Subject field as described in Section 12.2.1.</p>
<p>HTTP permits the use of Content-Transfer-Encoding to upload gzip content using the POST or PUT instruction after translating the content to 7-bit ASCII.</p> <h2>AUTHORS</h2>
<ul> <li>Matt Simerson &lt;msimerson@cpan.org&gt;</li> <li>Davide Migliavacca &lt;shari@cpan.org&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Matt Simerson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
