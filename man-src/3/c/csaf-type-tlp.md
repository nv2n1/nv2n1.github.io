---
title: "CSAF::Type::TLP(3)"
name: "csaf-type-tlp"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-type-tlp/"
description: "CSAF::Type::TLP"
---

<p>CSAF::Type::TLP</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::Type::TLP;
    my $type = CSAF::Type::TLP-&gt;new( );</code></pre><h2>DESCRIPTION</h2>
<p>Traffic Light Protocol (TLP) (CSAF::Type::TLP) with the mandatory property Label (&quot;label&quot;) and the optional property URL (&quot;url&quot;) provides details about the TLP classification of the document.</p> <h3>METHODS</h3>
<p>CSAF::Type::TLP inherits all methods from CSAF::Type::Base and implements the following new ones.</p>
<dl> 
<dt>$type-&gt;label</dt> 
<dd>The &quot;label&quot; provides the TLP label of the document.  <pre>    $csaf-&gt;document-&gt;distribution-&gt;tlp-&gt;label('AMBER');
    </pre> <p>Valid values are:</p>  <pre>    AMBER
    GREEN
    RED
    WHITE
    </pre> </dd> 
<dt>$type-&gt;url</dt> 
<dd>The &quot;url&quot; provides a URL where to find the textual description of the TLP version which is used in this document.  <pre>    $csaf-&gt;document-&gt;distribution-&gt;tpl-&gt;url('https://www.us-cert.gov/tlp');
    $csaf-&gt;document-&gt;distribution-&gt;tpl-&gt;url('https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Kritis/Merkblatt_TLP.pdf');
    </pre> <p>The default value is the URL to the definition by FIRST:</p>  <pre>    https://www.first.org/tlp/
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
