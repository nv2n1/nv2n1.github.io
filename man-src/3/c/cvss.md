---
title: "CVSS(3)"
name: "cvss"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cvss/"
description: "CVSS – Perl extension for CVSS (Common Vulnerability Scoring System) 2.0/3.x/4.0"
---

<p>CVSS – Perl extension for CVSS (Common Vulnerability Scoring System) 2.0/3.x/4.0</p> <h2>SYNOPSIS</h2>
<pre><code>  use CVSS;
  # OO-interface
  # Method 1 - Use params
  $cvss = CVSS-&gt;new(
    version =&gt; '3.1',
    metrics =&gt; {
        AV =&gt; 'A',
        AC =&gt; 'L',
        PR =&gt; 'L',
        UI =&gt; 'R',
        S =&gt; 'U',
        C =&gt; 'H',
        I =&gt; 'H',
        A =&gt; 'H',
    }
  );
  # Method 2 - Decode and parse the vector string
  use CVSS;
  $cvss = CVSS-&gt;from_vector_string('CVSS:3.1/AV:A/AC:L/PR:L/UI:R/S:U/C:H/I:H/A:H');
  say $cvss-&gt;base_score; # 7.4
  # Method 3 - Builder
  use CVSS 
  $cvss = CVSS-&gt;new(version =&gt; '3.1');
  $cvss-&gt;attackVector('ADJACENT_NETWORK');
  $cvss-&gt;attackComplexity('LOW');
  $cvss-&gt;privilegesRequired('LOW');
  $cvss-&gt;userInteraction('REQUIRED');
  $cvss-&gt;scope('UNCHANGED');
  $cvss-&gt;confidentialityImpact('HIGH');
  $cvss-&gt;integrityImpact('HIGH');
  $cvss-&gt;availabilityImpact('HIGH');
  $cvss-&gt;calculate_score;
  # Common methods
  # Convert the CVSS object in "vector string"
  say $cvss; # CVSS:3.1/AV:A/AC:L/PR:L/UI:R/S:U/C:H/I:H/A:H
  # Get metric value
  say $cvss-&gt;AV; # A
  say $cvss-&gt;attackVector; # ADJACENT_NETWORK
  # Get the base score
  say $cvss-&gt;base_score; # 7.4
  # Get all scores
  say Dumper($cvss-&gt;scores);
  # { "base"           =&gt; "7.4",
  #   "exploitability" =&gt; "1.6",
  #   "impact"         =&gt; "5.9" }
  # Get the base severity
  say $cvss-&gt;base_severity # HIGH
  # Convert CVSS in XML in according of CVSS XML Schema Definition
  $xml = $cvss-&gt;to_xml;
  # Convert CVSS in JSON in according of CVSS JSON Schema
  $json = encode_json($cvss);
  # exported functions
  use CVSS qw(decode_cvss encode_cvss)
  $cvss = decode_cvss('CVSS:3.1/AV:A/AC:L/PR:L/UI:R/S:U/C:H/I:H/A:H');
  say $cvss-&gt;base_score;  # 7.4
  $vector_string = encode_cvss(version =&gt; '3.1', metrics =&gt; {...});
  say $cvss_string; # CVSS:3.1/AV:A/AC:L/PR:L/UI:R/S:U/C:H/I:H/A:H</code></pre><h2>DESCRIPTION</h2>
<p>This module calculates the CVSS (Common Vulnerability Scoring System) scores (basic, temporal, and environmental), convert the &quot;vector string&quot; and returns the CVSS object in JSON or XML.</p>
<p>The Common Vulnerability Scoring System (CVSS) provides a way to capture the principal characteristics of a vulnerability and produce a numerical score reflecting its severity. The numerical score can then be translated into a qualitative representation (such as low, medium, high, and critical) to help organizations properly assess and prioritize their vulnerability management processes.</p>
<p>&lt;https://www.first.org/cvss/&gt;</p> <h3>FUNCTIONAL INTERFACE</h3>
<p>They are exported by default:</p>
<dl> 
<dt>$vector_string = encode_cvss(%params)</dt> 
<dd>Converts the given CVSS params to &quot;vector string&quot;. Croaks on error. <p>This function call is functionally identical to:</p>  <pre>    $vector_string = CVSS-&gt;new(%params)-&gt;to_string;
    </pre> </dd> 
<dt>$cvss = decode_cvss($vector_string)</dt> 
<dd>Converts the given &quot;vector string&quot; to CVSS. Croaks on error. <p>This function call is functionally identical to:</p>  <pre>    $cvss = CVSS-&gt;from_vector_string($vector_string);
    </pre> </dd> 
<dt>$xml = cvss_to_xml($vector_string)</dt> 
<dd>Convert the given &quot;vector string&quot; to XML. Croaks on error. <p>This function call is functionally identical to:</p>  <pre>    $xml = $cvss-&gt;to_xml;
    </pre> </dd>
</dl> <h3>OBJECT-ORIENTED INTERFACE</h3>
<dl> 
<dt>$cvss = CVSS-&gt;new(%params)</dt> 
<dd>Creates a new CVSS instance using the provided parameters (<b>version</b>, <b>metric</b> or <b>vector_string</b>) and returns the CVSS subclass that matches the selected CVSS version (2.0, 3.0, 3.1 or 4.0):  <pre>  +--------------+----------+
  | CVSS version | Class    |
  +--------------+----------+
  | 2.0          | CVSS::v2 |
  | 3.0          | CVSS::v3 |
  | 3.1          | CVSS::v3 |
  | 4.0          | CVSS::v4 |
  +--------------+----------+
    </pre> </dd> 
<dt>$cvss = CVSS-&gt;from_vector_string($vector_string);</dt> 
<dd>Converts the given &quot;vector string&quot; to CVSS. Croaks on error</dd>
</dl> <h2>SEE ALSO</h2>
<p>CVSS::Base, CVSS::v2, CVSS::v3, CVSS::v4</p>
<dl> 
<dt>[FIRST] CVSS Data Representations (&lt;https://www.first.org/cvss/data-representations&gt;)</dt> 
 
<dt>[FIRST] CVSS v4.0 Specification (&lt;https://www.first.org/cvss/v4.0/specification-document&gt;)</dt> 
 
<dt>[FIRST] CVSS v3.1 Specification (&lt;https://www.first.org/cvss/v3.1/specification-document&gt;)</dt> 
 
<dt>[FIRST] CVSS v3.0 Specification (&lt;https://www.first.org/cvss/v3.0/specification-document&gt;)</dt> 
 
<dt>[FIRST] CVSS v2.0 Complete Guide (&lt;https://www.first.org/cvss/v2/guide&gt;)</dt> 

</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module is listed in the CVSS v4.0 Frequently Asked Questions by FIRST.Org (Forum of Incident Response and Security Teams) as a community CVSS calculator library.</p>
<p>&lt;https://www.first.org/cvss/v4.0/faq#List-of-Calculator-Libraries&gt;</p> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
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
