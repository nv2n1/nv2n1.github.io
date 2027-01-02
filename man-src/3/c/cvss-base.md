---
title: "CVSS::Base(3)"
name: "cvss-base"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cvss-base/"
description: "CVSS::Base – Base class for CVSS"
---

<p>CVSS::Base – Base class for CVSS</p> <h2>DESCRIPTION</h2>
<p>These are base class for CVSS::v2, CVSS::v3 and CVSS::v4 classes.</p> <h3>METHODS</h3>
<dl> 
<dt>$cvss-&gt;version</dt> 
<dd>Return the CVSS version.</dd> 
<dt>$cvss-&gt;vector_string</dt> 
<dd>Return the CVSS vector string.</dd> 
<dt>$cvss-&gt;metrics</dt> 
<dd>Return the HASH of CVSS metrics.</dd>
</dl>
<p><i>SCORE &amp; SEVERITY</i></p>
<dl> 
<dt>$cvss-&gt;scores</dt> 
<dd>Return the HASH of calculated score (base, impact, temporal, etc.).  <pre>    $scores = $cvss-&gt;scores;
    say Dumper($scores);
    # { &quot;base&quot;           =&gt; &quot;7.4&quot;,
    #   &quot;exploitability&quot; =&gt; &quot;1.6&quot;,
    #   &quot;impact&quot;         =&gt; &quot;5.9&quot; }
    </pre> </dd> 
<dt>$cvss-&gt;calculate_score</dt> 
<dd>Performs the calculation of the score in accordance with the CVSS specification.</dd> 
<dt>$cvss-&gt;score_to_severity ( $score )</dt> 
<dd>Convert the score in severity</dd> 
<dt>$cvss-&gt;base_score</dt> 
<dd>Return the base score (0 - 10).</dd> 
<dt>$cvss-&gt;base_severity</dt> 
<dd>Return the base severity (LOW, MEDIUM, HIGH or CRITICAL).</dd> 
<dt>$cvss-&gt;temporal_score</dt> 
<dd>Return the temporal score (0 - 10) -- (CVSS 2.0/3.x)</dd> 
<dt>$cvss-&gt;temporal_severity</dt> 
<dd>Return the temporal severity (LOW, MEDIUM, HIGH or CRITICAL) -- (CVSS 2.0/3.x)</dd> 
<dt>$cvss-&gt;environmental_score</dt> 
<dd>Return the environmental score (0 - 10) -- (CVSS 2.0/3.x)</dd> 
<dt>$cvss-&gt;environmental_severity</dt> 
<dd>Return the environmental severity (LOW, MEDIUM, HIGH or CRITICAL) -- (CVSS 2.0/3.x)</dd> 
<dt>$cvss-&gt;impact_score</dt> 
<dd>Return the impact score (0 - 10) -- (CVSS 2.0/3.x)</dd> 
<dt>$cvss-&gt;exploitability_score</dt> 
<dd>Return the exploitability score (0 - 10) -- (CVSS 2.0/3.x)</dd> 
<dt>$cvss-&gt;modified_impact_score</dt> 
<dd>Return the modified impact score (0 - 10) -- (CVSS 2.0/3.x)</dd>
</dl>
<p><i>METRICS</i></p>
<dl> 
<dt>$cvss-&gt;M ( $metric )</dt> 
<dd>Return the metric value (short)  <pre>    say $cvss-&gt;M('AV'); # A
    </pre> </dd> 
<dt>$cvss-&gt;metric ( $metric )</dt> 
<dd>Return the metric value (long)  <pre>    say $cvss-&gt;metric('AV'); # ADJACENT_NETWORK
    </pre> </dd> 
<dt>$cvss-&gt;metric_group_is_set ( $group )</dt> 

</dl>
<p><i>DATA REPRESENTATIONS</i></p>
<dl> 
<dt>$cvss-&gt;to_vector_string</dt> 
<dd>Convert the CVSS object in vector string  <pre>    say $cvss-&gt;to_vector_string; # CVSS:3.1/AV:A/AC:L/PR:L/UI:R/S:U/C:H/I:H/A:H
    # or
    say $cvss; # CVSS:3.1/AV:A/AC:L/PR:L/UI:R/S:U/C:H/I:H/A:H
    </pre> </dd> 
<dt>$cvss-&gt;to_xml</dt> 
<dd>Convert the CVSS object in XML in according of CVSS XML Schema Definition.</dd>
</dl> <ul> <li>https://nvd.nist.gov/schema/cvss-v2_0.2.xsd - XSD for CVSS v2.0</li> <li>https://www.first.org/cvss/cvss-v3.0.xsd - XSD for CVSS v3.0</li> <li>https://www.first.org/cvss/cvss-v3.1.xsd - XSD for CVSS v3.1</li> <li>https://www.first.org/cvss/cvss-v4.0.xsd - XSD for CVSS v4.0</li>
</ul> 
<pre>    say $cvss-&gt;to_xml;
    # &lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;
    # &lt;cvssv3.1 xmlns=&quot;https://www.first.org/cvss/cvss-v3.1.xsd&quot;
    #   xmlns:xsi=&quot;http://www.w3.org/2001/XMLSchema-instance&quot;
    #   xsi:schemaLocation=&quot;https://www.first.org/cvss/cvss-v3.1.xsd https://www.first.org/cvss/cvss-v3.1.xsd&quot;
    #   &gt;
    # 
    #   &lt;base_metrics&gt;
    #     &lt;attack-vector&gt;ADJACENT_NETWORK&lt;/attack-vector&gt;
    #     &lt;attack-complexity&gt;LOW&lt;/attack-complexity&gt;
    #     &lt;privileges-required&gt;LOW&lt;/privileges-required&gt;
    #     &lt;user-interaction&gt;REQUIRED&lt;/user-interaction&gt;
    #     &lt;scope&gt;UNCHANGED&lt;/scope&gt;
    #     &lt;confidentiality-impact&gt;HIGH&lt;/confidentiality-impact&gt;
    #     &lt;integrity-impact&gt;HIGH&lt;/integrity-impact&gt;
    #     &lt;availability-impact&gt;HIGH&lt;/availability-impact&gt;
    #     &lt;base-score&gt;7.4&lt;/base-score&gt;
    #     &lt;base-severity&gt;HIGH&lt;/base-severity&gt;
    #   &lt;/base_metrics&gt;
    # 
    # &lt;/cvssv3.1&gt;
</pre> <dl> 
<dt>$cvss-&gt;TO_JSON</dt> 
<dd>Helper method for JSON modules (JSON, JSON::PP, JSON::XS, Mojo::JSON, etc). <p>Convert the CVSS object in JSON format in according of CVSS JSON Schema.</p> </dd>
</dl> <ul> <li>https://www.first.org/cvss/cvss-v2.0.json - JSON Schema for CVSS v2.0.</li> <li>https://www.first.org/cvss/cvss-v3.0.json - JSON Schema for CVSS v3.0.</li> <li>https://www.first.org/cvss/cvss-v3.1.json - JSON Schema for CVSS v3.1.</li> <li>https://www.first.org/cvss/cvss-v4.0.json - JSON Schema for CVSS v4.0.</li>
</ul> 
<pre>    use Mojo::JSON qw(encode_json);
    say encode_json($cvss);
    # {
    #    &quot;attackComplexity&quot; : &quot;LOW&quot;,
    #    &quot;attackVector&quot; : &quot;ADJACENT_NETWORK&quot;,
    #    &quot;availabilityImpact&quot; : &quot;HIGH&quot;,
    #    &quot;baseScore&quot; : 7.4,
    #    &quot;baseSeverity&quot; : &quot;HIGH&quot;,
    #    &quot;confidentialityImpact&quot; : &quot;HIGH&quot;,
    #    &quot;integrityImpact&quot; : &quot;HIGH&quot;,
    #    &quot;privilegesRequired&quot; : &quot;LOW&quot;,
    #    &quot;scope&quot; : &quot;UNCHANGED&quot;,
    #    &quot;userInteraction&quot; : &quot;REQUIRED&quot;,
    #    &quot;vectorString&quot; : &quot;CVSS:3.1/AV:A/AC:L/PR:L/UI:R/S:U/C:H/I:H/A:H&quot;,
    #    &quot;version&quot; : &quot;3.1&quot;
    # }
</pre> <h3>CONSTANTS</h3>
<dl> 
<dt>$cvss-&gt;ATTRIBUTES</dt> 
<dd>Returns the HASH of all metrics in &quot;{ &quot;JSON name&quot; =&gt; &quot;metric&quot;, ... }&quot; format.</dd> 
<dt>$cvss-&gt;METRIC_GROUPS</dt> 
<dd>Returns the HASH of the metric group (base, environmental, temporal, etc.) and its metrics.</dd> 
<dt>$cvss-&gt;METRIC_NAMES</dt> 
<dd>Returns the HASH of the names of all metric values.</dd> 
<dt>$cvss-&gt;METRIC_VALUES</dt> 
<dd>Returns the HASH of all metric values.</dd> 
<dt>$cvss-&gt;NOT_DEFINED_VALUE</dt> 
<dd>Returns the NOT_DEFINED vector value (&quot;ND&quot; or &quot;X&quot;).</dd> 
<dt>$cvss-&gt;SCORE_SEVERITY</dt> 
<dd>Returns the HASH of &quot;{ severity =&gt; { min =&gt; score, max =&gt; score }, ... }&quot; used by &quot;score_to_severity&quot;.</dd> 
<dt>$cvss-&gt;VECTOR_STRING_REGEX</dt> 
<dd>Return the Vector String REGEX.</dd>
</dl> <h2>SEE ALSO</h2>
<p>CVSS::v2, CVSS::v3, CVSS::v4</p> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/giterlizzi/perl-CVSS/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/giterlizzi/perl-CVSS&gt;</p>

<pre>    git clone https://github.com/giterlizzi/perl-CVSS.git
</pre> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>Giuseppe Di Terlizzi &lt;gdt@cpan.org&gt;</dd>
</dl> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is copyright (c) 2023-2025 by Giuseppe Di Terlizzi.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
