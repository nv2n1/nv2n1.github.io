---
title: "CSAF::Validator::MandatoryTests(3)"
name: "csaf-validator-mandatorytests"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-validator-mandatorytests/"
description: "CSAF::Validator::MandatoryTests"
---

<p>CSAF::Validator::MandatoryTests</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::Validator::MandatoryTests;
    my $v = CSAF::Validator::MandatoryTests-&gt;new( csaf =&gt; $csaf );
    $v-&gt;exec_test('6.1.5');
    $v-&gt;TEST_6_1_5;</code></pre><h2>DESCRIPTION</h2>
<p>Mandatory tests MUST NOT fail at a valid CSAF document.</p>

<pre>    6.1.1 Missing Definition of Product ID
    6.1.2 Multiple Definition of Product ID
    6.1.3 Circular Definition of Product ID
    6.1.4 Missing Definition of Product Group ID
    6.1.5 Multiple Definition of Product Group ID
    6.1.6 Contradicting Product Status
    6.1.7 Multiple Scores with same Version per Product
    6.1.8 Invalid CVSS
    6.1.9 Invalid CVSS computation
    6.1.10 Inconsistent CVSS
    6.1.11 CWE
    6.1.12 Language
    6.1.13 PURL
    6.1.14 Sorted Revision History
    6.1.15 Translator
    6.1.16 Latest Document Version
    6.1.17 Document Status Draft
    6.1.18 Released Revision History
    6.1.19 Revision History Entries for Pre-release Versions
    6.1.20 Non-draft Document Version
    6.1.21 Missing Item in Revision History
    6.1.22 Multiple Definition in Revision History
    6.1.23 Multiple Use of Same CVE
    6.1.24 Multiple Definition in Involvements
    6.1.25 Multiple Use of Same Hash Algorithm
    6.1.26 Prohibited Document Category Name
    6.1.27 Profile Tests
        6.1.27.1 Document Notes
        6.1.27.2 Document References
        6.1.27.3 Vulnerabilities
        6.1.27.4 Product Tree
        6.1.27.5 Vulnerability Notes
        6.1.27.6 Product Status
        6.1.27.7 VEX Product Status
        6.1.27.8 Vulnerability ID
        6.1.27.9 Impact Statement
        6.1.27.10 Action Statement
        6.1.27.11 Vulnerabilities
    6.1.28 Translation
    6.1.29 Remediation without Product Reference
    6.1.30 Mixed Integer and Semantic Versioning
    6.1.31 Version Range in Product Version
    6.1.32 Flag without Product Reference
    6.1.33 Multiple Flags with VEX Justification Codes per Product
</pre> <h3>METHODS</h3>
<p>CSAF::Validator::MandatoryTests inherits all methods from CSAF::Validator::Base and implements the following new ones.</p>
<dl> 
<dt>TEST_6_1_1</dt> 
<dd>Missing Definition of Product ID</dd> 
<dt>TEST_6_1_2</dt> 
<dd>Multiple Definition of Product ID</dd> 
<dt>TEST_6_1_3</dt> 
<dd>Circular Definition of Product ID</dd> 
<dt>TEST_6_1_4</dt> 
<dd>Missing Definition of Product Group ID</dd> 
<dt>TEST_6_1_5</dt> 
<dd>Multiple Definition of Product Group ID</dd> 
<dt>TEST_6_1_6</dt> 
<dd>Contradicting Product Status</dd> 
<dt>TEST_6_1_7</dt> 
<dd>Multiple Scores with same Version per Product</dd> 
<dt>TEST_6_1_8</dt> 
<dd>Invalid CVSS</dd> 
<dt>TEST_6_1_9</dt> 
<dd>Invalid CVSS computation</dd> 
<dt>TEST_6_1_10</dt> 
<dd>Inconsistent CVSS</dd> 
<dt>TEST_6_1_11</dt> 
<dd>CWE</dd> 
<dt>TEST_6_1_12</dt> 
<dd>Language</dd> 
<dt>TEST_6_1_13</dt> 
<dd>PURL</dd> 
<dt>TEST_6_1_14</dt> 
<dd>Sorted Revision History</dd> 
<dt>TEST_6_1_15</dt> 
<dd>Translator</dd> 
<dt>TEST_6_1_16</dt> 
<dd>Latest Document Version</dd> 
<dt>TEST_6_1_17</dt> 
<dd>Document Status Draft</dd> 
<dt>TEST_6_1_18</dt> 
<dd>Released Revision History</dd> 
<dt>TEST_6_1_19</dt> 
<dd>Revision History Entries for Pre-release Versions</dd> 
<dt>TEST_6_1_20</dt> 
<dd>Non-draft Document Version</dd> 
<dt>TEST_6_1_21</dt> 
<dd>Missing Item in Revision History</dd> 
<dt>TEST_6_1_22</dt> 
<dd>Multiple Definition in Revision History</dd> 
<dt>TEST_6_1_23</dt> 
<dd>Multiple Use of Same CVE</dd> 
<dt>TEST_6_1_24</dt> 
<dd>Multiple Definition in Involvements</dd> 
<dt>TEST_6_1_25</dt> 
<dd>Multiple Use of Same Hash Algorithm</dd> 
<dt>TEST_6_1_26</dt> 
<dd>Prohibited Document Category Name</dd> 
<dt>TEST_6_1_27_1</dt> 
<dd>Profile Test - Document Notes</dd> 
<dt>TEST_6_1_27_2</dt> 
<dd>Profile Test - Document References</dd> 
<dt>TEST_6_1_27_3</dt> 
<dd>Profile Test - Vulnerabilities</dd> 
<dt>TEST_6_1_27_4</dt> 
<dd>Profile Test - Product Tree</dd> 
<dt>TEST_6_1_27_5</dt> 
<dd>Profile Test - Vulnerability Notes</dd> 
<dt>TEST_6_1_27_6</dt> 
<dd>Profile Test - Product Status</dd> 
<dt>TEST_6_1_27_7</dt> 
<dd>Profile Test - VEX Product Status</dd> 
<dt>TEST_6_1_27_8</dt> 
<dd>Profile Test - Vulnerability ID</dd> 
<dt>TEST_6_1_27_9</dt> 
<dd>Profile Test - Impact Statement</dd> 
<dt>TEST_6_1_27_10</dt> 
<dd>Profile Test - Action Statement</dd> 
<dt>TEST_6_1_27_11</dt> 
<dd>Profile Test - Vulnerabilities</dd> 
<dt>TEST_6_1_28</dt> 
<dd>Translation</dd> 
<dt>TEST_6_1_29</dt> 
<dd>Remediation without Product Reference</dd> 
<dt>TEST_6_1_30</dt> 
<dd>Mixed Integer and Semantic Versioning</dd> 
<dt>TEST_6_1_31</dt> 
<dd>Version Range in Product Version</dd> 
<dt>TEST_6_1_32</dt> 
<dd>Flag without Product Reference</dd> 
<dt>TEST_6_1_33</dt> 
<dd>Multiple Flags with VEX Justification Codes per Product</dd>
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
