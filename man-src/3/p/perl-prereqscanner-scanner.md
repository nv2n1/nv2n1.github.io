---
title: "Perl::PrereqScanner::Scanner(3)"
name: "perl-prereqscanner-scanner"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-prereqscanner-scanner/"
description: "Perl::PrereqScanner::Scanner – something that scans for prereqs in a Perl document"
---

<p>Perl::PrereqScanner::Scanner – something that scans for prereqs in a Perl document</p> <h2>VERSION</h2>
<p>version 1.100</p> <h2>DESCRIPTION</h2>
<p>This is a role to be composed into classes that will act as scanners plugged into a Perl::PrereqScanner object.</p>
<p>These classes must provide a &quot;scan_for_prereqs&quot; method, which will be called like this:</p>

<pre>  $scanner-&gt;scan_for_prereqs($ppi_doc, $version_requirements);
</pre>
<p>The scanner should alter the CPAN::Meta::Requirements object to reflect its findings about the PPI document.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHORS</h2>
<ul> <li>Jerome Quelin</li> <li>Ricardo Signes &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
