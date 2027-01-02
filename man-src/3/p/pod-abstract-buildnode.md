---
title: "Pod::Abstract::BuildNode(3)"
name: "pod-abstract-buildnode"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-abstract-buildnode/"
description: "Pod::Abstract::BuildNode – Build new nodes for use in Pod::Abstract."
---

<p>Pod::Abstract::BuildNode – Build new nodes for use in Pod::Abstract.</p> <h2>SYNOPSIS</h2>
<pre><code> use Pod::Abstract::BuildNode qw(node nodes); # shorthand
 my $root_doc = node-&gt;root;
 for(my $i = 1; $i &lt; 10; $i ++) {
    $root_doc-&gt;push(node-&gt;head1("Heading number $i"));
 }
 print $root_doc-&gt;pod;</code></pre><h2>DESCRIPTION</h2>
<p>For building a new Pod::Abstract document, or adding nodes to an existing one. This provides easy methods to generate correctly set nodes for most common Pod::Abstract elements.</p> <h2>NOTES</h2>
<p>Pod::Abstract::BuildNode can export two functions, &quot;node&quot; and &quot;nodes&quot;. These are constant functions to provide a shorthand so instead of writing:</p>

<pre> use Pod::Abstract::BuildNode;
 # ...
 my @nodes = Pod::Abstract::BuildNode-&gt;from_pod( $pod );
</pre>
<p>You can instead write:</p>

<pre> use Pod::Abstract::BuildNode qw(node nodes);
 # ...
 my @nodes = nodes-&gt;from_pod($pod);
</pre>
<p>Which is more readable, and less typing. &quot;node&quot; and &quot;nodes&quot; are both synonyms of &quot;Pod::Abstract::BuildNode&quot;.</p>
<p>This shorthand form is shown in all the method examples below. All methods operate on the class.</p> <h2>METHODS</h2> <h3>from_pod</h3>
<pre> my @nodes = nodes-&gt;from_pod($pod_text);
</pre>
<p>Given some literal Pod text, generate a full subtree of nodes. The returned array is all of the top level nodes. The full document tree will be populated under the returned nodes.</p> <h3>root</h3>
<pre> my $root = node-&gt;root;
</pre>
<p>Generate a root node. A root node generates no output, and is used to hold a document tree. Use this to make a new document.</p> <h3>begin</h3>
<pre> my $begin_block = node-&gt;begin($command);
</pre>
<p>Generates a begin/end block. Nodes nested inside the begin node will appear between the begin/end.</p>
<p>Note that there is no corresponding &quot;end&quot; method - the end command belongs to it's corresponding begin.</p> <h3>for</h3>
<pre> my $for = node-&gt;for('overlay from &lt;class&gt;');
</pre>
<p>Create a =for node. The argument is the literal body of the for node, no parsing will be performed.</p> <h3>paragraph</h3>
<pre> my $para = node-&gt;paragraph('Pod text');
</pre>
<p>Generates a Pod paragraph, possibly containing interior sequences. The argument will be parsed as Pod, and will generate text and sequence nodes inside the paragraph.</p> <h3>verbatim</h3>
<pre> my $v = node-&gt;verbatim($text);
</pre>
<p>Add the given text as a verbatim node to the document. All lines in the fiven $text will be indented by one space to ensure they are treated as verbatim.</p> <h3>heading</h3>
<pre> my $head2 = node-&gt;heading(2, $heading);
</pre>
<p>Generate a heading node at the given level. Nodes that &quot;belong&quot; in the heading's section should be nested in the heading node. The $heading text will be parsed for interior sequences.</p> <h3>head1</h3>
<pre> node-&gt;head1($heading);
</pre> <h3>head2</h3>
<pre> node-&gt;head2($heading);
</pre> <h3>head3</h3>
<pre> node-&gt;head3($heading);
</pre> <h3>head4</h3>
<pre> node-&gt;head4($heading);
</pre> <h3>over</h3>
<pre> my $list = node-&gt;over([$num]);
</pre>
<p>Generates an over/back block, to contain list items. The optional parameter $num specifies the number of spaces to indent by. Note that the back node is part of the over, there is no separate back method.</p> <h3>link</h3>
<pre> my $link = node-&gt;link('Pod::Abstract');
</pre>
<p>Generates an inline link. This will nest the passed link text only.</p>
<p>There's special inline parsing for Perl POD links, which is not handled by this method.</p> <h3>item</h3>
<pre> my $item = node-&gt;item('*');
</pre>
<p>Generates an item with the specified label. To fill in the text of the item, nest paragraphs into the item. Items should be contained in over nodes.</p> <h3>text</h3>
<pre> my $text = node-&gt;text('Literal text');
</pre>
<p>Generates a literal text node. You generally <b>do not</b> want this, you probably want a paragraph. Use this if you want to, for example, append a word at the end of a paragraph.</p> <h3>pod</h3>
<pre> my $n = node-&gt;pod;
</pre>
<p>Generates an &quot;=pod&quot; command. Can be useful to force pod mode at the end of cut nodes.</p>
<p>Do not confuse with &quot;from_pod&quot;!</p> <h3>cut</h3>
<pre> my $cut = node-&gt;cut;
</pre>
<p>Generates an explicit &quot;=cut&quot; command.</p> <h2>AUTHOR</h2>
<p>Ben Lilburne &lt;bnej80@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2025 Ben Lilburne</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
