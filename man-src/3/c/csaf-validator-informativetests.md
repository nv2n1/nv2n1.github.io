---
title: "CSAF::Validator::InformativeTests(3)"
name: "csaf-validator-informativetests"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-validator-informativetests/"
description: "CSAF::Validator::InformativeTests"
---

<p>CSAF::Validator::InformativeTests</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::Validator::InformativeTests;
    my $v = CSAF::Validator::InformativeTests-&gt;new( csaf =&gt; $csaf );
    $v-&gt;exec_test('6.3.11');
    $v-&gt;TEST_6_3_11;</code></pre><h2>DESCRIPTION</h2>
<p>Informative tests provide insights in common mistakes and bad practices. They MAY fail at a valid CSAF document. It is up to the issuing party to decide whether this was an intended behavior and can be ignore or should be treated.</p>

<pre>    6.3.1 Use of CVSS v2 as the only Scoring System
    6.3.2 Use of CVSS v3.0
    6.3.3 Missing CVE
    6.3.4 Missing CWE
    6.3.5 Use of Short Hash
    6.3.6 Use of non-self referencing URLs Failing to Resolve (*)
    6.3.7 Use of self referencing URLs Failing to Resolve (*)
    6.3.8 Spell check (*)
    6.3.9 Branch Categories
    6.3.10 Usage of Product Version Range
    6.3.11 Usage of V as Version Indicator
</pre>
<p>(*) actually not tested in this CSAF distribution.</p> <h3>METHODS</h3>
<p>CSAF::Validator::InformativeTests inherits all methods from CSAF::Validator::Base and implements the following new ones.</p>
<dl> 
<dt>TEST_6_3_1</dt> 
<dd>Use of CVSS v2 as the only Scoring System</dd> 
<dt>TEST_6_3_2</dt> 
<dd>Use of CVSS v3_0</dd> 
<dt>TEST_6_3_3</dt> 
<dd>Missing CVE</dd> 
<dt>TEST_6_3_4</dt> 
<dd>Missing CWE</dd> 
<dt>TEST_6_3_5</dt> 
<dd>Use of Short Hash</dd> 
<dt>TEST_6_3_6</dt> 
<dd>Use of non-self referencing URLs Failing to Resolve</dd> 
<dt>TEST_6_3_7</dt> 
<dd>Use of self referencing URLs Failing to Resolve</dd> 
<dt>TEST_6_3_8</dt> 
<dd>Spell check (*)</dd> 
<dt>TEST_6_3_9</dt> 
<dd>Branch Categories</dd> 
<dt>TEST_6_3_10</dt> 
<dd>Usage of Product Version Range</dd> 
<dt>TEST_6_3_11</dt> 
<dd>Usage of V as Version Indicator</dd>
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
