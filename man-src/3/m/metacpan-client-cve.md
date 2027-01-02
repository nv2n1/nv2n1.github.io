---
title: "MetaCPAN::Client::Cve(3)"
name: "metacpan-client-cve"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metacpan-client-cve/"
description: "MetaCPAN::Client::Cve – A CVE data object"
---

<p>MetaCPAN::Client::Cve – A CVE data object</p> <h2>VERSION</h2>
<p>version 2.044000</p> <h2>SYNOPSIS</h2>
<pre><code>    my $cve = $mcpan-&gt;cve('CPANSA-DBD-SQLite-2019-5018');</code></pre><h2>DESCRIPTION</h2>
<p>A MetaCPAN CVE entity object.</p> <h2>ATTRIBUTES</h2> <h3>cpansa_id</h3>
<p>Returns the CPAN Security Advisory Database id</p> <h3>description</h3>
<p>The CVE description</p> <h3>distribution</h3>
<p>The CPAN distribution</p> <h3>reported</h3>
<p>The reporting date of the CVE</p> <h3>severity</h3>
<p>The severity of the CVE</p> <h3>affected_versions</h3>
<p>Ranges of CPAN affected versions</p> <h3>cves</h3>
<p>List of CVEs</p> <h3>references</h3>
<p>List of references (URLs)</p> <h3>releases</h3>
<p>List of CPAN releases</p> <h3>versions</h3>
<p>Extracted list of existing CPAN releases</p> <h2>AUTHORS</h2>
<ul> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li> <li>Mickey Nasriachi &lt;mickey@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Sawyer X.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
