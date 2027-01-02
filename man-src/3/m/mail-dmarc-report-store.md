---
title: "Mail::DMARC::Report::Store(3)"
name: "mail-dmarc-report-store"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dmarc-report-store/"
description: "Mail::DMARC::Report::Store – persistent storage broker for reports"
---

<p>Mail::DMARC::Report::Store – persistent storage broker for reports</p> <h2>VERSION</h2>
<p>version 1.20260306</p>  <h2>DESCRIPTION</h2>
<p>At present, the only storage module is SQL.</p>
<p>I experimented with perl's AnyDBM storage backend, but chose to deploy with SQL because a single SQL implementation supports many DBD drivers, including SQLite, MySQL, and DBD (same as AnyDBM).</p>
<p>This Store class provides a layer of indirection, allowing one to write a new Mail::DMARC::Report::Store::MyGreatDB module, update their config file, and not alter the innards of Mail::DMARC. Much.</p> <h2>AUTHORS</h2>
<ul> <li>Matt Simerson &lt;msimerson@cpan.org&gt;</li> <li>Davide Migliavacca &lt;shari@cpan.org&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Matt Simerson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
