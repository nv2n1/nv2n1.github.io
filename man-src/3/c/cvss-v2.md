---
title: "CVSS::v2(3)"
name: "cvss-v2"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cvss-v2/"
description: "CVSS::v2 – Parse and calculate CVSS v2.0 scores"
---

<p>CVSS::v2 – Parse and calculate CVSS v2.0 scores</p> <h2>SYNOPSIS</h2>
<pre><code>    use CVSS::v2;
    my $cvss = CVSS::v2-&gt;from_vector_string('AV:N/AC:L/Au:N/C:N/I:N/A:C');
    say $cvss-&gt;AV; # N
    say $cvss-&gt;accessVector; # NETWORK</code></pre><h2>DESCRIPTION</h2>
<p>The Common Vulnerability Scoring System (CVSS) provides an open framework for communicating the characteristics and impacts of IT vulnerabilities. CVSS consists of 3 groups: Base, Temporal and Environmental. Each group produces a numeric score ranging from 0 to 10, and a Vector, a compressed textual representation that reflects the values used to derive the score. The Base group represents the intrinsic qualities of a vulnerability. The Temporal group reflects the characteristics of a vulnerability that change over time. The Environmental group represents the characteristics of a vulnerability that are unique to any user's environment. CVSS enables IT managers, vulnerability bulletin providers, security vendors, application vendors and researchers to all benefit by adopting this common language of scoring IT vulnerabilities.</p>
<p>&lt;https://www.first.org/cvss/v2/guide&gt;</p> <h3>METHODS</h3>
<p>CVSS::v2 inherits all methods from CVSS::Base and implements the following new ones.</p>
<dl> 
<dt>$cvss-weight ( $metric )</dt> 
<dd>Return the weight of provided metric.</dd> 
<dt>$cvss-&gt;W ( $metric )</dt> 
<dd>Alias of &quot;weight&quot;.</dd>
</dl>
<p><i>BASE METRICS</i></p>
<dl> 
<dt>$cvss-&gt;AV | $cvss-&gt;accessVector</dt> 
 
<dt>$cvss-&gt;AC | $cvss-&gt;accessComplexity</dt> 
 
<dt>$cvss-&gt;Au | $cvss-&gt;authentication</dt> 
 
<dt>$cvss-&gt;C | $cvss-&gt;confidentialityImpact</dt> 
 
<dt>$cvss-&gt;I | $cvss-&gt;integrityImpact</dt> 
 
<dt>$cvss-&gt;A | $cvss-&gt;availabilityImpact</dt> 

</dl>
<p><i>TEMPORAL METRICS</i></p>
<dl> 
<dt>$cvss-&gt;E | $cvss-&gt;exploitability</dt> 
 
<dt>$cvss-&gt;RL | $cvss-&gt;remediationLevel</dt> 
 
<dt>$cvss-&gt;RC | $cvss-&gt;reportConfidence</dt> 

</dl>
<p><i>ENVIRONMENTAL METRICS</i></p>
<dl> 
<dt>$cvss-&gt;CDP | $cvss-&gt;collateralDamagePotential</dt> 
 
<dt>$cvss-&gt;TD | $cvss-&gt;targetDistribution</dt> 
 
<dt>$cvss-&gt;CR | $cvss-&gt;confidentialityRequirement</dt> 
 
<dt>$cvss-&gt;IR | $cvss-&gt;integrityRequirement</dt> 
 
<dt>$cvss-&gt;AR | $cvss-&gt;availabilityRequirement</dt> 

</dl> <h2>SEE ALSO</h2>
<p>CVSS, CVSS::v3, CVSS::v4</p>
<dl> 
<dt>[FIRST] CVSS Data Representations (&lt;https://www.first.org/cvss/data-representations&gt;)</dt> 
 
<dt>[FIRST] CVSS v2.0 Complete Guide (&lt;https://www.first.org/cvss/v2/guide&gt;)</dt> 

</dl> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/giterlizzi/perl-CVSS/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/giterlizzi/perl-CVSS&gt;</p>

<pre>    git clone https://github.com/giterlizzi/perl-CVSS.git
</pre> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>Giuseppe Di Terlizzi &lt;gdt@cpan.org&gt;</dd>
</dl> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is copyright (c) 2023-2026 by Giuseppe Di Terlizzi.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
