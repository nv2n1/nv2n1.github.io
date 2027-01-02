---
title: "CSAF::Validator::Message(3)"
name: "csaf-validator-message"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-validator-message/"
description: "CSAF::Validator::Message – Validator Message"
---

<p>CSAF::Validator::Message – Validator Message</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::Validator::Message;
    my $message = CSAF::Validator::Message-&gt;new(
        type     =&gt; 'info',
        category =&gt; 'MY-CATEGORY',
        message  =&gt; 'Test message',
        path     =&gt; '/document',
        code     =&gt; '200'
    );
    say $message; # [info] /document: Test message (200 - MY-CATEGORY)</code></pre><h2>DESCRIPTION</h2>
<p>Message class for CSAF::Validator.</p> <h3>PROPERTIES</h3>
<dl> 
<dt>message</dt> 
 
<dt>code</dt> 
 
<dt>path</dt> 
 
<dt>type</dt> 
 
<dt>category</dt> 

</dl> <h3>METHODS</h3>
<dl> 
<dt>to_string</dt> 
 
<dt>TO_JSON</dt> 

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
