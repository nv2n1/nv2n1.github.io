---
title: "HTML::FormFu::Deflator(3)"
name: "html-formfu-deflator"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-deflator/"
description: "HTML::FormFu::Deflator – Deflator Base Class"
---

<p>HTML::FormFu::Deflator – Deflator Base Class</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    my $deflator = $form-&gt;deflator( $type, @names );</code></pre><h2>DESCRIPTION</h2>
<p>Deflator Base Class.</p> <h2>METHODS</h2> <h3>names</h3>
<p>Arguments: @names</p>
<p>Return Value: @names</p>
<p>Contains names of params to deflator.</p> <h3>process</h3>
<p>Arguments: $form_result, \%params</p> <h2>CORE DEFLATORS</h2>
<dl> 
<dt>HTML::FormFu::Deflator::CompoundDateTime</dt> 
 
<dt>HTML::FormFu::Deflator::CompoundSplit</dt> 
 
<dt>HTML::FormFu::Deflator::FormatNumber</dt> 
 
<dt>HTML::FormFu::Deflator::PathClassFile</dt> 
 
<dt>HTML::FormFu::Deflator::Strftime</dt> 

</dl> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
