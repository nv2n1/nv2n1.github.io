---
title: "CVSS::v3(3)"
name: "cvss-v3"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cvss-v3/"
description: "CVSS::v3 – Parse and calculate CVSS v3.x scores"
---

<p>CVSS::v3 – Parse and calculate CVSS v3.x scores</p> <h2>SYNOPSIS</h2>
<pre><code>    use CVSS::v3;
    my $cvss = CVSS::v3-&gt;from_vector_string('CVSS:3.1/AV:A/AC:L/PR:L/UI:R/S:U/C:H/I:H/A:H');
    say $cvss-&gt;AV; # A
    say $cvss-&gt;attackVector; # ADJACENT_NETWORK</code></pre><h2>DESCRIPTION</h2>
<p>The Common Vulnerability Scoring System (CVSS) is an open framework for communicating the characteristics and severity of software vulnerabilities. CVSS consists of three metric groups: Base, Temporal, and Environmental. The Base group represents the intrinsic qualities of a vulnerability that are constant over time and across user environments, the Temporal group reflects the characteristics of a vulnerability that change over time, and the Environmental group represents the characteristics of a vulnerability that are unique to a user's environment. The Base metrics produce a score ranging from 0 to 10, which can then be modified by scoring the Temporal and Environmental metrics. A CVSS score is also represented as a vector string, a compressed textual representation of the values used to derive the score.</p>
<p>&lt;https://www.first.org/cvss/v3.1/specification-document&gt; &lt;https://www.first.org/cvss/v3.0/specification-document&gt;</p> <h3>METHODS</h3>
<p>CVSS::v3 inherits all methods from CVSS::Base and implements the following new ones.</p>
<p><i>BASE METRICS</i></p>
<dl> 
<dt>$cvss-&gt;AV | $cvss-&gt;attackVector</dt> 
 
<dt>$cvss-&gt;AC | $cvss-&gt;attackComplexity</dt> 
 
<dt>$cvss-&gt;PR | $cvss-&gt;privilegesRequired</dt> 
 
<dt>$cvss-&gt;UI | $cvss-&gt;userInteraction</dt> 
 
<dt>$cvss-&gt;S | $cvss-&gt;scope</dt> 
 
<dt>$cvss-&gt;C | $cvss-&gt;confidentialityImpact</dt> 
 
<dt>$cvss-&gt;I | $cvss-&gt;integrityImpact</dt> 
 
<dt>$cvss-&gt;A | $cvss-&gt;availabilityImpact</dt> 

</dl>
<p><i>TEMPORAL METRICS</i></p>
<dl> 
<dt>$cvss-&gt;E | $cvss-&gt;exploitCodeMaturity</dt> 
 
<dt>$cvss-&gt;RL | $cvss-&gt;remediationLevel</dt> 
 
<dt>$cvss-&gt;RC | $cvss-&gt;reportConfidence</dt> 

</dl>
<p><i>ENVIROMENTAL METRICS</i></p>
<dl> 
<dt>$cvss-&gt;CR | $cvss-&gt;confidentialityRequirement</dt> 
 
<dt>$cvss-&gt;IR | $cvss-&gt;integrityRequirement</dt> 
 
<dt>$cvss-&gt;AR | $cvss-&gt;availabilityRequirement</dt> 
 
<dt>$cvss-&gt;MAV | $cvss-&gt;modifiedAttackVector</dt> 
 
<dt>$cvss-&gt;MAC | $cvss-&gt;modifiedAttackComplexity</dt> 
 
<dt>$cvss-&gt;MPR | $cvss-&gt;modifiedPrivilegesRequired</dt> 
 
<dt>$cvss-&gt;MUI | $cvss-&gt;modifiedUserInteraction</dt> 
 
<dt>$cvss-&gt;MS | $cvss-&gt;modifiedScope</dt> 
 
<dt>$cvss-&gt;MC | $cvss-&gt;modifiedConfidentialityImpact</dt> 
 
<dt>$cvss-&gt;MI | $cvss-&gt;modifiedIntegrityImpact</dt> 
 
<dt>$cvss-&gt;MA | $cvss-&gt;modifiedAvailabilityImpact</dt> 

</dl> <h2>SEE ALSO</h2>
<p>CVSS, CVSS::v2, CVSS::v4</p>
<dl> 
<dt>[FIRST] CVSS Data Representations (&lt;https://www.first.org/cvss/data-representations&gt;)</dt> 
 
<dt>[FIRST] CVSS v3.1 Specification (&lt;https://www.first.org/cvss/v3.1/specification-document&gt;)</dt> 
 
<dt>[FIRST] CVSS v3.0 Specification (&lt;https://www.first.org/cvss/v3.0/specification-document&gt;)</dt> 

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
