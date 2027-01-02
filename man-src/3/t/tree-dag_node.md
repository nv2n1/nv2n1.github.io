---
title: "Tree::DAG_Node(3)"
name: "tree-dag_node"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-dag_node/"
description: "Tree::DAG_Node – An N-ary tree"
---

<p>Tree::DAG_Node – An N-ary tree</p> <h2>SYNOPSIS</h2>
<h3>Using as a base class</h3><pre><code>        package Game::Tree::Node;
        use parent 'Tree::DAG_Node';
        # Now add your own methods overriding/extending the methods in C&lt;Tree::DAG_Node&gt;...</code></pre><h3>Using as a class on its own</h3><pre><code>        use Tree::DAG_Node;
        my($root) = Tree::DAG_Node -&gt; new({name =&gt; 'root', attributes =&gt; {uid =&gt; 0} });
        $root -&gt; add_daughter(Tree::DAG_Node -&gt; new({name =&gt; 'one', attributes =&gt; {uid =&gt; 1} }) );
        $root -&gt; add_daughter(Tree::DAG_Node -&gt; new({name =&gt; 'two', attributes =&gt; {} }) );
        $root -&gt; add_daughter(Tree::DAG_Node -&gt; new({name =&gt; 'three'}) ); # Attrs default to {}.</code></pre><p>Or:</p><pre><code>        my($count) = 0;
        my($tree)  = Tree::DAG_Node -&gt; new({name =&gt; 'Root', attributes =&gt; {'uid' =&gt; $count} });</code></pre><p>Or:</p><pre><code>        my $root = Tree::DAG_Node -&gt; new();
        $root -&gt; name("I'm the tops");
        $root -&gt; attributes({uid =&gt; 0});
        my $new_daughter = $root -&gt; new_daughter;
        $new_daughter -&gt; name('Another node');
        $new_daughter -&gt; attributes({uid =&gt; 1});
        ...</code></pre><p>Lastly, for fancy wrappers - called _add_daughter() - around new(), see these modules: Marpa::Demo::StringParser and GraphViz2::Marpa. Both of these modules use Moo.</p><p>See scripts/*.pl for other samples.</p><h3>Using with utf-8 data</h3><p>read_tree($file_name) works with utf-8 data. See t/read.tree.t and t/tree.utf8.attributes.txt. Such a file can be created by redirecting the output of tree2string() to a file of type utf-8.</p><p>See the docs for Encode for the difference between utf8 and utf-8. In brief, use utf-8.</p><p>See also scripts/write_tree.pl and scripts/read.tree.pl and scripts/read.tree.log.</p><h2>DESCRIPTION</h2>
<p>This class encapsulates/makes/manipulates objects that represent nodes in a tree structure. The tree structure is not an object itself, but is emergent from the linkages you create between nodes. This class provides the methods for making linkages that can be used to build up a tree, while preventing you from ever making any kinds of linkages which are not allowed in a tree (such as having a node be its own mother or ancestor, or having a node have two mothers).</p>
<p>This is what I mean by a &quot;tree structure&quot;, a bit redundantly stated:</p>
<dl> 
<dt>o A tree is a special case of an acyclic directed graph</dt> 
 
<dt>o A tree is a network of nodes where there's exactly one root node</dt> 
<dd>Also, the only primary relationship between nodes is the mother-daughter relationship.</dd> 
<dt>o No node can be its own mother, or its mother's mother, etc</dt> 
 
<dt>o Each node in the tree has exactly one parent</dt> 
<dd>Except for the root of course, which is parentless.</dd> 
<dt>o Each node can have any number (0 .. N) daughter nodes</dt> 
<dd>A given node's daughter nodes constitute an <i>ordered</i> list. <p>However, you are free to consider this ordering irrelevant. Some applications do need daughters to be ordered, so I chose to consider this the general case.</p> </dd> 
<dt>o A node can appear in only one tree, and only once in that tree</dt> 
<dd>Notably (notable because it doesn't follow from the two above points), a node cannot appear twice in its mother's daughter list.</dd> 
<dt>o There's an idea of up versus down</dt> 
<dd>Up means towards to the root, and down means away from the root (and towards the leaves).</dd> 
<dt>o There's an idea of left versus right</dt> 
<dd>Left is toward the start (index 0) of a given node's daughter list, and right is toward the end of a given node's daughter list.</dd>
</dl>
<p>Trees as described above have various applications, among them: representing syntactic constituency, in formal linguistics; representing contingencies in a game tree; representing abstract syntax in the parsing of any computer language -- whether in expression trees for programming languages, or constituency in the parse of a markup language document. (Some of these might not use the fact that daughters are ordered.)</p>
<p>(Note: B-Trees are a very special case of the above kinds of trees, and are best treated with their own class. Check CPAN for modules encapsulating B-Trees; or if you actually want a database, and for some reason ended up looking here, go look at AnyDBM_File.)</p>
<p>Many base classes are not usable except as such -- but &quot;Tree::DAG_Node&quot; can be used as a normal class. You can go ahead and say:</p>

<pre>        use Tree::DAG_Node;
        my $root = Tree::DAG_Node-&gt;new();
        $root-&gt;name(&quot;I'm the tops&quot;);
        $new_daughter = Tree::DAG_Node-&gt;new();
        $new_daughter-&gt;name(&quot;More&quot;);
        $root-&gt;add_daughter($new_daughter);
</pre>
<p>and so on, constructing and linking objects from &quot;Tree::DAG_Node&quot; and making useful tree structures out of them.</p> <h2>A NOTE TO THE READER</h2>
<p>This class is big and provides lots of methods. If your problem is simple (say, just representing a simple parse tree), this class might seem like using an atomic sledgehammer to swat a fly. But the complexity of this module's bells and whistles shouldn't detract from the efficiency of using this class for a simple purpose. In fact, I'd be very surprised if any one user ever had use for more that even a third of the methods in this class. And remember: an atomic sledgehammer <b>will</b> kill that fly.</p> <h2>OBJECT CONTENTS</h2>
<p>Implementationally, each node in a tree is an object, in the sense of being an arbitrarily complex data structure that belongs to a class (presumably &quot;Tree::DAG_Node&quot;, or ones derived from it) that provides methods.</p>
<p>The attributes of a node-object are:</p>
<dl> 
<dt>o mother -- this node's mother. undef if this is a root</dt> 
 
<dt>o daughters -- the (possibly empty) list of daughters of this node</dt> 
 
<dt>o name -- the name for this node</dt> 
<dd>Need not be unique, or even printable. This is printed in some of the various dumper methods, but it's up to you if you don't put anything meaningful or printable here.</dd> 
<dt>o attributes -- whatever the user wants to use it for</dt> 
<dd>Presumably a hashref to whatever other attributes the user wants to store without risk of colliding with the object's real attributes. (Example usage: attributes to an SGML tag -- you definitely wouldn't want the existence of a &quot;mother=foo&quot; pair in such a tag to collide with a node object's 'mother' attribute.) <p>Aside from (by default) initializing it to {}, and having the access method called &quot;attributes&quot; (described a ways below), I don't do anything with the &quot;attributes&quot; in this module. I basically intended this so that users who don't want/need to bother deriving a class from &quot;Tree::DAG_Node&quot;, could still attach whatever data they wanted in a node.</p> </dd>
</dl>
<p>&quot;mother&quot; and &quot;daughters&quot; are attributes that relate to linkage -- they are never written to directly, but are changed as appropriate by the &quot;linkage methods&quot;, discussed below.</p>
<p>The other two (and whatever others you may add in derived classes) are simply accessed thru the same-named methods, discussed further below.</p> <h3>About The Documented Interface</h3>
<p>Stick to the documented interface (and comments in the source -- especially ones saying &quot;undocumented!&quot; and/or &quot;disfavored!&quot; -- do not count as documentation!), and don't rely on any behavior that's not in the documented interface.</p>
<p>Specifically, unless the documentation for a particular method says &quot;this method returns thus-and-such a value&quot;, then you should not rely on it returning anything meaningful.</p>
<p>A <i>passing</i> acquaintance with at least the broader details of the source code for this class is assumed for anyone using this class as a base class -- especially if you're overriding existing methods, and <b>definitely</b> if you're overriding linkage methods.</p> <h2>MAIN CONSTRUCTOR, AND INITIALIZER</h2>
<dl> 
<dt>the constructor CLASS-&gt;<b>new()</b> or CLASS-&gt;new($options)</dt> 
<dd>This creates a new node object, calls $object-&gt;_init($options) to provide it sane defaults (like: undef name, undef mother, no daughters, 'attributes' setting of a new empty hashref), and returns the object created. (If you just said &quot;CLASS-&gt;<b>new()</b>&quot; or &quot;CLASS-&gt;new&quot;, then it pretends you called &quot;CLASS-&gt;new({})&quot;.) <p>See also the comments under &quot;new($hashref)&quot; for options supported in the call to <b>new()</b>.</p> <p>If you use &quot;Tree::DAG_Node&quot; as a superclass, and you add attributes that need to be initialized, what you need to do is provide an _init method that calls $this-&gt;SUPER::_init($options) to use its superclass's _init method, and then initializes the new attributes:</p>  <pre>  sub _init {
    my($this, $options) = @_[0,1];
    $this-&gt;SUPER::_init($options); # call my superclass's _init to
      # init all the attributes I'm inheriting
    # Now init /my/ new attributes:
    $this-&gt;{'amigos'} = []; # for example
  }
    </pre> </dd> 
<dt>the constructor $obj-&gt;<b>new()</b> or $obj-&gt;new($options)</dt> 
<dd>Just another way to get at the &quot;new($hashref)&quot; method. This <b>does not copy</b> $obj, but merely constructs a new object of the same class as it. Saves you the bother of going $class = ref $obj; $obj2 = $class-&gt;new;</dd> 
<dt>the method $node-&gt;_init($options)</dt> 
<dd>Initialize the object's attribute values. See the discussion above. Presumably this should be called only by the guts of the &quot;new($hashref)&quot; constructor -- never by the end user. <p>Currently there are no documented options for putting in the $options hashref, but (in case you want to disregard the above rant) the option exists for you to use $options for something useful in a derived class.</p> <p>Please see the source for more information.</p> </dd> 
<dt>see also (below) the constructors &quot;new_daughter&quot; and &quot;new_daughter_left&quot;</dt> 

</dl> <h2>METHODS</h2> <h3>add_daughter(LIST)</h3>
<p>An exact synonym for &quot;add_daughters(LIST)&quot;.</p> <h3>add_daughters(LIST)</h3>
<p>This method adds the node objects in LIST to the (right) end of $mother's <i>daughter</i> list. Making a node N1 the daughter of another node N2 also means that N1's <i>mother</i> attribute is &quot;automatically&quot; set to N2; it also means that N1 stops being anything else's daughter as it becomes N2's daughter.</p>
<p>If you try to make a node its own mother, a fatal error results. If you try to take one of a node N1's ancestors and make it also a daughter of N1, a fatal error results. A fatal error results if anything in LIST isn't a node object.</p>
<p>If you try to make N1 a daughter of N2, but it's <b>already</b> a daughter of N2, then this is a no-operation -- it won't move such nodes to the end of the list or anything; it just skips doing anything with them.</p> <h3>add_daughter_left(LIST)</h3>
<p>An exact synonym for &quot;add_daughters_left(LIST)&quot;.</p> <h3>add_daughters_left(LIST)</h3>
<p>This method is just like &quot;add_daughters(LIST)&quot;, except that it adds the node objects in LIST to the (left) beginning of $mother's daughter list, instead of the (right) end of it.</p> <h3>add_left_sister(LIST)</h3>
<p>An exact synonym for &quot;add_left_sisters(LIST)&quot;.</p> <h3>add_left_sisters(LIST)</h3>
<p>This adds the elements in LIST (in that order) as immediate left sisters of $node. In other words, given that B's mother's daughter-list is (A,B,C,D), calling B-&gt;add_left_sisters(X,Y) makes B's mother's daughter-list (A,X,Y,B,C,D).</p>
<p>If LIST is empty, this is a no-op, and returns empty-list.</p>
<p>This is basically implemented as a call to $node-&gt;replace_with(LIST, $node), and so all replace_with's limitations and caveats apply.</p>
<p>The return value of $node-&gt;add_left_sisters(LIST) is the elements of LIST that got added, as returned by replace_with -- minus the copies of $node you'd get from a straight call to $node-&gt;replace_with(LIST, $node).</p> <h3>add_right_sister(LIST)</h3>
<p>An exact synonym for &quot;add_right_sisters(LIST)&quot;.</p> <h3>add_right_sisters(LIST)</h3>
<p>Just like add_left_sisters (which see), except that the elements in LIST (in that order) as immediate <b>right</b> sisters of $node;</p>
<p>In other words, given that B's mother's daughter-list is (A,B,C,D), calling B-&gt;add_right_sisters(X,Y) makes B's mother's daughter-list (A,B,X,Y,C,D).</p> <h3><b>address()</b></h3> <h3>address(ADDRESS)</h3>
<p>With the first syntax, returns the address of $node within its tree, based on its position within the tree. An address is formed by noting the path between the root and $node, and concatenating the daughter-indices of the nodes this passes thru (starting with 0 for the root, and ending with $node).</p>
<p>For example, if to get from node ROOT to node $node, you pass thru ROOT, A, B, and $node, then the address is determined as:</p>
<dl> 
<dt>o ROOT's my_daughter_index is 0</dt> 
 
<dt>o A's my_daughter_index is, suppose, 2</dt> 
<dd>A is index 2 in ROOT's daughter list.</dd> 
<dt>o B's my_daughter_index is, suppose, 0</dt> 
<dd>B is index 0 in A's daughter list.</dd> 
<dt>o $node's my_daughter_index is, suppose, 4</dt> 
<dd>$node is index 4 in B's daughter list.</dd>
</dl>
<p>The address of the above-described $node is, therefore, &quot;0:2:0:4&quot;.</p>
<p>(As a somewhat special case, the address of the root is always &quot;0&quot;; and since addresses start from the root, all addresses start with a &quot;0&quot;.)</p>
<p>The second syntax, where you provide an address, starts from the root of the tree $anynode belongs to, and returns the node corresponding to that address. Returns undef if no node corresponds to that address. Note that this routine may be somewhat liberal in its interpretation of what can constitute an address; i.e., it accepts &quot;0.2.0.4&quot;, besides &quot;0:2:0:4&quot;.</p>
<p>Also note that the address of a node in a tree is meaningful only in that tree as currently structured.</p>
<p>(Consider how ($address1 cmp $address2) may be magically meaningful to you, if you meant to figure out what nodes are to the right of what other nodes.)</p> <h3><b>ancestors()</b></h3>
<p>Returns the list of this node's ancestors, starting with its mother, then grandmother, and ending at the root. It does this by simply following the 'mother' attributes up as far as it can. So if $item IS the root, this returns an empty list.</p>
<p>Consider that scalar($node-&gt;ancestors) returns the ply of this node within the tree -- 2 for a granddaughter of the root, etc., and 0 for root itself.</p> <h3><b>attribute()</b></h3> <h3>attribute(SCALAR)</h3>
<p>Exact synonyms for &quot;<b>attributes()</b>&quot; and &quot;attributes(SCALAR)&quot;.</p> <h3><b>attributes()</b></h3> <h3>attributes(SCALAR)</h3>
<p>In the first form, returns the value of the node object's &quot;attributes&quot; attribute. In the second form, sets it to the value of SCALAR. I intend this to be used to store a reference to a (presumably anonymous) hash the user can use to store whatever attributes he doesn't want to have to store as object attributes. In this case, you needn't ever set the value of this. (_init has already initialized it to {}.) Instead you can just do...</p>

<pre>  $node-&gt;attributes-&gt;{'foo'} = 'bar';
</pre>
<p>...to write foo =&gt; bar.</p> <h3><b>clear_daughters()</b></h3>
<p>This unlinks all $mother's daughters. Returns the list of what used to be $mother's daughters.</p>
<p>Not to be confused with &quot;remove_daughters(LIST)&quot;.</p> <h3>common(LIST)</h3>
<p>Returns the lowest node in the tree that is ancestor-or-self to the nodes $node and LIST.</p>
<p>If the nodes are far enough apart in the tree, the answer is just the root.</p>
<p>If the nodes aren't all in the same tree, the answer is undef.</p>
<p>As a degenerate case, if LIST is empty, returns $node.</p> <h3>common_ancestor(LIST)</h3>
<p>Returns the lowest node that is ancestor to all the nodes given (in nodes $node and LIST). In other words, it answers the question: &quot;What node in the tree, as low as possible, is ancestor to the nodes given ($node and LIST)?&quot;</p>
<p>If the nodes are far enough apart, the answer is just the root -- except if any of the nodes are the root itself, in which case the answer is undef (since the root has no ancestor).</p>
<p>If the nodes aren't all in the same tree, the answer is undef.</p>
<p>As a degenerate case, if LIST is empty, returns $node's mother; that'll be undef if $node is root.</p> <h3>copy($option)</h3>
<p>Returns a copy of the calling node (the invocant). E.g.: my($copy) = $node -&gt; copy;</p>
<p>$option is a hashref of options, with these (key =&gt; value) pairs:</p>
<dl> 
<dt>o no_attribute_copy =&gt; $Boolean</dt> 
<dd>If set to 1, do not copy the node's attributes. <p>If not specified, defaults to 0, which copies attributes.</p> </dd>
</dl> <h3><b>copy_at_and_under()</b></h3> <h3>copy_at_and_under($options)</h3>
<p>This returns a copy of the subtree consisting of $node and everything under it.</p>
<p>If you pass no options, copy_at_and_under pretends you've passed {}.</p>
<p>This works by recursively building up the new tree from the leaves, duplicating nodes using $orig_node-&gt;copy($options_ref) and then linking them up into a new tree of the same shape.</p>
<p>Options you specify are passed down to calls to $node-&gt;copy.</p> <h3><b>copy_tree()</b></h3> <h3>copy_tree($options)</h3>
<p>This returns the root of a copy of the tree that $node is a member of. If you pass no options, copy_tree pretends you've passed {}.</p>
<p>This method is currently implemented as just a call to $this-&gt;root-&gt;copy_at_and_under($options), but magic may be added in the future.</p>
<p>Options you specify are passed down to calls to $node-&gt;copy.</p> <h3><b>daughters()</b></h3>
<p>This returns the (possibly empty) list of daughters for $node.</p> <h3>decode_lol($lol)</h3>
<p>Returns an arrayref having decoded the deeply nested structure $lol.</p>
<p>$lol will be the output of either <b>tree_to_lol()</b> or <b>tree_to_simple_lol()</b>.</p>
<p>See scripts/read.tree.pl, and it's output file scripts/read.tree.log.</p> <h3><b>delete_tree()</b></h3>
<p>Destroys the entire tree that $node is a member of (starting at the root), by nulling out each node-object's attributes (including, most importantly, its linkage attributes -- hopefully this is more than sufficient to eliminate all circularity in the data structure), and then moving it into the class DEADNODE.</p>
<p>Use this when you're finished with the tree in question, and want to free up its memory. (If you don't do this, it'll get freed up anyway when your program ends.)</p>
<p>If you try calling any methods on any of the node objects in the tree you've destroyed, you'll get an error like:</p>

<pre>  Can't locate object method &quot;leaves_under&quot;
    via package &quot;DEADNODE&quot;.
</pre>
<p>So if you see that, that's what you've done wrong. (Actually, the class DEADNODE does provide one method: a no-op method &quot;delete_tree&quot;. So if you want to delete a tree, but think you may have deleted it already, it's safe to call $node-&gt;delete_tree on it (again).)</p>
<p>The &quot;<b>delete_tree()</b>&quot; method is needed because Perl's garbage collector would never (as currently implemented) see that it was time to de-allocate the memory the tree uses -- until either you call $node-&gt;delete_tree, or until the program stops (at &quot;global destruction&quot; time, when <b>everything</b> is unallocated).</p>
<p>Incidentally, there are better ways to do garbage-collecting on a tree, ways which don't require the user to explicitly call a method like &quot;<b>delete_tree()</b>&quot; -- they involve dummy classes, as explained at &lt;http://mox.perl.com/misc/circle-destroy.pod&gt;</p>
<p>However, introducing a dummy class concept into &quot;Tree::DAG_Node&quot; would be rather a distraction. If you want to do this with your derived classes, via a DESTROY in a dummy class (or in a tree-metainformation class, maybe), then feel free to.</p>
<p>The only case where I can imagine &quot;<b>delete_tree()</b>&quot; failing to totally void the tree, is if you use the hashref in the &quot;attributes&quot; attribute to store (presumably among other things) references to other nodes' &quot;attributes&quot; hashrefs -- which 1) is maybe a bit odd, and 2) is your problem, because it's your hash structure that's circular, not the tree's. Anyway, consider:</p>

<pre>      # null out all my &quot;attributes&quot; hashes
      $anywhere-&gt;root-&gt;walk_down({
        'callback' =&gt; sub {
          $hr = $_[0]-&gt;attributes; %$hr = (); return 1;
        }
      });
      # And then:
      $anywhere-&gt;delete_tree;
</pre>
<p>(I suppose &quot;<b>delete_tree()</b>&quot; is a &quot;destructor&quot;, or as close as you can meaningfully come for a circularity-rich data structure in Perl.)</p>
<p>See also &quot;WHEN AND HOW TO DESTROY THE TREE&quot;.</p> <h3><b>depth_under()</b></h3>
<p>Returns an integer representing the number of branches between this $node and the most distant leaf under it. (In other words, this returns the ply of subtree starting of $node. Consider scalar($it-&gt;ancestors) if you want the ply of a node within the whole tree.)</p> <h3><b>descendants()</b></h3>
<p>Returns a list consisting of all the descendants of $node. Returns empty-list if $node is a terminal_node.</p>
<p>(Note that it's spelled &quot;descendants&quot;, not &quot;descendents&quot;.)</p> <h3>draw_ascii_tree([$options])</h3>
<p>Here, the [] refer to an optional parameter.</p>
<p>Returns an arrayref of lines suitable for printing.</p>
<p>Draws a nice ASCII-art representation of the tree structure.</p>
<p>The tree looks like:</p>

<pre>                     |
                  &lt;Root&gt;
           /-------+-----+---+---\
           |       |     |   |   |
          &lt;I&gt;     &lt;H&gt;   &lt;D&gt; &lt;E&gt; &lt;B&gt;
         /---\   /---\   |   |   |
         |   |   |   |  &lt;F&gt; &lt;F&gt; &lt;C&gt;
        &lt;J&gt; &lt;J&gt; &lt;J&gt; &lt;J&gt;  |   |
         |   |   |   |  &lt;G&gt; &lt;G&gt;
        &lt;K&gt; &lt;L&gt; &lt;K&gt; &lt;L&gt;
             |       |
            &lt;M&gt;     &lt;M&gt;
             |       |
            &lt;N&gt;     &lt;N&gt;
             |       |
            &lt;O&gt;     &lt;O&gt;
</pre>
<p>See scripts/cut.and.paste.subtrees.pl.</p>
<p>Example usage:</p>

<pre>  print map(&quot;$_\n&quot;, @{$tree-&gt;draw_ascii_tree});
</pre>
<p><b><i>draw_ascii_tree()</i></b><i></i> takes parameters you set in the $options hashref:</p>
<dl> 
<dt>o h_compact</dt> 
<dd>Takes 0 or 1. Sets the extent to which <b><i>draw_ascii_tree()</i></b><i></i> tries to save horizontal space. <p>If I think of a better scrunching algorithm, there'll be a &quot;2&quot; setting for this.</p> <p>Default: 1.</p> </dd> 
<dt>o h_spacing</dt> 
<dd>Takes a number 0 or greater. Sets the number of spaces inserted horizontally between nodes (and groups of nodes) in a tree. <p>Default: 1.</p> </dd> 
<dt>o no_name</dt> 
<dd>If true, <b><i>draw_ascii_tree()</i></b><i></i> doesn't print the name of the node; it simply prints a &quot;*&quot;. <p>Default: 0 (i.e., print the node name.)</p> </dd> 
<dt>o v_compact</dt> 
<dd>Takes a number 0, 1, or 2. Sets the degree to which <b><i>draw_ascii_tree()</i></b><i></i> tries to save vertical space. Defaults to 1.</dd>
</dl>
<p>The code occasionally returns trees that are a bit cock-eyed in parts; if anyone can suggest a better drawing algorithm, I'd be appreciative.</p>
<p>See also &quot;tree2string($options, [$some_tree])&quot;.</p> <h3>dump_names($options)</h3>
<p>Returns an array.</p>
<p>Dumps, as an indented list, the names of the nodes starting at $node, and continuing under it. Options are:</p>
<dl> 
<dt>o _depth -- A nonnegative number</dt> 
<dd>Indicating the depth to consider $node as being at (and so the generation under that is that plus one, etc.). You may choose to use set _depth =&gt; scalar($node-&gt;ancestors). <p>Default: 0.</p> </dd> 
<dt>o tick -- a string to preface each entry with</dt> 
<dd>This string goes between the indenting-spacing and the node's name. You may prefer &quot;*&quot; or &quot;-&gt; &quot; or something. <p>Default: ''.</p> </dd> 
<dt>o indent -- the string used to indent with</dt> 
<dd>Another sane value might be '. ' (period, space). Setting it to empty-string suppresses indenting. <p>Default: ' ' x 2.</p> </dd>
</dl>
<p>The output is not printed, but is returned as a list, where each item is a line, with a &quot;\n&quot; at the end.</p> <h3>format_node($options, $node)</h3>
<p>Returns a string consisting of the node's name and, optionally, it's attributes.</p>
<p>Possible keys in the $options hashref:</p>
<dl> 
<dt>o no_attributes =&gt; $Boolean</dt> 
<dd>If 1, the node's attributes are not included in the string returned. <p>Default: 0 (include attributes).</p> </dd>
</dl>
<p>Calls &quot;hashref2string($hashref)&quot;.</p>
<p>Called by &quot;node2string($options, $node, $vert_dashes)&quot;.</p>
<p>You would not normally call this method.</p>
<p>If you don't wish to supply options, use format_node({}, $node).</p> <h3><b>generation()</b></h3>
<p>Returns a list of all nodes (going left-to-right) that are in $node's generation -- i.e., that are the some number of nodes down from the root. $root-&gt;<b>generation()</b> is just $root.</p>
<p>Of course, $node is always in its own generation.</p> <h3>generation_under($node)</h3>
<p>Like &quot;<b>generation()</b>&quot;, but returns only the nodes in $node's generation that are also descendants of $node -- in other words,</p>

<pre>    @us = $node-&gt;generation_under( $node-&gt;mother-&gt;mother );
</pre>
<p>is all $node's first cousins (to borrow yet more kinship terminology) -- assuming $node does indeed have a grandmother. Actually &quot;cousins&quot; isn't quite an apt word, because @us ends up including $node's siblings and $node.</p>
<p>Actually, &quot;generation_under($node)&quot; is just an alias to &quot;<b>generation()</b>&quot;, but I figure that this:</p>

<pre>   @us = $node-&gt;generation_under($way_upline);
</pre>
<p>is a bit more readable than this:</p>

<pre>   @us = $node-&gt;generation($way_upline);
</pre>
<p>But it's up to you.</p>
<p>$node-&gt;generation_under($node) returns just $node.</p>
<p>If you call $node-&gt;generation_under($node) but NODE2 is not $node or an ancestor of $node, it behaves as if you called just $node-&gt;<b>generation()</b>.</p> <h3>hashref2string($hashref)</h3>
<p>Returns the given hashref as a string.</p>
<p>Called by &quot;format_node($options, $node)&quot;.</p> <h3>is_daughter_of($node2)</h3>
<p>Returns true iff $node is a daughter of $node2. Currently implemented as just a test of ($it-&gt;mother eq $node2).</p> <h3><b>is_node()</b></h3>
<p>This always returns true. More pertinently, $object-&gt;can('is_node') is true (regardless of what &quot;<b>is_node()</b>&quot; would do if called) for objects belonging to this class or for any class derived from it.</p> <h3><b>is_root()</b></h3>
<p>Returns 1 if the caller is the root, and 0 if it is not.</p> <h3><b>leaves_under()</b></h3>
<p>Returns a list (going left-to-right) of all the leaf nodes under $node. (&quot;Leaf nodes&quot; are also called &quot;terminal nodes&quot; -- i.e., nodes that have no daughters.) Returns $node in the degenerate case of $node being a leaf itself.</p> <h3><b>left_sister()</b></h3>
<p>Returns the node that's the immediate left sister of $node. If $node is the leftmost (or only) daughter of its mother (or has no mother), then this returns undef.</p>
<p>See also &quot;add_left_sisters(LIST)&quot; and &quot;add_right_sisters(LIST)&quot;.</p> <h3><b>left_sisters()</b></h3>
<p>Returns a list of nodes that're sisters to the left of $node. If $node is the leftmost (or only) daughter of its mother (or has no mother), then this returns an empty list.</p>
<p>See also &quot;add_left_sisters(LIST)&quot; and &quot;add_right_sisters(LIST)&quot;.</p> <h3>lol_to_tree($lol)</h3>
<p>This must be called as a class method.</p>
<p>Converts something like bracket-notation for &quot;Chomsky trees&quot; (or rather, the closest you can come with Perl list-of-lists(-of-lists(-of-lists))) into a tree structure. Returns the root of the tree converted.</p>
<p>The conversion rules are that: 1) if the last (possibly the only) item in a given list is a scalar, then that is used as the &quot;name&quot; attribute for the node based on this list. 2) All other items in the list represent daughter nodes of the current node -- recursively so, if they are list references; otherwise, (non-terminal) scalars are considered to denote nodes with that name. So ['Foo', 'Bar', 'N'] is an alternate way to represent [['Foo'], ['Bar'], 'N'].</p>
<p>An example will illustrate:</p>

<pre>  use Tree::DAG_Node;
  $lol =
    [
      [
        [ [ 'Det:The' ],
          [ [ 'dog' ], 'N'], 'NP'],
        [ '/with rabies\\', 'PP'],
        'NP'
      ],
      [ 'died', 'VP'],
      'S'
    ];
   $tree = Tree::DAG_Node-&gt;lol_to_tree($lol);
   $diagram = $tree-&gt;draw_ascii_tree;
   print map &quot;$_\n&quot;, @$diagram;
</pre>
<p>...returns this tree:</p>

<pre>                   |
                  &lt;S&gt;
                   |
                /------------------\
                |                  |
              &lt;NP&gt;                &lt;VP&gt;
                |                  |
        /---------------\        &lt;died&gt;
        |               |
      &lt;NP&gt;            &lt;PP&gt;
        |               |
     /-------\   &lt;/with rabies\&gt;
     |       |
 &lt;Det:The&gt;  &lt;N&gt;
             |
           &lt;dog&gt;
</pre>
<p>By the way (and this rather follows from the above rules), when denoting a LoL tree consisting of just one node, this:</p>

<pre>  $tree = Tree::DAG_Node-&gt;lol_to_tree( 'Lonely' );
</pre>
<p>is okay, although it'd probably occur to you to denote it only as:</p>

<pre>  $tree = Tree::DAG_Node-&gt;lol_to_tree( ['Lonely'] );
</pre>
<p>which is of course fine, too.</p> <h3><b>mother()</b></h3>
<p>This returns what node is $node's mother. This is undef if $node has no mother -- i.e., if it is a root.</p>
<p>See also &quot;<b>is_root()</b>&quot; and &quot;<b>root()</b>&quot;.</p> <h3><b>my_daughter_index()</b></h3>
<p>Returns what index this daughter is, in its mother's &quot;daughter&quot; list. In other words, if $node is ($node-&gt;mother-&gt;daughters)[3], then $node-&gt;my_daughter_index returns 3.</p>
<p>As a special case, returns 0 if $node has no mother.</p> <h3><b>name()</b></h3> <h3>name(SCALAR)</h3>
<p>In the first form, returns the value of the node object's &quot;name&quot; attribute. In the second form, sets it to the value of SCALAR.</p> <h3>new($hashref)</h3>
<p>These options are supported in $hashref:</p>
<dl> 
<dt>o attributes =&gt; A hashref of attributes</dt> 
 
<dt>o daughters =&gt; An arrayref of nodes</dt> 
 
<dt>o mother =&gt; A node</dt> 
 
<dt>o name =&gt; A string</dt> 

</dl>
<p>See also &quot;MAIN CONSTRUCTOR, AND INITIALIZER&quot; for a long discussion on object creation.</p> <h3><b>new_daughter()</b></h3> <h3>new_daughter($options)</h3>
<p>This <b>constructs</b> a <b>new</b> node (of the same class as $mother), and adds it to the (right) end of the daughter list of $mother. This is essentially the same as going</p>

<pre>      $daughter = $mother-&gt;new;
      $mother-&gt;add_daughter($daughter);
</pre>
<p>but is rather more efficient because (since $daughter is guaranteed new and isn't linked to/from anything), it doesn't have to check that $daughter isn't an ancestor of $mother, isn't already daughter to a mother it needs to be unlinked from, isn't already in $mother's daughter list, etc.</p>
<p>As you'd expect for a constructor, it returns the node-object created.</p>
<p>Note that if you radically change 'mother'/'daughters' bookkeeping, you may have to change this routine, since it's one of the places that directly writes to 'daughters' and 'mother'.</p> <h3><b>new_daughter_left()</b></h3> <h3>new_daughter_left($options)</h3>
<p>This is just like $mother-&gt;new_daughter, but adds the new daughter to the left (start) of $mother's daughter list.</p>
<p>Note that if you radically change 'mother'/'daughters' bookkeeping, you may have to change this routine, since it's one of the places that directly writes to 'daughters' and 'mother'.</p> <h3>node2string($options, $node, $vert_dashes)</h3>
<p>Returns a string of the node's name and attributes, with a leading indent, suitable for printing.</p>
<p>Possible keys in the $options hashref:</p>
<dl> 
<dt>o no_attributes =&gt; $Boolean</dt> 
<dd>If 1, the node's attributes are not included in the string returned. <p>Default: 0 (include attributes).</p> </dd>
</dl>
<p>Ignore the parameter $vert_dashes. The code uses it as temporary storage.</p>
<p>Calls &quot;format_node($options, $node)&quot;.</p>
<p>Called by &quot;tree2string($options, [$some_tree])&quot;.</p> <h3>quote_name($name)</h3>
<p>Returns the string &quot;'$name'&quot;, which is used in various methods for outputting node names.</p> <h3>random_network($options)</h3>
<p>This method can be called as a class method or as an object method.</p>
<p>In the first case, constructs a randomly arranged network under a new node, and returns the root node of that tree. In the latter case, constructs the network under $node.</p>
<p>Currently, this is implemented a bit half-heartedly, and half-wittedly. I basically needed to make up random-looking networks to stress-test the various tree-dumper methods, and so wrote this. If you actually want to rely on this for any application more serious than that, I suggest examining the source code and seeing if this does really what you need (say, in reliability of randomness); and feel totally free to suggest changes to me (especially in the form of &quot;I rewrote &quot;random_network($options)&quot;, here's the code...&quot;)</p>
<p>It takes four options:</p>
<dl> 
<dt>o max_node_count -- maximum number of nodes this tree will be allowed to have (counting the root)</dt> 
<dd>Default: 25.</dd> 
<dt>o min_depth -- minimum depth for the tree</dt> 
<dd>Leaves can be generated only after this depth is reached, so the tree will be at least this deep -- unless max_node_count is hit first. <p>Default: 2.</p> </dd> 
<dt>o max_depth -- maximum depth for the tree</dt> 
<dd>The tree will not be deeper than this. <p>Default: 3 plus min_depth.</p> </dd> 
<dt>o max_children -- maximum number of children any mother in the tree can have.</dt> 
<dd>Default: 4.</dd>
</dl> <h3>read_attributes($s)</h3>
<p>Parses the string $s and extracts the name and attributes, assuming the format is as generated by &quot;tree2string($options, [$some_tree])&quot;.</p>
<p>This bascially means the attribute string was generated by &quot;hashref2string($hashref)&quot;.</p>
<p>Attributes may be absent, in which case they default to {}.</p>
<p>Returns a new node with this name and these attributes.</p>
<p>This method is for use by &quot;read_tree($file_name)&quot;.</p>
<p>See t/tree.without.attributes.txt and t/tree.with.attributes.txt for sample data.</p> <h3>read_tree($file_name)</h3>
<p>Returns the root of the tree read from $file_name.</p>
<p>The file must have been written by re-directing the output of &quot;tree2string($options, [$some_tree])&quot; to a file, since it makes assumptions about the format of the stringified attributes.</p>
<p><b>read_tree()</b> works with utf-8 data. See t/read.tree.t and t/tree.utf8.attributes.txt.</p>
<p>Note: To call this method you need a caller. It'll be a tree of 1 node. The reason is that inside this method it calls various other methods, and for these calls it needs $self. That way, those methods can be called from anywhere, and not just from within <b>read_tree()</b>.</p>
<p>For reading and writing trees to databases, see Tree::DAG_Node::Persist.</p>
<p>Calls &quot;string2hashref($s)&quot;.</p> <h3>remove_daughter(LIST)</h3>
<p>An exact synonym for &quot;remove_daughters(LIST)&quot;.</p> <h3>remove_daughters(LIST)</h3>
<p>This removes the nodes listed in LIST from $mother's daughter list. This is a no-operation if LIST is empty. If there are things in LIST that aren't a current daughter of $mother, they are ignored.</p>
<p>Not to be confused with &quot;<b>clear_daughters()</b>&quot;.</p> <h3>replace_with(LIST)</h3>
<p>This replaces $node in its mother's daughter list, by unlinking $node and replacing it with the items in LIST. This returns a list consisting of $node followed by LIST, i.e., the nodes that replaced it.</p>
<p>LIST can include $node itself (presumably at most once). LIST can also be the empty list. However, if any items in LIST are sisters to $node, they are ignored, and are not in the copy of LIST passed as the return value.</p>
<p>As you might expect for any linking operation, the items in LIST cannot be $node's mother, or any ancestor to it; and items in LIST are, of course, unlinked from their mothers (if they have any) as they're linked to $node's mother.</p>
<p>(In the special (and bizarre) case where $node is root, this simply calls $this-&gt;unlink_from_mother on all the items in LIST, making them roots of their own trees.)</p>
<p>Note that the daughter-list of $node is not necessarily affected; nor are the daughter-lists of the items in LIST. I mention this in case you think replace_with switches one node for another, with respect to its mother list <b>and</b> its daughter list, leaving the rest of the tree unchanged. If that's what you want, replacing $Old with $New, then you want:</p>

<pre>  $New-&gt;set_daughters($Old-&gt;clear_daughters);
  $Old-&gt;replace_with($New);
</pre>
<p>(I can't say $node's and LIST-items' daughter lists are <b>never</b> affected my replace_with -- they can be affected in this case:</p>

<pre>  $N1 = ($node-&gt;daughters)[0]; # first daughter of $node
  $N2 = ($N1-&gt;daughters)[0];   # first daughter of $N1;
  $N3 = Tree::DAG_Node-&gt;random_network; # or whatever
  $node-&gt;replace_with($N1, $N2, $N3);
</pre>
<p>As a side affect of attaching $N1 and $N2 to $node's mother, they're unlinked from their parents ($node, and $N1, respectively). But N3's daughter list is unaffected.</p>
<p>In other words, this method does what it has to, as you'd expect it to.</p> <h3><b>replace_with_daughters()</b></h3>
<p>This replaces $node in its mother's daughter list, by unlinking $node and replacing it with its daughters. In other words, $node becomes motherless and daughterless as its daughters move up and take its place. This returns a list consisting of $node followed by the nodes that were its daughters.</p>
<p>In the special (and bizarre) case where $node is root, this simply unlinks its daughters from it, making them roots of their own trees.</p>
<p>Effectively the same as $node-&gt;replace_with($node-&gt;daughters), but more efficient, since less checking has to be done. (And I also think $node-&gt;replace_with_daughters is a more common operation in tree-wrangling than $node-&gt;replace_with(LIST), so deserves a named method of its own, but that's just me.)</p>
<p>Note that if you radically change 'mother'/'daughters' bookkeeping, you may have to change this routine, since it's one of the places that directly writes to 'daughters' and 'mother'.</p> <h3><b>right_sister()</b></h3>
<p>Returns the node that's the immediate right sister of $node. If $node is the rightmost (or only) daughter of its mother (or has no mother), then this returns undef.</p>
<p>See also &quot;add_left_sisters(LIST)&quot; and &quot;add_right_sisters(LIST)&quot;.</p> <h3><b>right_sisters()</b></h3>
<p>Returns a list of nodes that're sisters to the right of $node. If $node is the rightmost (or only) daughter of its mother (or has no mother), then this returns an empty list.</p>
<p>See also &quot;add_left_sisters(LIST)&quot; and &quot;add_right_sisters(LIST)&quot;.</p> <h3><b>root()</b></h3>
<p>Returns the root of whatever tree $node is a member of. If $node is the root, then the result is $node itself.</p>
<p>Not to be confused with &quot;<b>is_root()</b>&quot;.</p> <h3><b>self_and_descendants()</b></h3>
<p>Returns a list consisting of itself (as element 0) and all the descendants of $node. Returns just itself if $node is a terminal_node.</p>
<p>(Note that it's spelled &quot;descendants&quot;, not &quot;descendents&quot;.)</p> <h3><b>self_and_sisters()</b></h3>
<p>Returns a list of all nodes (going left-to-right) that have the same mother as $node -- including $node itself. This is just like $node-&gt;mother-&gt;daughters, except that that fails where $node is root, whereas $root-&gt;self_and_siblings, as a special case, returns $root.</p>
<p>(Contrary to how you may interpret how this method is named, &quot;self&quot; is not (necessarily) the first element of what's returned.)</p> <h3>set_daughters(LIST)</h3>
<p>This unlinks all $mother's daughters, and replaces them with the daughters in LIST.</p>
<p>Currently implemented as just $mother-&gt;clear_daughters followed by $mother-&gt;add_daughters(LIST).</p> <h3>simple_lol_to_tree($simple_lol)</h3>
<p>This must be called as a class method.</p>
<p>This is like lol_to_tree, except that rule 1 doesn't apply -- i.e., all scalars (or really, anything not a listref) in the LoL-structure end up as named terminal nodes, and only terminal nodes get names (and, of course, that name comes from that scalar value). This method is useful for making things like expression trees, or at least starting them off. Consider that this:</p>

<pre>    $tree = Tree::DAG_Node-&gt;simple_lol_to_tree(
      [ 'foo', ['bar', ['baz'], 'quux'], 'zaz', 'pati' ]
    );
</pre>
<p>converts from something like a Lispish or Iconish tree, if you pretend the brackets are parentheses.</p>
<p>Note that there is a (possibly surprising) degenerate case of what I'm calling a &quot;simple-LoL&quot;, and it's like this:</p>

<pre>  $tree = Tree::DAG_Node-&gt;simple_lol_to_tree('Lonely');
</pre>
<p>This is the (only) way you can specify a tree consisting of only a single node, which here gets the name 'Lonely'.</p> <h3><b>sisters()</b></h3>
<p>Returns a list of all nodes (going left-to-right) that have the same mother as $node -- <b>not including</b> $node itself. If $node is root, this returns empty-list.</p> <h3>string2hashref($s)</h3>
<p>Returns the hashref built from the string.</p>
<p>The string is expected to be something like '{AutoCommit =&gt; '1', PrintError =&gt; &quot;0&quot;, ReportError =&gt; 1}'.</p>
<p>The empty string is returned as {}.</p>
<p>Called by &quot;read_tree($file_name)&quot;.</p> <h3><b>tree_to_lol()</b></h3>
<p>Returns that tree (starting at $node) represented as a LoL, like what $lol, above, holds. (This is as opposed to &quot;tree_to_lol_notation($options)&quot;, which returns the viewable code like what gets evaluated and stored in $lol, above.)</p>
<p>Undefined node names are returned as the string 'undef'.</p>
<p>See also &quot;decode_lol($lol)&quot;.</p>
<p>Lord only knows what you use this for -- maybe for feeding to Data::Dumper, in case &quot;tree_to_lol_notation($options)&quot; doesn't do just what you want?</p> <h3>tree_to_lol_notation($options)</h3>
<p>Dumps a tree (starting at $node) as the sort of LoL-like bracket notation you see in the above example code. Returns just one big block of text. The only option is &quot;multiline&quot; -- if true, it dumps the text as the sort of indented structure as seen above; if false (and it defaults to false), dumps it all on one line (with no indenting, of course).</p>
<p>For example, starting with the tree from the above example, this:</p>

<pre>  print $tree-&gt;tree_to_lol_notation, &quot;\n&quot;;
</pre>
<p>prints the following (which I've broken over two lines for sake of printability of documentation):</p>

<pre>  [[[['Det:The'], [['dog'], 'N'], 'NP'], [[&quot;/with rabies\x5c&quot;],
  'PP'], 'NP'], [['died'], 'VP'], 'S'],
</pre>
<p>Doing this:</p>

<pre>  print $tree-&gt;tree_to_lol_notation({ multiline =&gt; 1 });
</pre>
<p>prints the same content, just spread over many lines, and prettily indented.</p>
<p>Undefined node names are returned as the string 'undef'.</p> <h3><b>tree_to_simple_lol()</b></h3>
<p>Returns that tree (starting at $node) represented as a simple-LoL -- i.e., one where non-terminal nodes are represented as listrefs, and terminal nodes are gotten from the contents of those nodes' &quot;name' attributes.</p>
<p>Note that in the case of $node being terminal, what you get back is the same as $node-&gt;name.</p>
<p>Compare to tree_to_simple_lol_notation.</p>
<p>Undefined node names are returned as the string 'undef'.</p>
<p>See also &quot;decode_lol($lol)&quot;.</p> <h3>tree_to_simple_lol_notation($options)</h3>
<p>A simple-LoL version of tree_to_lol_notation (which see); takes the same options.</p>
<p>Undefined node names are returned as the string 'undef'.</p> <h3>tree2string($options, [$some_tree])</h3>
<p>Here, the [] represent an optional parameter.</p>
<p>Returns an arrayref of lines, suitable for printing.</p>
<p>Draws a nice ASCII-art representation of the tree structure.</p>
<p>The tree looks like:</p>

<pre>        Root. Attributes: {}
            |--- Â. Attributes: {# =&gt; &quot;ÂÂ&quot;}
            |    |--- â. Attributes: {# =&gt; &quot;ââ&quot;}
            |    |    |--- É. Attributes: {# =&gt; &quot;ÉÉ&quot;}
            |    |--- ä. Attributes: {# =&gt; &quot;ää&quot;}
            |    |--- é. Attributes: {# =&gt; &quot;éé&quot;}
            |         |--- Ñ. Attributes: {# =&gt; &quot;ÑÑ&quot;}
            |              |--- ñ. Attributes: {# =&gt; &quot;ññ&quot;}
            |                   |--- Ô. Attributes: {# =&gt; &quot;ÔÔ&quot;}
            |                        |--- ô. Attributes: {# =&gt; &quot;ôô&quot;}
            |                        |--- ô. Attributes: {# =&gt; &quot;ôô&quot;}
            |--- ß. Attributes: {# =&gt; &quot;ßß&quot;}
                 |--- ®. Attributes: {# =&gt; &quot;®®&quot;}
                 |    |--- ©. Attributes: {# =&gt; &quot;©©&quot;}
                 |--- £. Attributes: {# =&gt; &quot;££&quot;}
                 |--- €. Attributes: {# =&gt; &quot;€€&quot;}
                 |--- √. Attributes: {# =&gt; &quot;√√&quot;}
                 |--- ×xX. Attributes: {# =&gt; &quot;×xX×xX&quot;}
                      |--- í. Attributes: {# =&gt; &quot;íí&quot;}
                      |--- ú. Attributes: {# =&gt; &quot;úú&quot;}
                      |--- «. Attributes: {# =&gt; &quot;««&quot;}
                      |--- ». Attributes: {# =&gt; &quot;»»&quot;}
</pre>
<p>Or, without attributes:</p>

<pre>        Root
            |--- Â
            |    |--- â
            |    |    |--- É
            |    |--- ä
            |    |--- é
            |         |--- Ñ
            |              |--- ñ
            |                   |--- Ô
            |                        |--- ô
            |                        |--- ô
            |--- ß
                 |--- ®
                 |    |--- ©
                 |--- £
                 |--- €
                 |--- √
                 |--- ×xX
                      |--- í
                      |--- ú
                      |--- «
                      |--- »
</pre>
<p>See scripts/cut.and.paste.subtrees.pl.</p>
<p>Example usage:</p>

<pre>  print map(&quot;$_\n&quot;, @{$tree-&gt;tree2string});
</pre>
<p>Can be called with $some_tree set to any $node, and will print the tree assuming $node is the root.</p>
<p>If you don't wish to supply options, use tree2string({}, $node).</p>
<p>Possible keys in the $options hashref (which defaults to {}):</p>
<dl> 
<dt>o no_attributes =&gt; $Boolean</dt> 
<dd>If 1, the node's attributes are not included in the string returned. <p>Default: 0 (include attributes).</p> </dd>
</dl>
<p>Calls &quot;node2string($options, $node, $vert_dashes)&quot;.</p>
<p>See also &quot;draw_ascii_tree([$options])&quot;.</p> <h3><b>unlink_from_mother()</b></h3>
<p>This removes node from the daughter list of its mother. If it has no mother, this is a no-operation.</p>
<p>Returns the mother unlinked from (if any).</p> <h3>walk_down($options)</h3>
<p>Performs a depth-first traversal of the structure at and under $node. What it does at each node depends on the value of the options hashref, which you must provide. There are three options, &quot;callback&quot; and &quot;callbackback&quot; (at least one of which must be defined, as a sub reference), and &quot;_depth&quot;.</p>
<p>This is what <b><i>walk_down()</i></b><i></i> does, in pseudocode form:</p>
<dl> 
<dt>o Starting point</dt> 
<dd>Start at the $node given.</dd> 
<dt>o Callback</dt> 
<dd>If there's a <i>callback</i>, call it with $node as the first argument, and the options hashref as the second argument (which contains the potentially useful <i>_depth</i>, remember). This function must return true or false -- if false, it will block the next step:</dd> 
<dt>o Daughters</dt> 
<dd>If $node has any daughter nodes, increment <i>_depth</i>, and call $daughter-&gt;walk_down($options) for each daughter (in order, of course), where options_hashref is the same hashref it was called with. When this returns, decrements <i>_depth</i>.</dd> 
<dt>Callbackback</dt> 
<dd>If there's a <i>callbackback</i>, call just it as with <i>callback</i> (but tossing out the return value). Note that <i>callback</i> returning false blocks traversal below $node, but doesn't block calling callbackback for $node. (Incidentally, in the unlikely case that $node has stopped being a node object, <i>callbackback</i> won't get called.)</dd> 
<dt>o Return</dt> 

</dl>
<p>$node-&gt;walk_down($options) is the way to recursively do things to a tree (if you start at the root) or part of a tree; if what you're doing is best done via pre-pre order traversal, use <i>callback</i>; if what you're doing is best done with post-order traversal, use <i>callbackback</i>. <b><i>walk_down()</i></b><i></i> is even the basis for plenty of the methods in this class. See the source code for examples both simple and horrific.</p>
<p>Note that if you don't specify <i>_depth</i>, it effectively defaults to 0. You should set it to scalar($node-&gt;ancestors) if you want <i>_depth</i> to reflect the true depth-in-the-tree for the nodes called, instead of just the depth below $node. (If $node is the root, there's no difference, of course.)</p>
<p>And <b>by the way</b>, it's a bad idea to modify the tree from the callback. Unpredictable things may happen. I instead suggest having your callback add to a stack of things that need changing, and then, once <b><i>walk_down()</i></b><i></i> is all finished, changing those nodes from that stack.</p>
<p>Note that the existence of <b><i>walk_down()</i></b><i></i> doesn't mean you can't write you own special-use traversers.</p> <h2>WHEN AND HOW TO DESTROY THE TREE</h2>
<p>It should be clear to you that if you've built a big parse tree or something, and then you're finished with it, you should call $some_node-&gt;delete_tree on it if you want the memory back.</p>
<p>But consider this case: you've got this tree:</p>

<pre>      A
    / | \
   B  C  D
   |     | \
   E     X  Y
</pre>
<p>Let's say you decide you don't want D or any of its descendants in the tree, so you call D-&gt;unlink_from_mother. This does NOT automagically destroy the tree D-X-Y. Instead it merely splits the tree into two:</p>

<pre>     A                        D
    / \                      / \
   B   C                    X   Y
   |
   E
</pre>
<p>To destroy D and its little tree, you have to explicitly call delete_tree on it.</p>
<p>Note, however, that if you call C-&gt;unlink_from_mother, and if you don't have a link to C anywhere, then it <b>does</b> magically go away. This is because nothing links to C -- whereas with the D-X-Y tree, D links to X and Y, and X and Y each link back to D. Note that calling C-&gt;delete_tree is harmless -- after all, a tree of only one node is still a tree.</p>
<p>So, this is a surefire way of getting rid of all $node's children and freeing up the memory associated with them and their descendants:</p>

<pre>  foreach my $it ($node-&gt;clear_daughters) { $it-&gt;delete_tree }
</pre>
<p>Just be sure not to do this:</p>

<pre>  foreach my $it ($node-&gt;daughters) { $it-&gt;delete_tree }
  $node-&gt;clear_daughters;
</pre>
<p>That's bad; the first call to $_-&gt;delete_tree will climb to the root of $node's tree, and nuke the whole tree, not just the bits under $node. You might as well have just called $node-&gt;delete_tree. (Moreavor, once $node is dead, you can't call clear_daughters on it, so you'll get an error there.)</p> <h2>BUG REPORTS</h2>
<p>If you find a bug in this library, report it to me as soon as possible, at the address listed in the MAINTAINER section, below. Please try to be as specific as possible about how you got the bug to occur.</p> <h2>HELP!</h2>
<p>If you develop a given routine for dealing with trees in some way, and use it a lot, then if you think it'd be of use to anyone else, do email me about it; it might be helpful to others to include that routine, or something based on it, in a later version of this module.</p>
<p>It's occurred to me that you might like to (and might yourself develop routines to) draw trees in something other than ASCII art. If you do so -- say, for PostScript output, or for output interpretable by some external plotting program -- I'd be most interested in the results.</p> <h2>RAMBLINGS</h2>
<p>This module uses &quot;strict&quot;, but I never wrote it with -w warnings in mind -- so if you use -w, do not be surprised if you see complaints from the guts of DAG_Node. As long as there is no way to turn off -w for a given module (instead of having to do it in every single subroutine with a &quot;local $^W&quot;), I'm not going to change this. However, I do, at points, get bursts of ambition, and I try to fix code in DAG_Node that generates warnings, <i>as I come across them</i> -- which is only occasionally. Feel free to email me any patches for any such fixes you come up with, tho.</p>
<p>Currently I don't assume (or enforce) anything about the class membership of nodes being manipulated, other than by testing whether each one provides a method &quot;<b>is_node()</b>&quot;, a la:</p>

<pre>  die &quot;Not a node!!!&quot; unless UNIVERSAL::can($node, &quot;is_node&quot;);
</pre>
<p>So, as far as I'm concerned, a given tree's nodes are free to belong to different classes, just so long as they provide/inherit &quot;<b>is_node()</b>&quot;, the few methods that this class relies on to navigate the tree, and have the same internal object structure, or a superset of it. Presumably this would be the case for any object belonging to a class derived from &quot;Tree::DAG_Node&quot;, or belonging to &quot;Tree::DAG_Node&quot; itself.</p>
<p>When routines in this class access a node's &quot;mother&quot; attribute, or its &quot;daughters&quot; attribute, they (generally) do so directly (via $node-&gt;{'mother'}, etc.), for sake of efficiency. But classes derived from this class should probably do this instead thru a method (via $node-&gt;mother, etc.), for sake of portability, abstraction, and general goodness.</p>
<p>However, no routines in this class (aside from, necessarily, <b><i>_init()</i></b><i></i>, <i></i><b><i>_init_name()</i></b><i></i>, and &quot;<b>name()</b>&quot;) access the &quot;name&quot; attribute directly; routines (like the various tree draw/dump methods) get the &quot;name&quot; value thru a call to $obj-&gt;<b>name()</b>. So if you want the object's name to not be a real attribute, but instead have it derived dynamically from some feature of the object (say, based on some of its other attributes, or based on its address), you can to override the &quot;<b>name()</b>&quot; method, without causing problems. (Be sure to consider the case of $obj-&gt;name as a write method, as it's used in <i>/lol_to_tree($lol)</i> and &quot;random_network($options)&quot;.)</p> <h2>FAQ</h2> <h3>Which is the best tree processing module?</h3>
<p>&quot;Tree::DAG_Node&quot;, as it happens. More details: &quot;SEE ALSO&quot;.</p> <h3>How to process every node in tree?</h3>
<p>See &quot;walk_down($options)&quot;. $options normally looks like this, assuming we wish to pass in an arrayref as a stack:</p>

<pre>        my(@stack);
        $tree -&gt; walk_down
        ({
                callback =&gt;
                sub
                {
                        my($node, $options) = @_;
                        # Process $node, using $options...
                        push @{$$options{stack} }, $node -&gt; name;
                        return 1; # Keep walking.
                },
                _depth =&gt; 0,
                stack  =&gt; \@stack,
        });
        # Process @stack...
</pre> <h3>How do I switch from Tree to Tree::DAG_Node?</h3>
<dl> 
<dt>o The node's name</dt> 
<dd>In &quot;Tree&quot; you use $node -&gt; value and in &quot;Tree::DAG_Node&quot; it's $node -&gt; name.</dd> 
<dt>o The node's attributes</dt> 
<dd>In &quot;Tree&quot; you use $node -&gt; meta and in &quot;Tree::DAG_Node&quot; it's $node -&gt; attributes.</dd>
</dl> <h3>Are there techniques for processing lists of nodes?</h3>
<dl> 
<dt>o Copy the daughter list, and change it</dt> 
<dd> <pre>        @them    = $mother-&gt;daughters;
        @removed = splice(@them, 0, 2, @new_nodes);
        $mother-&gt;set_daughters(@them);
    </pre> </dd> 
<dt>o Select a sub-set of nodes</dt> 
<dd> <pre>        $mother-&gt;set_daughters
        (
                grep($_-&gt;name =~ /wanted/, $mother-&gt;daughters)
        );
    </pre> </dd>
</dl> <h3>Why did you break up the sections of methods in the POD?</h3>
<p>Because I want to list the methods in alphabetical order.</p> <h3>Why did you move the POD to the end?</h3>
<p>Because the apostrophes in the text confused the syntax hightlighter in my editor UltraEdit.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>o HTML::Element, HTML::Tree and HTML::TreeBuilder</dt> 
<dd>Sean is also the author of these modules.</dd> 
<dt>o Tree</dt> 
<dd>Lightweight.</dd> 
<dt>o Tree::Binary</dt> 
<dd>Lightweight.</dd> 
<dt>o Tree::DAG_Node::Persist</dt> 
<dd>Lightweight.</dd> 
<dt>o Tree::Persist</dt> 
<dd>Lightweight.</dd> 
<dt>o Forest</dt> 
<dd>Uses Moose.</dd>
</dl>
<p>&quot;Tree::DAG_Node&quot; itself is also lightweight.</p> <h2>REFERENCES</h2>
<p>Wirth, Niklaus. 1976. <i>Algorithms + Data Structures = Programs</i> Prentice-Hall, Englewood Cliffs, NJ.</p>
<p>Knuth, Donald Ervin. 1997. <i>Art of Computer Programming, Volume 1,</i> <i>Third Edition: Fundamental Algorithms</i>. Addison-Wesley, Reading, MA.</p>
<p>Wirth's classic, currently and lamentably out of print, has a good section on trees. I find it clearer than Knuth's (if not quite as encyclopedic), probably because Wirth's example code is in a block-structured high-level language (basically Pascal), instead of in assembler (MIX).</p>
<p>Until some kind publisher brings out a new printing of Wirth's book, try poking around used bookstores (or &quot;www.abebooks.com&quot;) for a copy. I think it was also republished in the 1980s under the title <i>Algorithms and Data Structures</i>, and in a German edition called <i>Algorithmen und Datenstrukturen</i>. (That is, I'm sure books by Knuth were published under those titles, but I'm <i>assuming</i> that they're just later printings/editions of <i>Algorithms + Data Structures =</i> <i>Programs</i>.)</p> <h2>MACHINE-READABLE CHANGE LOG</h2>
<p>The file Changes was converted into Changelog.ini by Module::Metadata::Changes.</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/ronsavage/Tree-DAG_Node&gt;</p> <h2>SUPPORT</h2>
<p>Email the author, or log a bug on RT:</p>
<p>&lt;https://github.com/ronsavage/Tree-DAG_Node/issues&gt;.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The code to print the tree, in <b>tree2string()</b>, was adapted from Forest::Tree::Writer::ASCIIWithBranches by the dread Stevan Little.</p> <h2>MAINTAINER</h2>
<p>David Hand, &quot;&lt;cogent@cpan.org&gt;&quot; up to V 1.06.</p>
<p>Ron Savage &quot;&lt;rsavage@cpan.org&gt;&quot; from V 1.07.</p>
<p>In this POD, usage of 'I' refers to Sean, up until V 1.07.</p> <h2>AUTHOR</h2>
<p>Sean M. Burke, &quot;&lt;sburke@cpan.org&gt;&quot;</p> <h2>COPYRIGHT, LICENSE, AND DISCLAIMER</h2>
<p>Copyright 1998-2001, 2004, 2007 by Sean M. Burke and David Hand.</p>
<p>See the accompanying LICENSE file.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
