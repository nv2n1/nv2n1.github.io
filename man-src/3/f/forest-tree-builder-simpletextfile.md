---
title: "Forest::Tree::Builder::SimpleTextFile(3)"
name: "forest-tree-builder-simpletextfile"
section: "3"
letter: "f"
url: "/docs/linux/man/3-forest-tree-builder-simpletextfile/"
description: "Forest::Tree::Builder::SimpleTextFile – Parse trees from indented ASCII files"
---

<p>Forest::Tree::Builder::SimpleTextFile – Parse trees from indented ASCII files</p> <h2>SYNOPSIS</h2>
<pre><code>    use Path::Class;
    my $file = file($path);
    my $builder = Forest::Tree::Builder::SimpleTextFile-&gt;new(
        fh =&gt; $file-&gt;openr,
    );
    my $tree = $builder-&gt;tree;</code></pre><h2>DESCRIPTION</h2>
<p>This module replaces Forest::Tree::Reader::SimpleTextFile with a declarative api instead of an imperative one.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>fh</dt> 
<dd>The filehandle to read from. <p>Required.</p> </dd> 
<dt>parser</dt> 
<dd>A coderef that parses a single line from &quot;fh&quot; and returns the node depth and its value. <p>Defaults to space indented text. See also &quot;tab_width&quot;.</p> </dd> 
<dt>tab_width</dt> 
<dd>The indentation level for the default parser. Defaults to 4, which means that four spaces equate to one level of nesting.</dd>
</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2014 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
