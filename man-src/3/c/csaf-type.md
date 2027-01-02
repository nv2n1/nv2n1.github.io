---
title: "CSAF::Type(3)"
name: "csaf-type"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-type/"
description: "CSAF::Type – Wrapper for all CSAF document types"
---

<p>CSAF::Type – Wrapper for all CSAF document types</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::Type;
    CSAF::Type-&gt;name(
        reference =&gt; {
            url      =&gt; 'https://www.cve.org/CVERecord?id=CVE-2022-43634',
            summary  =&gt; 'CVE-2022-43634',
            category =&gt; 'external'
        }
    );
    CSAF::Type-&gt;new(
        name  =&gt; 'reference',
        value =&gt; {
            url      =&gt; 'https://www.cve.org/CVERecord?id=CVE-2022-43634',
            summary  =&gt; 'CVE-2022-43634',
            category =&gt; 'external'
        }
    );</code></pre><h2>DESCRIPTION</h2> <h3>METHODS</h3>
<dl> 
<dt>new ( name =&gt; $name, value =&gt; $value )</dt> 
<dd>Load and return the <b>CSAF::Type::*</b> class provided in <b>name</b>.  <pre>    CSAF::Type-&gt;new(
        name  =&gt; 'reference',
        value =&gt; {
            url      =&gt; 'https://www.cve.org/CVERecord?id=CVE-2022-43634',
            summary  =&gt; 'CVE-2022-43634',
            category =&gt; 'external'
        }
    );
    </pre> </dd> 
<dt>name ( $type =&gt; $value )</dt> 
<dd>Load and return the <b>CSAF::Type::*</b> class.  <pre>    CSAF::Type-&gt;name(
        reference =&gt; {
            url      =&gt; 'https://www.cve.org/CVERecord?id=CVE-2022-43634',
            summary  =&gt; 'CVE-2022-43634',
            category =&gt; 'external'
        }
    );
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
