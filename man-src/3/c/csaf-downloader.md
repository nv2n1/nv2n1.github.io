---
title: "CSAF::Downloader(3)"
name: "csaf-downloader"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-downloader/"
description: "CSAF::Downloader – Download CSAF documents"
---

<p>CSAF::Downloader – Download CSAF documents</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::Downloader;
    my $downloader = CSAF-&gt;Downloader;
    $downloader-&gt;mirror($url);</code></pre><h2>DESCRIPTION</h2>
<p>CSAF::Downloader allows the download of CSAF documents through &quot;index.txt&quot;, &quot;provider-metadata.json&quot; or a ROLIE feed.</p> <h3>METHODS</h3>
<dl> 
<dt>CSAF::Downloader&gt;new</dt> 
 
<dt>$downloader-&gt;mirror ( $url )</dt> 
<dd>Download all CSAF document using the provided $url.</dd> 
<dt>$downloader-&gt;options</dt> 
<dd>Change the default options for CSAF::Options::Downloader configurator.</dd>
</dl>
<p>Execute the command</p> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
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
