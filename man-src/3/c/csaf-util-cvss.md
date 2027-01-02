---
title: "CSAF::Util::CVSS(3)"
name: "csaf-util-cvss"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-util-cvss/"
description: "CSAF::Util::CVSS – CVSS utility for CSAF"
---

<p>CSAF::Util::CVSS – CVSS utility for CSAF</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::Util::CVSS qw(decode_cvss_vector_string);
    say Dumper(decode_cvss_vector_string('CVSS:3.1/AV:L/AC:L/PR:N/UI:R/S:U/C:H/I:N/A:L/E:F/RL:O/RC:C'));</code></pre><h2>DESCRIPTION</h2>
<p>CVSS utility for CSAF.</p> <h3>FUNCTIONS</h3>
<dl> 
<dt>decode_cvss_vector_string</dt> 
<dd>Decode the provided CVSS (v2.0 or v3.x) vector string.  <pre>    my $decoded = decode_cvss_vector_string('CVSS:3.1/AV:L/AC:L/PR:N/UI:R/S:U/C:H/I:N/A:L/E:F/RL:O/RC:C');
    say $decoded-&gt;{attackVector}; # LOCAL
    </pre> </dd>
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
