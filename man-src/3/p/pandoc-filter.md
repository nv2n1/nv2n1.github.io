---
title: "Pandoc::Filter(3)"
name: "pandoc-filter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pandoc-filter/"
description: "Pandoc::Filter – process Pandoc abstract syntax tree"
---

<p>Pandoc::Filter – process Pandoc abstract syntax tree</p> <h2>SYNOPSIS</h2>
<p>Filter "flatten.pl", adopted from pandoc scripting documentation &lt;http://pandoc.org/scripting.html&gt;, converts level 2+ headers to regular paragraphs:</p><pre><code>    use Pandoc::Filter;
    use Pandoc::Elements;
    pandoc_filter Header =&gt; sub {
        return unless $_-&gt;level &gt;= 2;       # keep
        return Para [ Emph $_-&gt;content ];   # replace
    };</code></pre><p>Apply this filter on a Markdown file like this:</p><pre><code>    pandoc --filter flatten.pl -t markdown &lt; input.md</code></pre><p>See &lt;https://metacpan.org/pod/distribution/Pandoc-Elements/examples/&gt; for more examples of filters.</p><h2>DESCRIPTION</h2>
<p>Pandoc::Filter provides tools to modify the abstract syntax tree (AST) of Pandoc &lt;http://pandoc.org/&gt; documents. See Pandoc::Elements for AST elements that can be modified by filters.</p>
<p>The function interface (see &quot;FUNCTIONS&quot;) directly reads AST and format from STDIN and ARGV and prints the transformed AST to STDOUT.</p>
<p>The object oriented interface (see &quot;METHODS&quot;) requires to:</p>

<pre>    my $filter = Pandoc::Filter-&gt;new( ... );  # create a filter object
    $filter-&gt;apply( $ast, $format );          # pass it an AST for processing
</pre>
<p>If you don't need the &quot;format&quot; parameter, consider using the interface provided by module Pandoc::Walker instead. It can be used both:</p>

<pre>    transform $ast, ...;        # as function
    $ast-&gt;transform( ... );     # or as method
</pre> <h2>ACTIONS</h2>
<p>An action is a code reference that is executed on matching document elements of an AST. The action is passed a reference to the current element, the output format (the empty string by default), and the document metadata (an empty hash by default). The current element is also given in the special variable $_ for convenience.</p>
<p>The action is expected to return an element, an empty array reference, or &quot;undef&quot; to modify, remove, or keep a traversed element in the AST.</p> <h2>METHODS</h2> <h3>new( @actions | %actions )</h3>
<p>Create a new filter object with one or more actions (see &quot;ACTIONS&quot;). If actions are given as hash, key values are used to check which elements to apply for, e.g.</p>

<pre>    Pandoc::Filter-&gt;new(
        Header                 =&gt; sub { ... },
        'Suscript|Superscript' =&gt; sub { ... }
    )
</pre> <h3>apply( $ast [, $format [, $metadata ] ] )</h3>
<p>Apply all actions to a given abstract syntax tree (AST). The AST is modified in place and also returned for convenience. Additional argument format and metadata are also passed to the action function. Metadata is taken from the Document by default (if the AST is a Document root).</p> <h3>action</h3>
<p>Return a code reference to call all actions.</p> <h2>FUNCTIONS</h2>
<p>The following functions are exported by default.</p> <h3>pandoc_filter( @actions | %actions )</h3>
<p>Read a single line of JSON from STDIN, apply actions on the document content and print the resulting AST as single line of JSON. Filter documentation is printed if filter called with command line argument &quot;--help&quot;, &quot;-h&quot;, or &quot;-?&quot;. See Pod::Pandoc for extended ways to process filter documentation.</p> <h2>FILTER MODULES</h2>
<dl> 
<dt>Pandoc::Filter::HeaderIdentifiers</dt> 
 
<dt>Pandoc::Filter::Multifilter</dt> 
 
<dt>Pandoc::Filter::ImagesFromCode</dt> 

</dl> <h2>SEE ALSO</h2>
<p>This module is a port of pandocfilters &lt;https://github.com/jgm/pandocfilters&gt; from Python to modern Perl.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2014- Jakob Voß</p>
<p>GNU General Public License, Version 2</p>
<p>This module is heavily based on Pandoc by John MacFarlane.</p>
