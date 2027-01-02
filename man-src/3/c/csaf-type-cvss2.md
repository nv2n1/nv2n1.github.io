---
title: "CSAF::Type::CVSS2(3)"
name: "csaf-type-cvss2"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-type-cvss2/"
description: "CSAF::Type::CVSS2"
---

<p>CSAF::Type::CVSS2</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::Type::CVSS2;
    my $type = CSAF::Type::CVSS2-&gt;new( );</code></pre><h2>DESCRIPTION</h2>
<p>Common Vulnerability Scoring System (CVSS) version 2.0.</p> <h3>METHODS</h3>
<p>CSAF::Type::CVSS2 inherits all methods from CSAF::Type::Base and implements the following new ones.</p>
<dl> 
<dt>$type-&gt;accessComplexity</dt> 
 
<dt>$type-&gt;accessVector</dt> 
 
<dt>$type-&gt;authentication</dt> 
 
<dt>$type-&gt;availabilityImpact</dt> 
 
<dt>$type-&gt;availabilityRequirement</dt> 
 
<dt>$type-&gt;baseScore</dt> 
 
<dt>$type-&gt;collateralDamagePotential</dt> 
 
<dt>$type-&gt;confidentialityImpact</dt> 
 
<dt>$type-&gt;confidentialityRequirement</dt> 
 
<dt>$type-&gt;environmentalScore</dt> 
 
<dt>$type-&gt;exploitability</dt> 
 
<dt>$type-&gt;integrityImpact</dt> 
 
<dt>$type-&gt;integrityRequirement</dt> 
 
<dt>$type-&gt;remediationLevel</dt> 
 
<dt>$type-&gt;reportConfidence</dt> 
 
<dt>$type-&gt;targetDistribution</dt> 
 
<dt>$type-&gt;temporalScore</dt> 
 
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
