---
title: "Mail::DMARC::Report::Send(3)"
name: "mail-dmarc-report-send"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dmarc-report-send/"
description: "Mail::DMARC::Report::Send – report sending dispatch class"
---

<p>Mail::DMARC::Report::Send – report sending dispatch class</p> <h2>VERSION</h2>
<p>version 1.20260306</p> <h2>DESCRIPTION</h2>
<p>Send DMARC reports, via SMTP or HTTP.</p> <h3>Report Sender</h3>
<p>A report sender needs to:</p>

<pre>  1. store reports
  2. bundle aggregated reports
  3. format report in XML
  4. gzip the XML
  5. deliver report to Author Domain
</pre>
<p>This class and subclasses provide methods used by dmarc_send_reports.</p> <h2>12.2.1 Email</h2>
<p>Mail::DMARC::Report::Send::SMTP</p> <h2>12.2.2. HTTP</h2>
<p>Mail::DMARC::Report::Send::HTTP</p> <h2>12.2.3. Other Methods</h2>
<p>Other registered URI schemes may be explicitly supported in later versions.</p> <h2>AUTHORS</h2>
<ul> <li>Matt Simerson &lt;msimerson@cpan.org&gt;</li> <li>Davide Migliavacca &lt;shari@cpan.org&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Matt Simerson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
