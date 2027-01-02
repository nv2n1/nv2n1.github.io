---
title: "Forest::Tree::Builder(3)"
name: "forest-tree-builder"
section: "3"
letter: "f"
url: "/docs/linux/man/3-forest-tree-builder/"
description: "Forest::Tree::Builder – An abstract role for bottom up tree reader"
---

<p>Forest::Tree::Builder – An abstract role for bottom up tree reader</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyBuilder;
    use Moose;
    with qw(Forest::Tree::Builder);
    # implement required builder:
    sub _build_subtrees {
        return [
            $self-&gt;create_new_subtree( ... ), # probably a recursive process
        ];
    }
    my $builder = MyBuilder-&gt;new(
        tree_class =&gt; ...,
        ...
    );
    my $tree = $builder-&gt;tree;</code></pre><h2>DESCRIPTION</h2>
<p>Forest::Tree::Builder replaces Forest::Tree::Loader and Forest::Tree::Reader with a bottom up construction approach, which is also suitable for constructing Forest::Tree::Pure derived trees without excessive cloning.</p>
<p>It provides a declarative API instead of an imperative one, where &quot;tree&quot; is lazily constructed on the first use, instead of being constructed immediately and &quot;filled in&quot; by the &quot;load&quot; method.</p> <h2>METHODS</h2>
<dl> 
<dt>create_new_subtree</dt> 
<dd>Implemented by Forest::Tree::Constructor</dd> 
<dt>_build_tree</dt> 
<dd>Constructs a root node by using the top level &quot;subtrees&quot; list as the children.</dd> 
<dt>_build_subtrees</dt> 
<dd>Build the subtrees. <p>Abstract method that should return an array ref of Forest::Tree::Pure derived objects.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Forest::Tree::Builder::SimpleTextFile</p> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2014 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
