---
title: "CPAN::Audit(3)"
name: "cpan-audit"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-audit/"
description: "CPAN::Audit – Audit CPAN distributions for known vulnerabilities"
---

<p>CPAN::Audit – Audit CPAN distributions for known vulnerabilities</p> <h2>SYNOPSIS</h2>
<pre><code>        use CPAN::Audit;</code></pre><h2>DESCRIPTION</h2>
<p>CPAN::Audit uses the CPAN Security Advisory database to connect vulnerability reports to installed CPAN modules. It is used by cpan-audit command-line application to query for vulnerabilities.</p>
<p>This used to come with its own version of the database, &quot;CPAN::Audit::DB&quot;, but this was moved to its own distribution and is now deprecated in favor of CPANSA::DB.</p>
<p>This module will try to load CPANSA::DB, and if it can't, will try the deprecated &quot;CPAN::Audit::DB&quot; (with a warning). Eventually, &quot;CPAN::Audit::DB&quot; support will be completely removed. If you've been updating your own version of &quot;CPAN::Audit::DB&quot;, change its package to CPANSA::DB. The modules are the same otherwise.</p> <h2>LICENSE</h2>
<p>Copyright (C) Viacheslav Tykhanovskyi.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Viacheslav Tykhanovskyi &lt;viacheslav.t@gmail.com&gt;</p> <h2>CREDITS</h2>
<p>Takumi Akiyama (github.com/akiym)</p>
<p>James Raspass (github.com/JRaspass)</p>
<p>MCRayRay (github.com/MCRayRay)</p>
