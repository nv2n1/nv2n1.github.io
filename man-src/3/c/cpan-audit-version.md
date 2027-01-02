---
title: "CPAN::Audit::Version(3)"
name: "cpan-audit-version"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-audit-version/"
description: "CPAN::Audit::Version – the infrastructure to compare versions and version ranges"
---

<p>CPAN::Audit::Version – the infrastructure to compare versions and version ranges</p> <h2>SYNOPSIS</h2>
<pre><code>        use CPAN::Audit::Version;
        my $cav = CPAN::Audit::Version-&gt;new;
        $cav-&gt;in_range( $version, $range );</code></pre><h2>DESCRIPTION</h2> <h3>Class methods</h3>
<dl> 
<dt>•</dt> 
<dd>new <p>Create a new object. This ignores all arguments.</p> </dd>
</dl> <h3>Instance methods</h3>
<ul> <li>affected_versions( ARRAY_REF, RANGE ) <p>Given an array reference of versions, return a list of all of the versions in ARRAY_REF that are in RANGE. This is really a filter on ARRAY_REF using the values for which &quot;in_range&quot; returns true.</p>  <pre>        my @matching = $cav-&gt;affected_versions( \@versions, $range );
    </pre> </li> <li>in_range( VERSION, RANGE ) <p>Returns true if VERSION is contained in RANGE, and false otherwise. VERSION is any sort of Perl, such as 1.23 or 1.2.3. The RANGE is a comma-separated list of range specifications using the comparators &quot;&lt;&quot;, &quot;&lt;=&quot;, &quot;==&quot;, &quot;&gt;&quot;, &quot;&gt;=&quot;, or &quot;!=&quot;. For example, &quot;&gt;=1.23,&lt;1.45&quot;, &quot;==1.23&quot;, or &quot;&gt;1.23&quot;.</p>  <pre>        my $version = 5.67;
        my $range = '&gt;=5,&lt;6'; # so, all the versions in 5.x
        if( $cav-&gt;in_range( $version, $range ) ) {
                say &quot;$version is within $range&quot;;
                }
        else {
                say &quot;$version is not within $range&quot;;
        }
    </pre> </li>
</ul> <h2>LICENSE</h2>
<p>Copyright (C) Viacheslav Tykhanovskyi.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Viacheslav Tykhanovskyi &lt;viacheslav.t@gmail.com&gt;</p>
