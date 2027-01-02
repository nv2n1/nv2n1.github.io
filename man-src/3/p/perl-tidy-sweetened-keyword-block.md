---
title: "Perl::Tidy::Sweetened::Keyword::Block(3)"
name: "perl-tidy-sweetened-keyword-block"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-tidy-sweetened-keyword-block/"
description: "Perl::Tidy::Sweetened::Keyword::Block – Perl::Tidy::Sweetened filter plugin to define new subroutine and class keywords"
---

<p>Perl::Tidy::Sweetened::Keyword::Block – Perl::Tidy::Sweetened filter plugin to define new subroutine and class keywords</p> <h2>VERSION</h2>
<p>version 1.20</p> <h2>SYNOPSIS</h2>
<pre><code>    our $plugins = Perl::Tidy::Sweetened::Pluggable-&gt;new();
    $plugins-&gt;add_filter(
        Perl::Tidy::Sweetened::Keyword::Block-&gt;new(
            keyword     =&gt; 'method',
            marker      =&gt; 'METHOD',
            replacement =&gt; 'sub',
            clauses     =&gt; [ 'PAREN?', '(returns \s* PAREN)?' ],
        ) );</code></pre><h2>DESCRIPTION</h2>
<p>This is a Perl::Tidy::Sweetened filter which enables the definition of arbitrary keywords for subroutines with any number of potential signature definitions. New accepts:</p>
<dl> 
<dt>keyword</dt> 
<dd> <pre>    keyword =&gt; 'method'
    </pre> <p>Declares a new keyword (in this example the &quot;method&quot; keyword).</p> </dd> 
<dt>marker</dt> 
<dd> <pre>    marker =&gt; 'METHOD'
    </pre> <p>Provides a text marker to be used to flag the new keywords during &quot;prefilter&quot;. The source code will be filtered prior to formatting by Perl::Tidy such that:</p>  <pre>    method foo {
    }
    </pre> <p>is turned into:</p>  <pre>    sub foo { # __METHOD 1
    }
    </pre> </dd> 
<dt>replacement</dt> 
<dd> <pre>    replacement =&gt; 'sub'
    </pre> <p>Will convert the keyword to a &quot;sub&quot; as shown above.</p> </dd> 
<dt>clauses</dt> 
<dd> <pre>    clauses =&gt; [ 'PAREN?' ]
    </pre> <p>Provides a list of strings which will be turned into a regex to capture additional clauses. The regex will include the 'xm' flags (so be sure to escape spaces). The clause can be marked optional with '?'. The special text &quot;PAREN&quot; can be used to capture a balanced parenthetical.</p> <p>This example will capture a parameter list enclosed by parenthesis, ie:</p>  <pre>    method foo (Int $i) {
    }
    </pre> <p>No formatting is done on the clauses at this time. The order of declaration is significant.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Mark Grimes &lt;mgrimes@cpan.org&gt;</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/mvgrimes/Perl-Tidy-Sweetened&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/mvgrimes/Perl-Tidy-Sweetened/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Mark Grimes &lt;mgrimes@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
