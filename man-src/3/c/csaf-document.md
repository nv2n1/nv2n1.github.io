---
title: "CSAF::Document(3)"
name: "csaf-document"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-document/"
description: "CSAF::Document – CSAF Document"
---

<p>CSAF::Document – CSAF Document</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::Document;
    my $csaf = CSAF::Document-&gt;new;
    $csaf-&gt;document-&gt;title('Base CSAF Document');
    $csaf-&gt;document-&gt;category('csaf_security_advisory');
    $csaf-&gt;document-&gt;publisher(
        category  =&gt; 'vendor',
        name      =&gt; 'CSAF',
        namespace =&gt; 'https://csaf.io'
    );
    my $tracking = $csaf-&gt;document-&gt;tracking(
        id                   =&gt; 'CSAF:2024-001',
        status               =&gt; 'final',
        version              =&gt; '1.0.0',
        initial_release_date =&gt; 'now',
        current_release_date =&gt; 'now'
    );
    $tracking-&gt;revision_history-&gt;add(
        date    =&gt; 'now',
        summary =&gt; 'First release',
        number  =&gt; '1'
    );</code></pre><h2>DESCRIPTION</h2>
<p>The Common Security Advisory Framework (CSAF) Version 2.0 is the definitive reference for the language which supports creation, update, and interoperable exchange of security advisories as structured information on products, vulnerabilities and the status of impact and remediation among interested parties.</p>
<p>&lt;https://docs.oasis-open.org/csaf/csaf/v2.0/os/csaf-v2.0-os.html&gt;</p> <h3>CSAF PROPERTIES</h3>
<dl> 
<dt>document</dt> 
<dd>Return CSAF::Type::Document.</dd> 
<dt>product_tree</dt> 
<dd>Return CSAF::Type::ProductTree.</dd> 
<dt>vulnerabilities</dt> 
<dd>Return CSAF::Type::Vulnerabilities.</dd>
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
