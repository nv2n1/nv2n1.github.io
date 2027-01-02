---
title: "Template::Alloy::Play(3)"
name: "template-alloy-play"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-alloy-play/"
description: "Template::Alloy::Play – Play role - allows for playing out the AST"
---

<p>Template::Alloy::Play – Play role - allows for playing out the AST</p> <h2>DESCRIPTION</h2>
<p>The Template::Alloy::Play role allows for taking the AST returned by the Parse role, and executes it directly. This is in contrast Template::Alloy::Compile which translates the AST into perl code and then executes the perl code.</p> <h2>ROLE METHODS</h2>
<dl> 
<dt>&quot;play_tree&quot;</dt> 
<dd>Takes the AST output of load_tree and executes it directly. It should be passed an AST tree and an output string reference that the content will be appended to.  <pre>    my $tree = $self-&gt;load_tree('somefile');
    my $out = '';
    $self-&gt;play_tree($tree, \$out);
    </pre> </dd> 
<dt>&quot;play_*&quot;</dt> 
<dd>Methods by these names are used by execute_tree to execute the parsed tree.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Seamons &lt;paul@seamons.com&gt;</p> <h2>LICENSE</h2>
<p>This module may be distributed under the same terms as Perl itself.</p>
