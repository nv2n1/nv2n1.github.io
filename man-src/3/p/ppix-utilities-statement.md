---
title: "PPIx::Utilities::Statement(3)"
name: "ppix-utilities-statement"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-utilities-statement/"
description: "PPIx::Utilities::Statement – Extensions to PPI::Statement."
---

<p>PPIx::Utilities::Statement – Extensions to PPI::Statement.</p> <h2>VERSION</h2>
<p>This document describes PPIx::Utilities::Statement version 1.1.0.</p> <h2>SYNOPSIS</h2>
<pre><code>    use PPI::Document qw&lt; &gt;;
    use PPIx::Utilities::Statement qw&lt;
        get_constant_name_elements_from_declaring_statement
    &gt;;
    my $document = PPI::Document-&gt;new(\'Readonly::Scalar my $THINGY =&gt; 47.2;');
    # Returns the PPI::Token::Symbol for "$THINGY".
    my ($constant) = get_constant_name_elements_from_declaring_statement(
        $document-&gt;schild(0)
    );</code></pre><h2>DESCRIPTION</h2>
<p>This is a collection of functions for dealing with PPI::Statements.</p> <h2>INTERFACE</h2>
<p>Nothing is exported by default.</p> <h3>&quot;get_constant_name_elements_from_declaring_statement($statement)&quot;</h3>
<p>Given a PPI::Statement, if the statement is a Readonly or Const::Fast declaration statement or a &quot;use constant&quot;, returns the names of the things being defined.</p>
<p>Given</p>

<pre>    use constant 1.16 FOO =&gt; 'bar';
</pre>
<p>this will return the PPI::Token::Word containing 'FOO'. Given</p>

<pre>    use constant 1.16 { FOO =&gt; 'bar', 'BAZ' =&gt; 'burfle' };
</pre>
<p>this will return a list of the PPI::Tokens containing 'FOO' and 'BAZ'. Similarly, given</p>

<pre>    Readonly::Hash my %FOO =&gt; ( bar =&gt; 'baz' );
</pre>
<p>or</p>

<pre>    const my %FOO =&gt; ( bar =&gt; 'baz' );
</pre>
<p>this will return the PPI::Token::Symbol containing '%FOO'.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Please report any bugs or feature requests to &quot;bug-ppix-utilities@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III &quot;&lt;wyant at cpan dot org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2009-2010 Thomas R. Wyant, III. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
