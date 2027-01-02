---
title: "CSAF::Options::Downloader(3)"
name: "csaf-options-downloader"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-options-downloader/"
description: "CSAF::Options::Downloader – CSAF::Downloader configurator"
---

<p>CSAF::Options::Downloader – CSAF::Downloader configurator</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::Options::Downloader;
    my $options = CSAF::Options::Downloader-&gt;new( );
    $options-&gt;configure(
        url             =&gt; 'https://security.acme.tld/advisories/csaf/index.txt',
        insecure        =&gt; 1,
        directory       =&gt; './csaf-acme-advisories',
        include_pattern =&gt; qr{acme-sa-2024-\d+\.json}
    );</code></pre><h2>DESCRIPTION</h2>
<p>CSAF::Options::Downloader is a configurator of CSAF::Downloader.</p> <h3>METHODS</h3>
<p>CSAF::Options::Downloader inherits all methods from CSAF::Util::Options.</p> <h3>ATTRIBUTES</h3>
<dl> 
<dt>directory</dt> 
 
<dt>exclude_pattern</dt> 
 
<dt>include_pattern</dt> 
 
<dt>insecure</dt> 
 
<dt>integrity_check</dt> 
 
<dt>parallel_downloads</dt> 
 
<dt>signature_check</dt> 
 
<dt>url</dt> 
 
<dt>validate</dt> 
 
<dt>after_date</dt> 
 
<dt>before_date</dt> 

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
