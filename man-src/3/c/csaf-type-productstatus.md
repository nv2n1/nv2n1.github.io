---
title: "CSAF::Type::ProductStatus(3)"
name: "csaf-type-productstatus"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-type-productstatus/"
description: "CSAF::Type::ProductStatus"
---

<p>CSAF::Type::ProductStatus</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::Type::ProductStatus;
    my $type = CSAF::Type::ProductStatus-&gt;new( );</code></pre><h2>DESCRIPTION</h2> <h3>METHODS</h3>
<p>CSAF::Type::ProductStatus inherits all methods from CSAF::Type::Base and implements the following new ones.</p>
<dl> 
<dt>$type-&gt;first_affected</dt> 
 
<dt>$type-&gt;first_fixed</dt> 
 
<dt>$type-&gt;fixed</dt> 
 
<dt>$type-&gt;known_affected</dt> 
 
<dt>$type-&gt;known_not_affected</dt> 
 
<dt>$type-&gt;last_affected</dt> 
 
<dt>$type-&gt;recommended</dt> 
 
<dt>$type-&gt;under_investigation</dt> 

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
