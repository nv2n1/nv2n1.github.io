---
title: "CSAF::Options::ROLIE(3)"
name: "csaf-options-rolie"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-options-rolie/"
description: "CSAF::Options::ROLIE – CSAF::ROLIE::Feed configurator"
---

<p>CSAF::Options::ROLIE – CSAF::ROLIE::Feed configurator</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::Options::ROLIE;
    my $options = CSAF::Options::ROLIE-&gt;new( );
    $options-&gt;options-&gt;configure(
        feed_id    =&gt; 'acme-csaf-feed-tlp-white',
        feed_title =&gt; 'ACME Security Advisory CSAF feed (TLP:WHITE)'
        base_url   =&gt; 'https://security.acme.tld/advisories/csaf'
    );</code></pre><h2>DESCRIPTION</h2>
<p>CSAF::Options::ROLIE is a configurator of CSAF::ROLIE::Feed.</p> <h3>METHODS</h3>
<p>CSAF::Options::ROLIE inherits all methods from CSAF::Util::Options.</p> <h3>ATTRIBUTES</h3>
<dl> 
<dt>csaf_directory</dt> 
<dd>CSAF documents base directory.</dd> 
<dt>base_url</dt> 
<dd>The base URL for ROLIE feed (default &quot;https://psirt.domain.tld/advisories/csaf&quot;).</dd> 
<dt>feed_filename</dt> 
<dd>ROLIE feed filename (default &quot;csaf-feed-tlp-white.json&quot;).</dd> 
<dt>feed_id</dt> 
<dd>ROLIE feed ID (default &quot;csaf-feed-tlp-white&quot; or &quot;csaf-feed-tlp- + tlp_label&quot;).</dd> 
<dt>feed_link</dt> 
<dd>ROLIE feed link (default &quot;[ rel =&quot; 'self', href =&gt; feed_url ]&gt;)</dd> 
<dt>feed_title</dt> 
<dd>ROLIE feed title (default &quot;CSAF feed (TLP:WHITE)&quot; or &quot;CSAF feed (TLP: + tlp_white + )&quot;).</dd> 
<dt>feed_url</dt> 
<dd>ROLIE feed URL (default &quot;base_url + feed_filename&quot;)</dd> 
<dt>tlp_label</dt> 
<dd>TLP (Traffic Light Protocol) label (default &quot;WHITE&quot;).</dd>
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
