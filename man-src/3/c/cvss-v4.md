---
title: "CVSS::v4(3)"
name: "cvss-v4"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cvss-v4/"
description: "CVSS::v4 – Parse and calculate CVSS v4.0 scores"
---

<p>CVSS::v4 – Parse and calculate CVSS v4.0 scores</p> <h2>SYNOPSIS</h2>
<pre><code>    use CVSS::v4;
    my $cvss = CVSS::v4-&gt;from_vector_string('CVSS:4.0/AV:L/AC:H/AT:N/PR:L/UI:N/VC:L/VI:H/VA:H/SC:N/SI:N/SA:N');
    say $cvss-&gt;AV; # L
    say $cvss-&gt;attackVector; # LOCAL</code></pre><h2>DESCRIPTION</h2>
<p>The Common Vulnerability Scoring System (CVSS) is an open framework for communicating the characteristics and severity of software vulnerabilities. CVSS consists of four metric groups: Base, Threat, Environmental, and Supplemental. The Base group represents the intrinsic qualities of a vulnerability that are constant over time and across user environments, the Threat group reflects the characteristics of a vulnerability that change over time, and the Environmental group represents the characteristics of a vulnerability that are unique to a user's environment. Base metric values are combined with default values that assume the highest severity for Threat and Environmental metrics to produce a score ranging from 0 to 10. To further refine a resulting severity score, Threat and Environmental metrics can then be amended based on applicable threat intelligence and environmental considerations. Supplemental metrics do not modify the final score, and are used as additional insight into the characteristics of a vulnerability. A CVSS vector string consists of a compressed textual representation of the values used to derive the score.</p>
<p>&lt;https://www.first.org/cvss/v4.0/specification-document&gt;</p> <h3>METHODS</h3>
<p>CVSS::v4 inherits all methods from CVSS::Base and implements the following new ones.</p>
<dl> 
<dt>$cvss-&gt;macro_vector</dt> 
<dd>Calculate the macro vector.</dd> 
<dt>$cvss-&gt;exploitability</dt> 
<dd>Return the Exploitability severity.</dd> 
<dt>$cvss-&gt;complexity</dt> 
<dd>Return the Complexity severity.</dd> 
<dt>$cvss-&gt;vulnerable_system</dt> 
<dd>Return the Vulnerable System severity.</dd> 
<dt>$cvss-&gt;subsequent_system</dt> 
<dd>Return the Subsequent System severity.</dd> 
<dt>$cvss-&gt;exploitation</dt> 
<dd>Return the Exploitation severity.</dd> 
<dt>$cvss-&gt;security_requirements</dt> 
<dd>Return the Security Requirements severity.</dd>
</dl>
<p><i>BASE METRICS</i></p>
<dl> 
<dt>$cvss-&gt;AV | $cvss-&gt;attackVector</dt> 
 
<dt>$cvss-&gt;AC | $cvss-&gt;attackComplexity</dt> 
 
<dt>$cvss-&gt;AT | $cvss-&gt;attackRequirements</dt> 
 
<dt>$cvss-&gt;PR | $cvss-&gt;privilegesRequired</dt> 
 
<dt>$cvss-&gt;UI | $cvss-&gt;userInteraction</dt> 
 
<dt>$cvss-&gt;VC | $cvss-&gt;vulnConfidentialityImpact</dt> 
 
<dt>$cvss-&gt;VI | $cvss-&gt;vulnIntegrityImpact</dt> 
 
<dt>$cvss-&gt;VA | $cvss-&gt;vulnAvailabilityImpact</dt> 
 
<dt>$cvss-&gt;SC | $cvss-&gt;subConfidentialityImpact</dt> 
 
<dt>$cvss-&gt;SI | $cvss-&gt;subIntegrityImpact</dt> 
 
<dt>$cvss-&gt;SA | $cvss-&gt;subAvailabilityImpact</dt> 

</dl>
<p><i>THREAT METRICS</i></p>
<dl> 
<dt>$cvss-&gt;E | $cvss-&gt;exploitMaturity</dt> 

</dl>
<p><i>ENVIRONMENTAL METRICS</i></p>
<dl> 
<dt>$cvss-&gt;CR | $cvss-&gt;confidentialityRequirement</dt> 
 
<dt>$cvss-&gt;IR | $cvss-&gt;integrityRequirement</dt> 
 
<dt>$cvss-&gt;AR | $cvss-&gt;availabilityRequirement</dt> 
 
<dt>$cvss-&gt;MAV | $cvss-&gt;modifiedAttackVector</dt> 
 
<dt>$cvss-&gt;MAC | $cvss-&gt;modifiedAttackComplexity</dt> 
 
<dt>$cvss-&gt;MAT | $cvss-&gt;modifiedAttackRequirements</dt> 
 
<dt>$cvss-&gt;MPR | $cvss-&gt;modifiedPrivilegesRequired</dt> 
 
<dt>$cvss-&gt;MUI | $cvss-&gt;modifiedUserInteraction</dt> 
 
<dt>$cvss-&gt;MVC | $cvss-&gt;modifiedVulnConfidentialityImpact</dt> 
 
<dt>$cvss-&gt;MVI | $cvss-&gt;modifiedVulnIntegrityImpact</dt> 
 
<dt>$cvss-&gt;MVA | $cvss-&gt;modifiedVulnAvailabilityImpact</dt> 
 
<dt>$cvss-&gt;MSC | $cvss-&gt;modifiedSubConfidentialityImpact</dt> 
 
<dt>$cvss-&gt;MSI | $cvss-&gt;modifiedSubIntegrityImpact</dt> 
 
<dt>$cvss-&gt;MSA | $cvss-&gt;modifiedSubAvailabilityImpact</dt> 

</dl>
<p><i>SUPPLEMENTAL METRICS</i></p>
<dl> 
<dt>$cvss-&gt;S | $cvss-&gt;Safety</dt> 
 
<dt>$cvss-&gt;AU | $cvss-&gt;Automatable</dt> 
 
<dt>$cvss-&gt;R | $cvss-&gt;Recovery</dt> 
 
<dt>$cvss-&gt;V | $cvss-&gt;valueDensity</dt> 
 
<dt>$cvss-&gt;RE | $cvss-&gt;vulnerabilityResponseEffort</dt> 
 
<dt>$cvss-&gt;U | $cvss-&gt;providerUrgency</dt> 

</dl> <h2>SEE ALSO</h2>
<p>CVSS, CVSS::v2, CVSS::v3</p>
<dl> 
<dt>[FIRST] CVSS Data Representations (&lt;https://www.first.org/cvss/data-representations&gt;)</dt> 
 
<dt>[FIRST] CVSS v4.0 Specification (&lt;https://www.first.org/cvss/v4.0/specification-document&gt;)</dt> 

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
