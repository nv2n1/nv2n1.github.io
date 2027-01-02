---
title: "CSAF::Type::CVSS3(3)"
name: "csaf-type-cvss3"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-type-cvss3/"
description: "CSAF::Type::CVSS3"
---

<p>CSAF::Type::CVSS3</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::Type::CVSS3;
    my $type = CSAF::Type::CVSS3-&gt;new( );</code></pre><h2>DESCRIPTION</h2>
<p>Common Vulnerability Scoring System (CVSS) version 3.0 and 3.1.</p> <h3>METHODS</h3>
<p>CSAF::Type::CVSS3 inherits all methods from CSAF::Type::Base and implements the following new ones.</p>
<dl> 
<dt>$type-&gt;attackComplexity</dt> 
 
<dt>$type-&gt;attackVector</dt> 
 
<dt>$type-&gt;availabilityImpact</dt> 
 
<dt>$type-&gt;availabilityRequirement</dt> 
 
<dt>$type-&gt;baseScore</dt> 
 
<dt>$type-&gt;baseSeverity</dt> 
 
<dt>$type-&gt;carp</dt> 
 
<dt>$type-&gt;confess</dt> 
 
<dt>$type-&gt;confidentialityImpact</dt> 
 
<dt>$type-&gt;confidentialityRequirement</dt> 
 
<dt>$type-&gt;croak</dt> 
 
<dt>$type-&gt;environmentalScore</dt> 
 
<dt>$type-&gt;environmentalSeverity</dt> 
 
<dt>$type-&gt;exploitCodeMaturity</dt> 
 
<dt>$type-&gt;integrityImpact</dt> 
 
<dt>$type-&gt;integrityRequirement</dt> 
 
<dt>$type-&gt;modifiedAttackComplexity</dt> 
 
<dt>$type-&gt;modifiedAttackVector</dt> 
 
<dt>$type-&gt;modifiedAvailabilityImpact</dt> 
 
<dt>$type-&gt;modifiedConfidentialityImpact</dt> 
 
<dt>$type-&gt;modifiedIntegrityImpact</dt> 
 
<dt>$type-&gt;modifiedPrivilegesRequired</dt> 
 
<dt>$type-&gt;modifiedScope</dt> 
 
<dt>$type-&gt;modifiedUserInteraction</dt> 
 
<dt>$type-&gt;privilegesRequired</dt> 
 
<dt>$type-&gt;remediationLevel</dt> 
 
<dt>$type-&gt;reportConfidence</dt> 
 
<dt>$type-&gt;scope</dt> 
 
<dt>$type-&gt;temporalScore</dt> 
 
<dt>$type-&gt;temporalSeverity</dt> 
 
<dt>$type-&gt;userInteraction</dt> 
 
<dt>$type-&gt;vectorString</dt> 
 
<dt>$type-&gt;version</dt> 

</dl> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/giterlizzi/perl-CSAF/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/giterlizzi/perl-CSAF&gt;</p>

<pre>    git clone https://github.com/giterlizzi/perl-CSAF.git
</pre> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>Giuseppe Di Terlizzi &lt;gdt@cpan.org&gt;</dd>
</dl> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is copyright (c) 2023-2025 by Giuseppe Di Terlizzi.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
