---
title: "CSAF::Renderer(3)"
name: "csaf-renderer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-renderer/"
description: "CSAF::Renderer – CSAF Renderer Front-end"
---

<p>CSAF::Renderer – CSAF Renderer Front-end</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::Renderer;
    my $renderer = CSAF::Renderer-&gt;new( csaf =&gt; $csaf );
    my $html = $renderer-&gt;render(format =&gt; 'html');</code></pre><h2>DESCRIPTION</h2> <h3>METHODS</h3>
<p>CSAF::Renderer inherits all methods from CSAF::Renderer::Base and implements the following new ones.</p>
<dl> 
<dt>$renderer-&gt;render ( [%options] )</dt> 
<dd>Render a CSAF document. <p>Available options:</p> </dd>
</dl> <dl> 
<dt>format</dt> 
<dd>Specify the render format (<b>json</b> default, <b>html</b>).</dd>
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
