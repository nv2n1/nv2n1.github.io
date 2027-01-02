---
title: "Pod::Tree(3)"
name: "pod-tree"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-tree/"
description: "Pod::Tree – Create a static syntax tree for a POD"
---

<p>Pod::Tree – Create a static syntax tree for a POD</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::Tree;
  $tree = Pod::Tree-&gt;new;
  $tree-&gt;load_file      ( $file, %options)
  $tree-&gt;load_fh        ( $fh  , %options);
  $tree-&gt;load_string    ( $pod , %options);
  $tree-&gt;load_paragraphs(\@pod , %options);
  $loaded = $tree-&gt;loaded;
  $node   = $tree-&gt;get_root;
            $tree-&gt;set_root  ($node);
  $node =   $tree-&gt;pop;
            $tree-&gt;push(@nodes);
            $tree-&gt;walk(\&amp;sub);
            $tree-&gt;has_pod and ...
  print     $tree-&gt;dump;</code></pre><h2>EXPORTS</h2>
<p>Nothing</p> <h2>DESCRIPTION</h2>
<p>&quot;Pod::Tree&quot; parses a POD into a static syntax tree. Applications walk the tree to recover the structure and content of the POD. See &quot;Pod::Tree::Node&quot; for a description of the tree.</p> <h2>METHODS</h2>
<dl> 
<dt><i></i><i>$tree</i><i></i> = &quot;Pod::Tree&quot;-&gt;&quot;new&quot;</dt> 
<dd>Creates a new &quot;Pod::Tree&quot; object. The syntax tree is initially empty.</dd> 
<dt><i></i><i>$ok</i><i></i> = <i></i><i>$tree</i><i></i>-&gt;&quot;load_file&quot;(<i></i><i>$file</i><i></i>, <i></i><i>%options</i><i></i>)</dt> 
<dd>Parses a POD and creates a syntax tree for it. <i></i><i>$file</i><i></i> is the name of a file containing the POD. Returns null iff it can't open <i></i><i>$file</i><i></i>. <p>See &quot;OPTIONS&quot; for a description of <i></i><i>%options</i><i></i></p> </dd> 
<dt><i></i><i>$tree</i><i></i>-&gt;&quot;load_fh&quot;(<i></i><i>$fh</i><i></i>, <i></i><i>%options</i><i></i>)</dt> 
<dd>Parses a POD and creates a syntax tree for it. <i></i><i>$fh</i><i></i> is an &quot;IO::File&quot; object that is open on a file containing the POD. <p>See &quot;OPTIONS&quot; for a description of <i></i><i>%options</i><i></i></p> </dd> 
<dt><i></i><i>$tree</i><i></i>-&gt;&quot;load_string&quot;(<i></i><i>$pod</i><i></i>, <i></i><i>%options</i><i></i>)</dt> 
<dd>Parses a POD and creates a syntax tree for it. <i></i><i>$pod</i><i></i> is a single string containing the POD. <p>See &quot;OPTIONS&quot; for a description of <i></i><i>%options</i><i></i></p> </dd> 
<dt><i></i><i>$tree</i><i></i>-&gt;&quot;load_paragraphs&quot;(\<i></i><i>@pod</i><i></i>, <i></i><i>%options</i><i></i>)</dt> 
<dd>Parses a POD and creates a syntax tree for it. <i>\@pod</i> is a reference to an array of strings. Each string is one paragraph of the POD. <p>See &quot;OPTIONS&quot; for a description of <i></i><i>%options</i><i></i></p> </dd> 
<dt><i></i><i>$loaded</i><i></i> = <i></i><i>$tree</i><i></i>-&gt;&quot;loaded&quot;</dt> 
<dd>Returns true iff one of the &quot;load_&quot;* methods has been called on <i></i><i>$tree</i><i></i>.</dd> 
<dt><i></i><i>$node</i><i></i> = <i></i><i>$tree</i><i></i>-&gt;&quot;get_root&quot;</dt> 
<dd>Returns the root node of the syntax tree. See Pod::Tree::Node for a description of the syntax tree.</dd> 
<dt><i></i><i>$tree</i><i></i>-&gt;&quot;set_root&quot;(<i></i><i>$node</i><i></i>)</dt> 
<dd>Sets the root of the syntax tree to <i></i><i>$node</i><i></i>.</dd> 
<dt><i></i><i>$tree</i><i></i>-&gt;&quot;push&quot;(<i></i><i>@nodes</i><i></i>)</dt> 
<dd>Pushes <i></i><i>@nodes</i><i></i> onto the end of the top-level list of nodes in <i></i><i>$tree</i><i></i>.</dd> 
<dt><i></i><i>$node</i><i></i> = <i></i><i>$tree</i><i></i>-&gt;&quot;pop&quot;</dt> 
<dd>Pops <i></i><i>$node</i><i></i> off of the end of the top-level list of nodes in <i></i><i>$tree</i><i></i>.</dd> 
<dt><i></i><i>$tree</i><i></i>-&gt;&quot;walk&quot;(<i>\&amp;sub</i>)</dt> 
<dd>Walks the syntax tree, depth first. Calls <i>sub</i> once for each node in the tree. The current node is passed as the first argument to <i>sub</i>. <p>&quot;walk&quot; descends to the children and siblings of <i></i><i>$node</i><i></i> iff <i></i><b><i>sub()</i></b><i></i> returns true.</p> </dd> 
<dt><i></i><i>$tree</i><i></i>-&gt;&quot;has_pod&quot;</dt> 
<dd>Returns true iff <i></i><i>$tree</i><i></i> contains POD paragraphs.</dd> 
<dt><i></i><i>$tree</i><i></i>-&gt;&quot;dump&quot;</dt> 
<dd>Pretty prints the syntax tree. This will show you how &quot;Pod::Tree&quot; interpreted your POD.</dd>
</dl> <h2>OPTIONS</h2>
<p>These options may be passed in the <i></i><i>%options</i><i></i> hash to the &quot;load_&quot;* methods.</p>
<dl> 
<dt>&quot;in_pod =&gt; 0&quot;</dt> 
 
<dt>&quot;in_pod =&gt; 1&quot;</dt> 
<dd>Sets the initial value of &quot;in_pod&quot;. When &quot;in_pod&quot; is false, the parser ignores all text until the next =command paragraph. <p>The initial value of &quot;in_pod&quot; defaults to false for &quot;load_file()&quot; and &quot;load_fh()&quot; calls and true for &quot;load_string()&quot; and &quot;load_paragraphs()&quot; calls. This is usually what you want, unless you want consistency. If this isn't what you want, pass different initial values in the <i></i><i>%options</i><i></i> hash.</p> </dd> 
<dt>&quot;limit&quot; =&gt; <i>n</i></dt> 
<dd>Only parse the first <i>n</i> paragraphs in the POD.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;load_file&quot;(<i></i><i>$file</i><i></i>)</dt> 
<dd>Returns null iff it can't open <i></i><i>$file</i><i></i>.</dd>
</dl> <h2>NOTES</h2> <h3>No round-tripping</h3>
<p>Currently, &quot;Pod::Tree&quot; does not provide a complete, exact representation of its input. For example, it doesn't distingish between</p>

<pre>    C&lt;$foo-E&lt;gt&gt;bar&gt;
</pre>
<p>and</p>

<pre>   C&lt;&lt; $foo-&gt;bar &gt;&gt;
</pre>
<p>As a result, it is not guaranteed that a file can be exactly reconstructed from its &quot;Pod::Tree&quot; representation.</p> <h3>L&lt;&gt; markups</h3>
<p>In the documentation of the</p>

<pre>    L&lt;&quot;sec&quot;&gt;    section in this manual page
</pre>
<p>markup, &quot;perlpod&quot; has always claimed</p>

<pre>        (the quotes are optional)
</pre>
<p>However, there is no way to decide from the syntax alone whether</p>

<pre>    L&lt;foo&gt;
</pre>
<p>is a link to the <i>foo</i> man page or a link to the &quot;foo&quot; section of this man page.</p>
<p>&quot;Pod::Tree&quot; parses &quot;L&lt;foo&gt;&quot; as a link to a section if &quot;foo&quot; looks like a section name (e.g. contains whitespace), and as a link to a man page otherswise.</p>
<p>In practice, this tends to break links to sections. If you want your section links to work reliably, write them as &quot;L&lt;&quot;foo&quot;&gt;&quot; or &quot;L&lt;/foo&gt;&quot;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), &quot;Pod::Tree::Node&quot;, &quot;Pod::Tree::HTML&quot;</p> <h2>ACKNOWLEDGMENTS</h2>
<ul> <li>&lt;crazyinsomniac@yahoo.com&gt;</li> <li>&lt;joenio@cpan.org&gt;</li> <li>Paul Bettinger &lt;paul@n8geil.de&gt;</li> <li>Sean M. Burke &lt;sburke@spinn.net&gt;</li> <li>Brad Choate &lt;brad@bradchoate.com&gt;</li> <li>Havard Eidnes &lt;he@NetBSD.org&gt;</li> <li>Rudi Farkas &lt;rudif@bluemail.ch&gt;</li> <li>Paul Gibeault &lt;pagibeault@micron.com&gt;</li> <li>Jay Hannah &lt;jhannah@omnihotels.com&gt;</li> <li>Paul Hawkins &lt;phawkins@datajunction.com&gt;</li> <li>Jost Krieger &lt;Jost.Krieger@ruhr-uni-bochum.de&gt;</li> <li>Marc A. Lehmann &lt;pcg@goof.com&gt;</li> <li>Jonas Liljegren &lt;jonas@jonas.rit.se&gt;</li> <li>Thomas Linden &lt;tom@co.daemon.de&gt;</li> <li>Johan Lindstrom &lt;johanl@bahnhof.se&gt;</li> <li>Terry Luedtke &lt;terry_luedtke@nlm.nih.gov&gt;</li> <li>Rob Napier &lt;rnapier@employees.org&gt;</li> <li>Kate L Pugh &lt;kake@earth.li&gt;</li> <li>Christopher Shalah &lt;trance@drizzle.com&gt;</li> <li>Johan Vromans &lt;JVromans@Squirrel.nl&gt;</li>
</ul> <h2>AUTHOR</h2>
<p>Steven McDougall &lt;swmcd@world.std.com&gt; Currently maintained by Mohammad S Anwar &lt;mohammad.anwar@yahoo.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999-2009 by Steven McDougall. This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
