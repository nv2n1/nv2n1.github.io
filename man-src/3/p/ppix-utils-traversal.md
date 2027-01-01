---
title: "PPIx::Utils::Traversal(3)"
name: "ppix-utils-traversal"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-utils-traversal/"
description: "PPIx::Utils::Traversal – Utility functions for traversing PPI documents"
---

<p>PPIx::Utils::Traversal – Utility functions for traversing PPI documents</p> <h2>SYNOPSIS</h2>
<pre><code>    use PPIx::Utils::Traversal ':all';</code></pre><h2>DESCRIPTION</h2>
<p>This package is a component of PPIx::Utils that contains functions for traversal of PPI documents.</p> <h2>FUNCTIONS</h2>
<p>All functions can be imported by name, or with the tag &quot;:all&quot;.</p> <h3>first_arg</h3>
<pre>    my $first_arg = first_arg($element);
</pre>
<p>Given a PPI::Element that is presumed to be a function call (which is usually a PPI::Token::Word), return the first argument. This is similar of &quot;parse_arg_list&quot; and follows the same logic. Note that for the code:</p>

<pre>    int($x + 0.5)
</pre>
<p>this function will return just the $x, not the whole expression. This is different from the behavior of &quot;parse_arg_list&quot;. Another caveat is:</p>

<pre>    int(($x + $y) + 0.5)
</pre>
<p>which returns &quot;($x + $y)&quot; as a PPI::Structure::List instance.</p> <h3>parse_arg_list</h3>
<pre>    my @args = parse_arg_list($element);
</pre>
<p>Given a PPI::Element that is presumed to be a function call (which is usually a PPI::Token::Word), splits the argument expressions into arrays of tokens. Returns a list containing references to each of those arrays. This is useful because parentheses are optional when calling a function, and PPI parses them very differently. So this method is a poor-man's parse tree of PPI nodes. It's not bullet-proof because it doesn't respect precedence. In general, I don't like the way this function works, so don't count on it to be stable (or even present).</p> <h3>split_nodes_on_comma</h3>
<pre>    my @args = split_nodes_on_comma(@nodes);
</pre>
<p>This has the same return type as &quot;parse_arg_list&quot; but expects to be passed the nodes that represent the interior of a list, like:</p>

<pre>    'foo', 1, 2, 'bar'
</pre> <h3>get_next_element_in_same_simple_statement</h3>
<pre>    my $element = get_next_element_in_same_simple_statement($element);
</pre>
<p>Given a PPI::Element, this subroutine returns the next element in the same simple statement as defined by &quot;is_ppi_simple_statement&quot; in PPIx::Utils::Classification. If no next element can be found, this subroutine simply returns &quot;undef&quot;.</p>
<p>If the $element is undefined or unblessed, we simply return &quot;undef&quot;.</p>
<p>If the $element satisfies &quot;is_ppi_simple_statement&quot; in PPIx::Utils::Classification, we return &quot;undef&quot;, <b>unless</b> it has a parent which is a PPI::Structure::List.</p>
<p>If the $element is the last significant element in its PPI::Node, we replace it with its parent and iterate again.</p>
<p>Otherwise, we return &quot;$element-&gt;snext_sibling()&quot;.</p> <h3>get_previous_module_used_on_same_line</h3>
<pre>    my $element = get_previous_module_used_on_same_line($element);
</pre>
<p>Given a PPI::Element, returns the PPI::Element representing the name of the module included by the previous &quot;use&quot; or &quot;require&quot; on the same line as the $element. If none is found, simply returns &quot;undef&quot;.</p>
<p>For example, with the line</p>

<pre>    use version; our $VERSION = ...;
</pre>
<p>given the PPI::Token::Symbol instance for $VERSION, this will return &quot;version&quot;.</p>
<p>If the given element is in a &quot;use&quot; or &lt;require&gt;, the return is from the previous &quot;use&quot; or &quot;require&quot; on the line, if any.</p> <h3>get_constant_name_elements_from_declaring_statement</h3>
<pre>    my @constants = get_constant_name_elements_from_declaring_statement($statement);
</pre>
<p>Given a PPI::Statement, if the statement is a Readonly, ReadonlyX, or Const::Fast declaration statement or a &quot;use constant&quot;, returns the names of the things being defined.</p>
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
<p>this will return the PPI::Token::Symbol containing '%FOO'.</p> <h3>split_ppi_node_by_namespace</h3>
<pre>    my $subtrees = split_ppi_node_by_namespace($node);
</pre>
<p>Returns the sub-trees for each namespace in the node as a reference to a hash of references to arrays of PPI::Nodes. Say we've got the following code:</p>

<pre>    #!perl
    my $x = blah();
    package Foo;
    my $y = blah_blah();
    {
        say 'Whee!';
        package Bar;
        something();
    }
    thingy();
    package Baz;
    da_da_da();
    package Foo;
    foreach ( blrfl() ) {
        ...
    }
</pre>
<p>Calling this function on a PPI::Document for the above returns a value that looks like this, using multi-line string literals for the actual code parts instead of PPI trees to make this easier to read:</p>

<pre>    {
        main    =&gt; [
            q&lt;
                #!perl
                my $x = blah();
            &gt;,
        ],
        Foo     =&gt; [
            q&lt;
                package Foo;
                my $y = blah_blah();
                {
                    say 'Whee!';
                }
                thingy();
            &gt;,
            q&lt;
                package Foo;
                foreach ( blrfl() ) {
                    ...
                }
            &gt;,
        ],
        Bar     =&gt; [
            q&lt;
                package Bar;
                something();
            &gt;,
        ],
        Baz     =&gt; [
            q&lt;
                package Baz;
                da_da_da();
            &gt;,
        ],
    }
</pre>
<p>Note that the return value contains copies of the original nodes, and not the original nodes themselves due to the need to handle namespaces that are not file-scoped. (Notice how the first element for &quot;Foo&quot; above differs from the original code.)</p> <h2>BUGS</h2>
<p>Report any issues on the public bugtracker.</p> <h2>AUTHOR</h2>
<p>Dan Book &lt;dbook@cpan.org&gt;</p>
<p>Code originally from Perl::Critic::Utils by Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;, Perl::Critic::Utils::PPI and PPIx::Utilities::Node by Elliot Shank &lt;perl@galumph.com&gt;, and PPIx::Utilities::Statement by Thomas R. Wyant, III &lt;wyant@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2005-2011 Imaginative Software Systems, 2007-2011 Elliot Shank, 2009-2010 Thomas R. Wyant, III, 2017 Dan Book.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Utils, Perl::Critic::Utils::PPI, PPIx::Utilities</p>
