---
title: "CPAN::Audit::Filter(3)"
name: "cpan-audit-filter"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-audit-filter/"
description: "CPAN::Audit::Filter – manage the reports / CVEs to ignore"
---

<p>CPAN::Audit::Filter – manage the reports / CVEs to ignore</p> <h2>SYNOPSIS</h2>
<pre><code>        use CPAN::Audit::Filter;
        my $filter = CPAN::Audit::Filter-&gt;new( exclude =&gt; $array_ref );
        my $query = CPAN::Audit::Query-&gt;new(...);
        my $advisories = $query-&gt;advisories_for( $distname, $version_range );
        foreach my $advisory ( $advisories-&gt;@* ) {
                next if $filter-&gt;excludes($advisory);
                ...
        }</code></pre><h2>DESCRIPTION</h2> <h3>Class methods</h3>
<dl> 
<dt>•</dt> 
<dd>new( exclude =&gt; ARRAYREF ) <p>The values in the array ref for &quot;exclude&quot; are uppercased before they are stored.</p> </dd>
</dl> <h3>Instance methods</h3>
<ul> <li>excludes( $advisory ) <p>Returns true if this instance excludes either the ID or any of the CVEs for ADVISORY, a hash as returned by CPAN::Audit::Query. This hash has these keys:</p>  <pre>        id       - a string, such as Some-Module-001
        cves - an array reference of CVE strings, such as CVE-2022-001
    </pre> <p>The values extracted from the hash are uppercased before use.</p> </li> <li>ignored_count <p>Return the count of the advisories that were ignored. Each ID or CVE value only counts once.</p> </li>
</ul> <h2>LICENSE</h2>
<p>Copyright (C) 2022 Graham TerMarsch</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
