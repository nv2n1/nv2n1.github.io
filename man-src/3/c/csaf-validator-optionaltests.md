---
title: "CSAF::Validator::OptionalTests(3)"
name: "csaf-validator-optionaltests"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-validator-optionaltests/"
description: "CSAF::Validator::OptionalTests"
---

<p>CSAF::Validator::OptionalTests</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::Validator::OptionalTests;
    my $v = CSAF::Validator::OptionalTests-&gt;new( csaf =&gt; $csaf );
    $v-&gt;exec_test('6.2.2');
    $v-&gt;TEST_6_2_2;</code></pre><h2>DESCRIPTION</h2>
<p>Optional tests SHOULD NOT fail at a valid CSAF document without a good reason. Failing such a test does not make the CSAF document invalid. These tests may include information about features which are still supported but expected to be deprecated in a future version of CSAF.</p>

<pre>    6.2.1 Unused Definition of Product ID (*)
    6.2.2 Missing Remediation
    6.2.3 Missing Score
    6.2.4 Build Metadata in Revision History
    6.2.5 Older Initial Release Date than Revision History
    6.2.6 Older Current Release Date than Revision History
    6.2.7 Missing Date in Involvements
    6.2.8 Use of MD5 as the only Hash Algorithm
    6.2.9 Use of SHA-1 as the only Hash Algorithm
    6.2.10 Missing TLP label
    6.2.11 Missing Canonical URL
    6.2.12 Missing Document Language
    6.2.13 Sorting (*)
    6.2.14 Use of Private Language
    6.2.15 Use of Default Language
    6.2.16 Missing Product Identification Helper
    6.2.17 CVE in field IDs
    6.2.18 Product Version Range without vers
    6.2.19 CVSS for Fixed Products
    6.2.20 Additional Properties (**)
</pre>
<p>(*) actually not tested in this CSAF distribution.</p>
<p>(**) tested in CSAF::Parser</p> <h3>METHODS</h3>
<p>CSAF::Validator::OptionalTests inherits all methods from CSAF::Validator::Base and implements the following new ones.</p>
<dl> 
<dt>TEST_6_2_1</dt> 
<dd>Unused Definition of Product ID</dd> 
<dt>TEST_6_2_2</dt> 
<dd>Missing Remediation</dd> 
<dt>TEST_6_2_3</dt> 
<dd>Missing Score</dd> 
<dt>TEST_6_2_4</dt> 
<dd>Build Metadata in Revision History</dd> 
<dt>TEST_6_2_5</dt> 
<dd>Older Initial Release Date than Revision History</dd> 
<dt>TEST_6_2_6</dt> 
<dd>Older Current Release Date than Revision History</dd> 
<dt>TEST_6_2_7</dt> 
<dd>Missing Date in Involvements</dd> 
<dt>TEST_6_2_8</dt> 
<dd>Use of MD5 as the only Hash Algorithm</dd> 
<dt>TEST_6_2_9</dt> 
<dd>Use of SHA-1 as the only Hash Algorithm</dd> 
<dt>TEST_6_2_10</dt> 
<dd>Missing TLP label</dd> 
<dt>TEST_6_2_11</dt> 
<dd>Missing Canonical URL</dd> 
<dt>TEST_6_2_12</dt> 
<dd>Missing Document Language</dd> 
<dt>TEST_6_2_13</dt> 
<dd>Sorting</dd> 
<dt>TEST_6_2_14</dt> 
<dd>Use of Private Language</dd> 
<dt>TEST_6_2_15</dt> 
<dd>Use of Default Language</dd> 
<dt>TEST_6_2_16</dt> 
<dd>Missing Product Identification Helper</dd> 
<dt>TEST_6_2_17</dt> 
<dd>CVE in field IDs</dd> 
<dt>TEST_6_2_18</dt> 
<dd>Product Version Range without vers</dd> 
<dt>TEST_6_2_19</dt> 
<dd>CVSS for Fixed Products</dd> 
<dt>TEST_6_2_20</dt> 
<dd>Additional Properties <p>Tested in CSAF::Parser</p> </dd>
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
