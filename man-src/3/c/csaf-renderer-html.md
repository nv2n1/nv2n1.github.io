---
title: "CSAF::Renderer::HTML(3)"
name: "csaf-renderer-html"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-renderer-html/"
description: "CSAF::Renderer::HTML – Render a CSAF document in HTML"
---

<p>CSAF::Renderer::HTML – Render a CSAF document in HTML</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::Renderer::HTML;
    my $renderer = CSAF::Renderer::HTML-&gt;new( csaf =&gt; $csaf );
    my $html = $renderer-&gt;render;</code></pre><h2>DESCRIPTION</h2> <h3>METHODS</h3>
<p>CSAF::Renderer::HTML inherits all methods from CSAF::Renderer::Base and implements the following new ones.</p>
<dl> 
<dt>$renderer-&gt;render ( [%options] )</dt> 
<dd>Render a CSAF document in HTML format using Template Toolkit. <p>Available options:</p> </dd>
</dl> <dl> 
<dt>vars</dt> 
<dd>Optional variables for Template Toolkit.</dd> 
<dt>template</dt> 
<dd>Use an alternative template</dd>
</dl>  <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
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
