---
title: "Pandoc::Walker(3)"
name: "pandoc-walker"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pandoc-walker/"
description: "Pandoc::Walker – utility functions to process Pandoc documents"
---

<p>Pandoc::Walker – utility functions to process Pandoc documents</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pandoc::Walker;
    use Pandoc::Elements qw(pandoc_json);
    my $ast = pandoc_json(&lt;&gt;);
    # extract all links and image URLs
    my $links = query $ast, 'Link|Image' =&gt; sub { $_-&gt;url };
    # print all links and image URLs
    walk $ast, 'Link|Image' =&gt; sub { say $_-&gt;url };
    # remove all links
    transform $ast, sub {
        return ($_-&gt;name eq 'Link' ? [] : ());
    };
    # replace all links by their link text angle brackets
    use Pandoc::Elements 'Str';
    transform $ast, Link =&gt; sub {
        return (Str " &lt; ", $_-&gt;content-&gt;[0], Str " &gt; ");
    };</code></pre><h2>DESCRIPTION</h2>
<p>This module provides utility functions to traverse the abstract syntax tree (AST) of a pandoc document (see Pandoc::Elements for documentation of AST elements).</p>
<p>Document elements are passed to action functions by reference, so <i>don't</i> <i>shoot yourself in the foot</i> by trying to directly modify the element. Traversing a single element is not reliable neither, so put the element in an array reference if needed. For instance to replace links in headers only by their link text content:</p>

<pre>    transform $ast, Header =&gt; sub {
        transform [ $_[0] ], Link =&gt; sub { # make an array
            return $_[0]-&gt;content;         # is an array
        };
    };
</pre>
<p>See also Pandoc::Filter for an object oriented interface to transformations.</p> <h2>FUNCTIONS</h2> <h3>action ( [ $selector =&gt; ] $code [, @arguments ] )</h3> <h3>action ( { $selector =&gt; $code, ... } [, @arguments ] )</h3>
<p>Return an an action function to process document elements.</p> <h3>walk( $ast, ... )</h3>
<p>Walks an abstract syntax tree and calls an action on every element or every element of given name(s). Additional arguments are also passed to the action.</p>
<p>If and only if the action function returns &quot;\undef&quot; the current element is not traversed further.</p>
<p>See also function &quot;pandoc_walk&quot; exported by Pandoc::Filter.</p> <h3>query( $ast, ... )</h3>
<p>Walks an abstract syntax tree and applies one or multiple query functions to extract results. The query function is expected to return a list or &quot;\undef&quot;. The combined query result is returned as array reference. For instance the &quot;string&quot; method of Pandoc::Elements is implemented as following:</p>

<pre>    join '', @{
        query( $ast, {
            'Str|Code|Math'   =&gt; sub { $_-&gt;content },
            'LineBreak|Space' =&gt; sub { ' ' }
        } );
</pre> <h3>transform( $ast, ... )</h3>
<p>Walks an abstract syntax tree and applies an action on every element, or every element of given name(s), to either keep it (if the action returns &quot;undef&quot; or &quot;\undef&quot;), remove it (if it returns an empty array reference), or replace it with one or more elements (returned by array reference or as single value).</p>
<p>See also function &quot;pandoc_filter&quot; exported by Pandoc::Filter.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2014- Jakob Voß</p>
<p>GNU General Public License, Version 2</p>
<p>This module is heavily based on Pandoc by John MacFarlane.</p> <h2>SEE ALSO</h2>
<p>Haskell module Text.Pandoc.Walk &lt;http://hackage.haskell.org/package/pandoc-types/docs/Text-Pandoc-Walk.html&gt; for the original.</p>
