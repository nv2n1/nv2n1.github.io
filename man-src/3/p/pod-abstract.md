---
title: "Pod::Abstract(3)"
name: "pod-abstract"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-abstract/"
description: "Pod::Abstract – Abstract document tree for Perl POD documents"
---

<p>Pod::Abstract – Abstract document tree for Perl POD documents</p> <h2>SYNOPSIS</h2>
<pre><code> use Pod::Abstract;
 use Pod::Abstract::BuildNode qw(node);
 # Get all the first level headings, and put them in a verbatim block
 # at the start of the document
 my $pa = Pod::Abstract-&gt;load_filehandle(\*STDIN);
 my @headings = $pa-&gt;select('/head1@heading');
 my @headings_text = map { $_-&gt;pod } @headings;
 my $headings_node = node-&gt;verbatim(join "\n",@headings_text);
 $pa-&gt;unshift( node-&gt;cut );
 $pa-&gt;unshift( $headings_node );
 $pa-&gt;unshift( node-&gt;pod );
 print $pa-&gt;pod;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Pod::Abstract&quot; provides a means to load a POD document without direct reference to it's syntax, and perform manipulations on the abstract syntax tree.</p>
<p>This can be used to support additional features for POD, to format output, to compile into alternative formats, etc.</p>
<p>POD documents are not a natural tree, but do have a logical nesting structure. &quot;Pod::Abstract&quot; makes this explicit - &quot;=head*&quot; commands create nested sections, =over and =back create nested lists, etc.</p>
<p>The &quot;paf summary&quot; command provides easy visualisation of the created tree.</p> <h3>USAGE</h3>
<p>&quot;Pod::Abstract&quot; allows easy manipulation and traversal of POD or Perl files containing POD, without having to manually do any string manipulation.</p>
<p>It allows you to easily write formatters, filters, test scripts, etc for POD.</p>
<p>&quot;Pod::Abstract&quot; is based on the standard Pod::Parser module.</p> <h3>PROCESSING MODEL</h3>
<p>&quot;Pod::Abstract&quot; allows documents to be loaded, decorated, and manupulated in multiple steps. It can also make generating a POD formatter very simple. You can easily add features to an existing POD formatter, since any POD abstract object can be written out as a POD document.</p>
<p>Rather than write or fork a whole translator, a single inline &quot;decorator&quot; can be added.</p>
<p>The &quot;paf&quot; utility provides a good starting point, which also allows you to hook in to an existing filter/transform library. Add a &quot;Pod::Abstract::Filter&quot; class to the namespace and it should start working as a &quot;paf&quot; command.</p> <h3>EXAMPLE</h3>
<p>Suppose you are frustrated by the verbose list syntax used by regular POD. You might reasonably want to define a simplified list format for your own use, except POD formatters won't support it.</p>
<p>With Pod::Abstract you can write an inline filter to convert:</p>

<pre> * item 1
 * item 2
 * item 3
</pre>
<p>into:</p>

<pre> =over
 =item *
 item 1
 =item *
 item 2
 =item *
 item 3
 =back
</pre>
<p>This transformation can be performed on the document tree. If your formatter does not use Pod::Abstract, you can pipe out POD and use a regular formatter. If your formatter supports Pod::Abstract, you can feed in the syntax tree without having to re-serialise and parse the document.</p>
<p>The source document is still valid Pod, you aren't breaking compatibility with regular perldoc just by making Pod::Abstract transformations.</p> <h3>POD SUPPORT</h3>
<p>&quot;Pod::Abstract&quot; supports all POD rules defined in perlpodspec.</p> <h2>COMPONENTS</h2>
<p>Pod::Abstract is comprised of:</p>
<ul> <li>The parser, which loads a document tree. <p>e.g:</p>  <pre> my $pa = Pod::Abstract-&gt;load_filehandle(\*STDIN);
    </pre> </li> <li>The document tree, returned from the parser. The root node ($pa above) represents the whole document. Calling <b>-&gt;pod</b> on the root node will give you back your original document. <p>Note the document includes &quot;#cut&quot; nodes, which are generally the Perl code - the parts that aren't POD. These will be included in the output of <b>-&gt;pod</b> unless you remove them, so you can modify a Perl module as a POD document in POD abstract, and it will work the same afterwards.</p> <p>e.g</p>  <pre> my $pod_text = $pa-&gt;pod; # $pod_text is reserialized from the tree.
    </pre> <p>See Pod::Abstract::Node</p> </li> <li>Pod::Abstract::Path, a node selection language. Called via &quot;$node-&gt;select(PATH_EXP)&quot;. Pod paths are a powerful feature allowing declarative traversal of a document. <p>For example -</p> <p>&quot;Find all head2s under METHODS&quot;</p>  <pre> /head1[@heading=~{^METHODS$}]/head2
    </pre> <p>&quot;Find all bold text anywhere&quot;</p>  <pre> //B
    </pre> </li> <li>The node builder, Pod::Abstract::BuildNode. This exports methods to allow adding content to POD documents. <p>You can also combine documents -</p>  <pre> use Pod::Abstract::BuildNode qw(node nodes);
 # ...
 my @nodes = nodes-&gt;from_pod($pod);
    </pre> <p>Where $pod is a text with POD formatting.</p> </li>
</ul> <h3>Using paths</h3>
<p>The easiest way to traverse a $pa tree is to use the &quot;select&quot; method on the nodes, and paths.</p>
<p>&quot;select&quot; will accept and expression and return an array of Pod::Abstract::Node. These nodes also support the select method - for example:</p>

<pre> my @headings = $pa-&gt;select('/head1'); # Get all heading 1
 my @X = $headings[0]-&gt;select('//:X'); # Get all X (index) sequences inside that heading
 my @indices = map { $_-&gt;text } @X; # Map out the contents of those as plain text.
</pre>
<p>You can combine path expressions with other methods, for example - &quot;children&quot; will give all the child nodes of a POD node, &quot;next&quot;, &quot;previous&quot;, &quot;parent&quot; and &quot;root&quot; allow traversal from a given node.</p>
<p>From any node you can then call &quot;select&quot; to make a declarative traversal from there. The above methods also have comparable expressions in Pod::Abstract::Path.</p> <h3>Traversing for document generation</h3>
<p>To traverse the tree for document generation, you can follow &quot;children&quot; from the first node, then examine each node type to determine what you should generate.</p>
<p>The nodes will generate in a tree, so headings have nested children with subheadings and texts. In most cases the &quot;body&quot; method will give the text (or POD nodes) next to the command, while the &quot;children&quot; method will give the contained POD.</p>
<p>Special types are &quot;:paragraph&quot;, &quot;:text&quot;, &lt;#cut&gt;. Interior sequences are also started with a : for their type, like &quot;:L&quot;, &quot;:B&quot;, &quot;:I&quot; for Link, Bold, Italic.</p>
<p>Use the &quot;$node-&gt;ptree&quot; method to see a visualised tree of a parsed document.</p> <h2>METHODS</h2> <h3>load_file</h3>
<pre> my $pa = Pod::Abstract-&gt;load_file( FILENAME );
</pre>
<p>Read the POD document in the named file. Returns the root node of the document.</p> <h3>load_filehandle</h3>
<pre> my $pa = Pod::Abstract-&gt;load_file( FH );
</pre>
<p>Load a POD document from the provided filehandle reference. Returns the root node of the document.</p> <h3>load_string</h3>
<pre> my $pa = Pod::Abstract-&gt;load_string( STRING );
</pre>
<p>Loads a POD document from a scalar string value. Returns the root node of the document.</p> <h2>AUTHOR</h2>
<p>Ben Lilburne &lt;bnej80@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2025 Ben Lilburne</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
