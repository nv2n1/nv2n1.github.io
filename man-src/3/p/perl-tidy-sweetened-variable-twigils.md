---
title: "Perl::Tidy::Sweetened::Variable::Twigils(3)"
name: "perl-tidy-sweetened-variable-twigils"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-tidy-sweetened-variable-twigils/"
description: "Perl::Tidy::Sweetened::Variable::Twigils – Perl::Tidy::Sweetened filter plugin to handle twigls"
---

<p>Perl::Tidy::Sweetened::Variable::Twigils – Perl::Tidy::Sweetened filter plugin to handle twigls</p> <h2>VERSION</h2>
<p>version 1.20</p> <h2>SYNOPSIS</h2>
<pre><code>    our $plugins = Perl::Tidy::Sweetened::Pluggable-&gt;new();
    $plugins-&gt;add_filter(
        Perl::Tidy::Sweetened::Variable::Twigils-&gt;new(
            twigil =&gt; '$!',
            marker =&gt; 'TWG_BANG',
        ) );</code></pre><h2>DESCRIPTION</h2>
<p>This is a Perl::Tidy::Sweetened filter which enables the use of twigils as defined by the Twigils module. New accepts:</p>
<dl> 
<dt>twigil</dt> 
<dd> <pre>    twigil =&gt; '$!'
    </pre> <p>Declares a new twigil. In this case to be used as &quot;$!variable&quot;.</p> </dd> 
<dt>marker</dt> 
<dd> <pre>    marker =&gt; 'TWG_BANG'
    </pre> <p>Provides a text marker to be used to flag the new keywords during &quot;prefilter&quot;. The source code will be filtered prior to formatting by Perl::Tidy such that:</p>  <pre>    $!class_attribute
    </pre> <p>is turned into:</p>  <pre>    $__TWG_BANK_1
    </pre> <p>Then back into the original twigiled variable in the &quot;postfilter&quot;.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Mark Grimes &lt;mgrimes@cpan.org&gt;</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/mvgrimes/Perl-Tidy-Sweetened&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/mvgrimes/Perl-Tidy-Sweetened/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Mark Grimes &lt;mgrimes@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
