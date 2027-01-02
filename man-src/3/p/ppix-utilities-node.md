---
title: "PPIx::Utilities::Node(3)"
name: "ppix-utilities-node"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-utilities-node/"
description: "PPIx::Utilities::Node – Extensions to PPI::Node."
---

<p>PPIx::Utilities::Node – Extensions to PPI::Node.</p> <h2>VERSION</h2>
<p>This document describes PPIx::Utilities::Node version 1.1.0.</p> <h2>SYNOPSIS</h2>
<pre><code>    use PPIx::Utilities::Node qw&lt; split_ppi_node_by_namespace &gt;;
    my $dom = PPI::Document-&gt;new("...");
    while (
        my ($namespace, $sub_doms) = each split_ppi_node_by_namespace($dom)
    ) {
        foreach my $sub_dom ( @{$sub_doms} ) {
            ...
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is a collection of functions for dealing with PPI::Nodes.</p> <h2>INTERFACE</h2>
<p>Nothing is exported by default.</p> <h3>split_ppi_node_by_namespace($node)</h3>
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
<p>Note that the return value contains copies of the original nodes, and not the original nodes themselves due to the need to handle namespaces that are not file-scoped. (Notice how the first element for &quot;Foo&quot; above differs from the original code.)</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Please report any bugs or feature requests to &quot;bug-ppix-utilities@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>Elliot Shank &quot;&lt;perl@galumph.com&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2009-2010, Elliot Shank &quot;&lt;perl@galumph.com&gt;&quot;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
