---
title: "Tree::Simple(3)"
name: "tree-simple"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-simple/"
description: "Tree::Simple – A simple tree object"
---

<p>Tree::Simple – A simple tree object</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tree::Simple;
  # make a tree root
  my $tree = Tree::Simple-&gt;new("0", Tree::Simple-&gt;ROOT);
  # explicitly add a child to it
  $tree-&gt;addChild(Tree::Simple-&gt;new("1"));
  # specify the parent when creating
  # an instance and it adds the child implicitly
  my $sub_tree = Tree::Simple-&gt;new("2", $tree);
  # chain method calls
  $tree-&gt;getChild(0)-&gt;addChild(Tree::Simple-&gt;new("1.1"));
  # add more than one child at a time
  $sub_tree-&gt;addChildren(
            Tree::Simple-&gt;new("2.1"),
            Tree::Simple-&gt;new("2.2")
            );
  # add siblings
  $sub_tree-&gt;addSibling(Tree::Simple-&gt;new("3"));
  # insert children a specified index
  $sub_tree-&gt;insertChild(1, Tree::Simple-&gt;new("2.1a"));
  # clean up circular references
  $tree-&gt;DESTROY();</code></pre><p>Alternately, to avoid calling Tree::Simple-&gt;new(...) just to add a node:</p><pre><code>        use Tree::Simple;
        use Data::TreeDumper; # Provides DumpTree().
        # ---------------
        my($root) = Tree::Simple-&gt;new('Root', Tree::Simple-&gt;ROOT);
        $root-&gt;generateChild('Child 1.0');
        $root-&gt;generateChild('Child 2.0');
        $root-&gt;getChild(0)-&gt;generateChild('Grandchild 1.1');
        print DumpTree($root);
        $root-&gt;DESTROY;</code></pre><h2>DESCRIPTION</h2>
<p>This module in an fully object-oriented implementation of a simple n-ary tree. It is built upon the concept of parent-child relationships, so therefore every <b>Tree::Simple</b> object has both a parent and a set of children (who themselves may have children, and so on). Every <b>Tree::Simple</b> object also has siblings, as they are just the children of their immediate parent.</p>
<p>It is can be used to model hierarchal information such as a file-system, the organizational structure of a company, an object inheritance hierarchy, versioned files from a version control system or even an abstract syntax tree for use in a parser. It makes no assumptions as to your intended usage, but instead simply provides the structure and means of accessing and traversing said structure.</p>
<p>This module uses exceptions and a minimal Design By Contract style. All method arguments are required unless specified in the documentation, if a required argument is not defined an exception will usually be thrown. Many arguments are also required to be of a specific type, for instance the $parent argument to the constructor <b>must</b> be a <b>Tree::Simple</b> object or an object derived from <b>Tree::Simple</b>, otherwise an exception is thrown. This may seems harsh to some, but this allows me to have the confidence that my code works as I intend, and for you to enjoy the same level of confidence when using this module. Note however that this module does not use any Exception or Error module, the exceptions are just strings thrown with &quot;die&quot;.</p>
<p>I consider this module to be production stable, it is based on a module which has been in use on a few production systems for approx. 2 years now with no issue. The only difference is that the code has been cleaned up a bit, comments added and the thorough tests written for its public release. I am confident it behaves as I would expect it to, and is (as far as I know) bug-free. I have not stress-tested it under extreme duress, but I do not so much intend for it to be used in that type of situation. If this module cannot keep up with your Tree needs, i suggest switching to one of the modules listed in the &quot;OTHER TREE MODULES&quot; section below.</p> <h2>CONSTANTS</h2>
<dl> 
<dt><b>ROOT</b></dt> 
<dd>This class constant serves as a placeholder for the root of our tree. If a tree does not have a parent, then it is considered a root.</dd>
</dl> <h2>METHODS</h2> <h3>Constructor</h3>
<dl> 
<dt><b>new ($node, </b><b>$parent</b><b>)</b></dt> 
<dd>The constructor accepts two arguments a $node value and an optional $parent. The $node value can be any scalar value (which includes references and objects). The optional $parent value must be a <b>Tree::Simple</b> object, or an object derived from <b>Tree::Simple</b>. Setting this value implies that your new tree is a child of the parent tree, and therefore adds it to the children of that parent. If the $parent is not specified then its value defaults to ROOT.</dd>
</dl> <h3>Mutator Methods</h3>
<dl> 
<dt><b>setNodeValue ($node_value)</b></dt> 
<dd>This sets the node value to the scalar $node_value, an exception is thrown if $node_value is not defined.</dd> 
<dt><b>setUID ($uid)</b></dt> 
<dd>This allows you to set your own unique ID for this specific Tree::Simple object. A default value derived from the hex address of the object is provided for you, so use of this method is entirely optional. It is the responsibility of the user to ensure the value has uniqueness, all that is tested by this method is that $uid is a true value (evaluates to true in a boolean context). For even more information about the Tree::Simple UID see the &quot;getUID&quot; method.</dd> 
<dt><b>addChild ($tree)</b></dt> 
<dd>This method accepts only <b>Tree::Simple</b> objects or objects derived from <b>Tree::Simple</b>, an exception is thrown otherwise. This method will append the given $tree to the end of the children list, and set up the correct parent-child relationships. This method is set up to return its invocant so that method call chaining can be possible. Such as:  <pre>  my $tree = Tree::Simple-&gt;new(&quot;root&quot;)-&gt;addChild(Tree::Simple-&gt;new(&quot;child one&quot;));
    </pre> <p>Or the more complex:</p>  <pre>  my $tree = Tree::Simple-&gt;new(&quot;root&quot;)-&gt;addChild(
                         Tree::Simple-&gt;new(&quot;1.0&quot;)-&gt;addChild(
                                     Tree::Simple-&gt;new(&quot;1.0.1&quot;)
                                     )
                         );
    </pre> </dd> 
<dt><b>generateChild ($scalar)</b></dt> 
<dd>This method accepts a scalar and calls addChild(Tree::Simple-&gt;new($scalar) ) purely to save you the effort of needing to use &quot;Tree::Simple-&gt;new(...)&quot; as the parameter.</dd> 
<dt><b>addChildren (@trees)</b></dt> 
<dd>This method accepts an array of <b>Tree::Simple</b> objects, and adds them to the children list. Like &quot;addChild&quot; this method will return its invocant to allow for method call chaining.</dd> 
<dt><b>insertChild ($index, </b><b>$tree</b><b>)</b></dt> 
<dd>This method accepts a numeric $index and a <b>Tree::Simple</b> object ($tree), and inserts the $tree into the children list at the specified $index. This results in the shifting down of all children after the $index. The $index is checked to be sure it is the bounds of the child list, if it out of bounds an exception is thrown. The $tree argument is verified to be a <b>Tree::Simple</b> or <b>Tree::Simple</b> derived object, if this condition fails, an exception is thrown.</dd> 
<dt><b>insertChildren ($index, </b><b>@trees</b><b>)</b></dt> 
<dd>This method functions much as insertChild does, but instead of inserting a single <b>Tree::Simple</b>, it inserts an array of <b>Tree::Simple</b> objects. It too bounds checks the value of $index and type checks the objects in @trees just as &quot;insertChild&quot; does.</dd> 
<dt><b>removeChild</b> ($child | $index)&gt;</dt> 
<dd>Accepts two different arguments. If given a <b>Tree::Simple</b> object ($child), this method finds that specific $child by comparing it with all the other children until it finds a match. At which point the $child is removed. If no match is found, and exception is thrown. If a non-<b>Tree::Simple</b> object is given as the $child argument, an exception is thrown. <p>This method also accepts a numeric $index and removes the child found at that index within the list of children. The $index is bounds checked, if this condition fail, an exception is thrown.</p> <p>When a child is removed, it results in the shifting up of all children after it, and the removed child is returned. The removed child is properly disconnected from the tree and all its references to its old parent are removed. However, in order to properly clean up and circular references the removed child might have, it is advised to call the &quot;DESTROY&quot; method. See the &quot;CIRCULAR REFERENCES&quot; section for more information.</p> </dd> 
<dt><b>addSibling ($tree)</b></dt> 
 
<dt><b>addSiblings (@trees)</b></dt> 
 
<dt><b>insertSibling ($index, </b><b>$tree</b><b>)</b></dt> 
 
<dt><b>insertSiblings ($index, </b><b>@trees</b><b>)</b></dt> 
<dd>The &quot;addSibling&quot;, &quot;addSiblings&quot;, &quot;insertSibling&quot; and &quot;insertSiblings&quot; methods pass along their arguments to the &quot;addChild&quot;, &quot;addChildren&quot;, &quot;insertChild&quot; and &quot;insertChildren&quot; methods of their parent object respectively. This eliminates the need to overload these methods in subclasses which may have specialized versions of the *Child(ren) methods. The one exceptions is that if an attempt it made to add or insert siblings to the <b>ROOT</b> of the tree then an exception is thrown.</dd>
</dl>
<p><b>NOTE:</b> There is no &quot;removeSibling&quot; method as I felt it was probably a bad idea. The same effect can be achieved by manual upwards traversal.</p> <h3>Accessor Methods</h3>
<dl> 
<dt><b>getNodeValue</b></dt> 
<dd>This returns the value stored in the node field of the object.</dd> 
<dt><b>getUID</b></dt> 
<dd>This returns the unique ID associated with this particular tree. This can be custom set using the &quot;setUID&quot; method, or you can just use the default. The default is the hex-address extracted from the stringified Tree::Simple object. This may not be a <i>universally</i> unique identifier, but it should be adequate for at least the current instance of your perl interpreter. If you need a UUID, one can be generated with an outside module (there are <br/> many to choose from on CPAN) and the &quot;setUID&quot; method (see above).</dd> 
<dt><b>getChild ($index)</b></dt> 
<dd>This returns the child (a <b>Tree::Simple</b> object) found at the specified $index. Note that we do use standard zero-based array indexing.</dd> 
<dt><b>getAllChildren</b></dt> 
<dd>This returns an array of all the children (all <b>Tree::Simple</b> objects). It will return an array reference in scalar context.</dd> 
<dt><b>getSibling ($index)</b></dt> 
 
<dt><b>getAllSiblings</b></dt> 
<dd>Much like &quot;addSibling&quot; and &quot;addSiblings&quot;, these two methods simply call &quot;getChild&quot; and &quot;getAllChildren&quot; on the parent of the invocant. <p>See also &lt;/getSiblingCount&gt;.</p> <p>Warning: This method includes the invocant, so it is not really all siblings but rather all children of the parent!</p> </dd> 
<dt><b>getSiblingCount</b></dt> 
<dd>Returns 0 if the invocant is the root node. Otherwise returns the count of siblings, which excludes the invocant. <p>See also &lt;/getAllSiblings&gt;.</p> <p>Warning: This differs from scalar(parent-&gt;<b>getAllSiblings()</b> ) just above, which for some reason includes the invocant. I cannot change <b>getAllSiblings()</b> now for a module first released in 2004.</p> </dd> 
<dt><b>getDepth</b></dt> 
<dd>Returns a number representing the depth of the invocant within the hierarchy of <b>Tree::Simple</b> objects. <p><b>NOTE:</b> A &quot;ROOT&quot; tree has the depth of -1. This be because Tree::Simple assumes that a root node will usually not contain data, but just be an anchor for the data-containing branches. This may not be intuitive in all cases, so I mention it here.</p> </dd> 
<dt><b>getParent</b></dt> 
<dd>Returns the parent of the invocant, which could be either <b>ROOT</b> or a <b>Tree::Simple</b> object.</dd> 
<dt><b>getHeight</b></dt> 
<dd>Returns a number representing the length of the longest path from the current tree to the furthest leaf node.</dd> 
<dt><b>getWidth</b></dt> 
<dd>Returns the a number representing the breadth of the current tree, basically it is a count of all the leaf nodes.</dd> 
<dt><b>getChildCount</b></dt> 
<dd>Returns the number of children the invocant contains.</dd> 
<dt><b>getIndex</b></dt> 
<dd>Returns the index of this tree within its sibling list. Returns -1 if the tree is the root.</dd>
</dl> <h3>Predicate Methods</h3>
<dl> 
<dt><b>isLeaf</b></dt> 
<dd>Returns true (1) if the invocant does not have any children, false (0) otherwise.</dd> 
<dt><b>isRoot</b></dt> 
<dd>Returns true (1) if the invocant has a &quot;parent&quot; of <b>ROOT</b>, returns false (0) otherwise.</dd> 
<dt><b>isFistChild</b></dt> 
<dd>Returns 0 if the invocant is the root node. <p>Returns 1 if the invocant is the first child in the parental list of children. Otherwise returns 0.</p> </dd> 
<dt><b>isLastChild</b></dt> 
<dd>Returns 0 if the invocant is the root node. <p>Returns 1 if the invocant is the last child in the parental list of children. Otherwise returns 0.</p> </dd>
</dl> <h3>Recursive Methods</h3>
<dl> 
<dt><b>traverse ($func, ?$postfunc)</b></dt> 
<dd>This method accepts two arguments a mandatory $func and an optional $postfunc. If the argument $func is not defined then an exception is thrown. If $func or $postfunc are not in fact CODE references then an exception is thrown. The function $func is then applied recursively to all the children of the invocant, or until $func returns 'ABORT'. If given, the function $postfunc will be applied to each child after the children of the child have been traversed. <p>Here is an example of a traversal function that will print out the hierarchy as a tabbed in list.</p>  <pre>  $tree-&gt;traverse(sub {
      my ($_tree) = @_;
      my $tag = $_tree-&gt;getNodeValue();
      print ((&quot;\t&quot; x $_tree-&gt;getDepth()), $tag, &quot;\n&quot;);
      return 'ABORT' if 'foo' eq $tag;
  });
    </pre> <p>Here is an example of a traversal function that will print out the hierarchy in an XML-style format.</p>  <pre>  $tree-&gt;traverse(sub {
      my ($_tree) = @_;
      print ((' ' x $_tree-&gt;getDepth()),
              '&lt;', $_tree-&gt;getNodeValue(),'&gt;',&quot;\n&quot;);
  },
  sub {
      my ($_tree) = @_;
      print ((' ' x $_tree-&gt;getDepth()),
              '&lt;/', $_tree-&gt;getNodeValue(),'&gt;',&quot;\n&quot;);
  });
    </pre> <p>Note that aborting traverse is not recommended when using $postfunc because post-function will not be called for any nodes after aborting which might lead to less than predictable results.</p> </dd> 
<dt><b>size</b></dt> 
<dd>Returns the total number of nodes in the current tree and all its sub-trees.</dd> 
<dt><b>height</b></dt> 
<dd>This method has also been <b>deprecated</b> in favor of the &quot;getHeight&quot; method above, it remains as an alias to &quot;getHeight&quot; for backwards compatibility. <p><b>NOTE:</b> This is also no longer a recursive method which get's it's value on demand, but a value stored in the Tree::Simple object itself, hopefully making it much more efficient and usable.</p> </dd>
</dl> <h3>Visitor Methods</h3>
<dl> 
<dt><b>accept ($visitor)</b></dt> 
<dd>It accepts either a <b>Tree::Simple::Visitor</b> object (which includes classes derived <br/> from <b>Tree::Simple::Visitor</b>), or an object who has the &quot;visit&quot; method available <br/> (tested with &quot;$visitor-&gt;can('visit')&quot;). If these qualifications are not met, <br/> and exception will be thrown. We then run the Visitor &quot;visit&quot; method giving the <br/> current tree as its argument. <p>I have also created a number of Visitor objects and packaged them into the <b>Tree::Simple::VisitorFactory</b>.</p> </dd>
</dl> <h3>Cloning Methods</h3>
<p>Cloning a tree can be an extremely expensive operation for large trees, so we provide two options for cloning, a deep clone and a shallow clone.</p>
<p>When a Tree::Simple object is cloned, the node is deep-copied in the following manner. If we find a normal scalar value (non-reference), we simply copy it. If we find an object, we attempt to call &quot;clone&quot; on it, otherwise we just copy the reference (since we assume the object does not want to be cloned). If we find a SCALAR, REF reference we copy the value contained within it. If we find a HASH or ARRAY reference we copy the reference and recursively copy all the elements within it (following these exact guidelines). We also do our best to assure that circular references are cloned only once and connections restored correctly. This cloning will not be able to copy CODE, RegExp and GLOB references, as they are pretty much impossible to clone. We also do not handle &quot;tied&quot; objects, and they will simply be copied as plain references, and not re-&quot;tied&quot;.</p>
<dl> 
<dt><b>clone</b></dt> 
<dd>The clone method does a full deep-copy clone of the object, calling &quot;clone&quot; recursively on all its children. This does not call &quot;clone&quot; on the parent tree however. Doing this would result in a slowly degenerating spiral of recursive death, so it is not recommended and therefore not implemented. What happens is that the tree instance that &quot;clone&quot; is actually called upon is detached from the tree, and becomes a root node, all if the cloned children are then attached as children of that tree. I personally think this is more intuitive then to have the cloning crawl back <i>up</i> the tree is not what I think most people would expect.</dd> 
<dt><b>cloneShallow</b></dt> 
<dd>This method is an alternate option to the plain &quot;clone&quot; method. This method allows the cloning of single <b>Tree::Simple</b> object while retaining connections to the rest of the tree/hierarchy.</dd>
</dl> <h3>Misc. Methods</h3>
<dl> 
<dt><b>DESTROY</b></dt> 
<dd>To avoid memory leaks through uncleaned-up circular references, we implement the &quot;DESTROY&quot; method. This method will attempt to call &quot;DESTROY&quot; on each of its children (if it has any). This will result in a cascade of calls to &quot;DESTROY&quot; on down the tree. It also cleans up it's parental relations as well. <p>Because of perl's reference counting scheme and how that interacts with circular references, if you want an object to be properly reaped you should manually call &quot;DESTROY&quot;. This is especially necessary if your object has any children. See the section on &quot;CIRCULAR REFERENCES&quot; for more information.</p> </dd> 
<dt><b>fixDepth</b></dt> 
<dd>Tree::Simple will manage the depth field for you using this method. You should never need to call it on your own, however if you ever did need to, here is it. Running this method will traverse your all the sub-trees of the invocant, correcting the depth as it goes.</dd> 
<dt><b>fixHeight</b></dt> 
<dd>Tree::Simple will manage the height field for you using this method. You should never need to call it on your own, however if you ever did need to, here is it. Running this method will correct the heights of the current tree and all ancestors heights too.</dd> 
<dt><b>fixWidth</b></dt> 
<dd>Tree::Simple will manage the width field for you using this method. You should never need to call it on your own, however if you ever did need to, here is it. Running this method will correct the widths of the current tree and all ancestors widths too.</dd>
</dl> <h3>Private Methods</h3>
<p>I would not normally document private methods, but in case you need to subclass Tree::Simple, here they are.</p>
<dl> 
<dt><b>_init ($node, </b><b>$parent</b><b>, </b><b>$children</b><b>)</b></dt> 
<dd>This method is here largely to facilitate subclassing. This method is called by new to initialize the object, where new has the primary responsibility of creating the instance.</dd> 
<dt><b>_setParent ($parent)</b></dt> 
<dd>This method sets up the parental relationship. It is for internal use only.</dd> 
<dt><b>_setHeight ($child)</b></dt> 
<dd>This method will set the height field based upon the height of the given $child.</dd>
</dl> <h2>CIRCULAR REFERENCES</h2>
<p>I have revised the model by which Tree::Simple deals with circular references. In the past all circular references had to be manually destroyed by calling DESTROY. The call to DESTROY would then call DESTROY on all the children, and therefore cascade down the tree. This however was not always what was needed, nor what made sense, so I have now revised the model to handle things in what I feel is a more consistent and sane way.</p>
<p>Circular references are now managed with the simple idea that the parent makes the decisions for the child. This means that child-to-parent references are weak, while parent-to-child references are strong. So if a parent is destroyed it will force all the children to detach from it, however, if a child is destroyed it will not be detached from the parent.</p> <h3>Optional Weak References</h3>
<p>By default, you are still required to call DESTROY in order for things to happen. However I have now added the option to use weak references, which alleviates the need for the manual call to DESTROY and allows Tree::Simple to manage this automatically. This is accomplished with a compile time setting like this:</p>

<pre>  use Tree::Simple 'use_weak_refs';
</pre>
<p>And from that point on Tree::Simple will use weak references to allow for <br/> reference counting to clean things up properly.</p>
<p>For those who are unfamiliar with weak references, and how they affect the reference counts, here is a simple illustration. First is the normal model that Tree::Simple uses:</p>

<pre> +---------------+
 | Tree::Simple1 |&lt;---------------------+
 +---------------+                      |
 | parent        |                      |
 | children      |-+                    |
 +---------------+ |                    |
                   |                    |
                   |  +---------------+ |
                   +-&gt;| Tree::Simple2 | |
                      +---------------+ |
                      | parent        |-+
                      | children      |
                      +---------------+
</pre>
<p>Here, Tree::Simple1 has a reference count of 2 (one for the original variable it is assigned to, and one for the parent reference in Tree::Simple2), and Tree::Simple2 has a reference count of 1 (for the child reference in Tree::Simple1).</p>
<p>Now, with weak references:</p>

<pre> +---------------+
 | Tree::Simple1 |.......................
 +---------------+                      :
 | parent        |                      :
 | children      |-+                    : &lt;--[ weak reference ]
 +---------------+ |                    :
                   |                    :
                   |  +---------------+ :
                   +-&gt;| Tree::Simple2 | :
                      +---------------+ :
                      | parent        |..
                      | children      |
                      +---------------+
</pre>
<p>Now Tree::Simple1 has a reference count of 1 (for the variable it is assigned to) and 1 weakened reference (for the parent reference in Tree::Simple2). And Tree::Simple2 has a reference count of 1, just as before.</p> <h2>BUGS</h2>
<p>None that I am aware of. The code is pretty thoroughly tested (see &quot;CODE COVERAGE&quot; below) and is based on an (non-publicly released) module which I had used in production systems for about 3 years without incident. Of course, if you find a bug, let me know, and I will be sure to fix it.</p> <h2>CODE COVERAGE</h2>
<p>I use Devel::Cover to test the code coverage of my tests, below is the Devel::Cover report on the test suite.</p>

<pre> ---------------------------- ------ ------ ------ ------ ------ ------ ------
 File                           stmt branch   cond    sub    pod   time  total
 ---------------------------- ------ ------ ------ ------ ------ ------ ------
 Tree/Simple.pm                 99.6   96.0   92.3  100.0   97.0   95.5   98.0
 Tree/Simple/Visitor.pm        100.0   96.2   88.2  100.0  100.0    4.5   97.7
 ---------------------------- ------ ------ ------ ------ ------ ------ ------
 Total                          99.7   96.1   91.1  100.0   97.6  100.0   97.9
 ---------------------------- ------ ------ ------ ------ ------ ------ ------
</pre> <h2>SEE ALSO</h2>
<p>I have written a number of other modules which use or augment this module, they are describes below and available on CPAN.</p>
<dl> 
<dt>Tree::Parser - A module for parsing formatted files into Tree::Simple hierarchies</dt> 
 
<dt>Tree::Simple::View - For viewing Tree::Simple hierarchies in various output formats</dt> 
 
<dt>Tree::Simple::VisitorFactory - Useful Visitor objects for Tree::Simple objects</dt> 
 
<dt>Tree::Binary - If you are looking for a binary tree, check this one out</dt> 

</dl>
<p>Also, the author of Data::TreeDumper and I have worked together to make sure that <b>Tree::Simple</b> and his module work well together. If you need a quick and handy way to dump out a Tree::Simple hierarchy, this module does an excellent job (and plenty more as well).</p>
<p>I have also recently stumbled upon some packaged distributions of Tree::Simple for the various Unix flavors. Here are some links:</p>
<dl> 
<dt>FreeBSD Port - &lt;http://www.freshports.org/devel/p5-Tree-Simple/&gt;</dt> 
 
<dt>Debian Package - &lt;http://packages.debian.org/unstable/perl/libtree-simple-perl&gt;</dt> 
 
<dt>Linux RPM - &lt;http://rpmpan.sourceforge.net/Tree.html&gt;</dt> 

</dl> <h2>OTHER TREE MODULES</h2>
<p>There are a few other Tree modules out there, here is a quick comparison between <b>Tree::Simple</b> and them. Obviously I am biased, so take what I say with a grain of salt, and keep in mind, I wrote <b>Tree::Simple</b> because I could not find a Tree module that suited my needs. If <b>Tree::Simple</b> does not fit your needs, I recommend looking at these modules. Please note that I am only listing Tree::* modules I am familiar with here, if you think I have missed a module, please let me know. I have also seen a few tree-ish modules outside of the Tree::* namespace, but most of them are part of another distribution (<b>HTML::Tree</b>, <b>Pod::Tree</b>, etc) and are likely specialized in purpose.</p>
<dl> 
<dt>Tree::DAG_Node</dt> 
<dd>This module seems pretty stable and very robust with a lot of functionality. But it only comes with 1 sophisticated test, t/cut.and.paste.subtrees.t. While I am sure the author tested his code, I would feel better if I was able to see that. The module is approx. 3000 lines with POD, and 1,500 without the POD. The shear depth and detail of the documentation and the ratio of code to documentation is impressive, and not to be taken lightly. But given that it is a well known fact that the likeliness of bugs increases along side the size of the code, I do not feel comfortable with large modules like this which have no tests. <p>All this said, I am not a huge fan of the API either, I prefer the gender neutral approach in <b>Tree::Simple</b> to the mother/daughter style of <b>Tree::DAG_Node</b>. I also feel very strongly that <b>Tree::DAG_Node</b> is trying to do much more than makes sense in a single module, and is offering too many ways to do the same or similar things.</p> <p>However, of all the Tree::* modules out there, <b>Tree::DAG_Node</b> seems to be one of the favorites, so it may be worth investigating.</p> </dd> 
<dt>Tree::MultiNode</dt> 
<dd>I am not very familiar with this module, however, I have heard some good reviews of it, so I thought it deserved mention here. I believe it is based upon C++ code found in the book <i>Algorithms in C++</i> by Robert Sedgwick. It uses a number of interesting ideas, such as a ::Handle object to traverse the tree with (similar to Visitors, but also seem to be to be kind of like a cursor). However, like <b>Tree::DAG_Node</b>, it is somewhat lacking in tests and has only 6 tests in its suite. It also has one glaring bug, which is that there is currently no way to remove a child node.</dd> 
<dt>Tree::Nary</dt> 
<dd>It is a (somewhat) direct translation of the N-ary tree from the GLIB library, and the API is based on that. GLIB is a C library, which means this is a very C-ish API. That does not appeal to me, it might to you, to each their own. <p>This module is similar in intent to <b>Tree::Simple</b>. It implements a tree with <i>n</i> branches and has polymorphic node containers. It implements much of the same methods as <b>Tree::Simple</b> and a few others on top of that, but being based on a C library, is not very OO. In most of the method calls the $self argument is not used and the second argument $node is. <b>Tree::Simple</b> is a much more OO module than <b>Tree::Nary</b>, so while they are similar in functionality they greatly differ in implementation style.</p> </dd> 
<dt>Tree</dt> 
<dd>This module is pretty old, it has not been updated since Oct. 31, 1999 and is still on version 0.01. It also seems to be (from the limited documentation) a binary and a balanced binary tree, <b>Tree::Simple</b> is an <i>n</i>-ary tree, and makes no attempt to balance anything.</dd> 
<dt>Tree::Ternary</dt> 
<dd>This module is older than <b>Tree</b>, last update was Sept. 24th, 1999. It seems to be a special purpose tree, for storing and accessing strings, not general purpose like <b>Tree::Simple</b>.</dd> 
<dt>Tree::Ternary_XS</dt> 
<dd>This module is an XS implementation of the above tree type.</dd> 
<dt>Tree::Trie</dt> 
<dd>This too is a specialized tree type, it sounds similar to the <b>Tree::Ternary</b>, but it much newer (latest release in 2003). It seems specialized for the lookup and retrieval of information like a hash.</dd> 
<dt>Tree::M</dt> 
<dd>Is a wrapper for a C++ library, whereas <b>Tree::Simple</b> is pure-perl. It also seems to be a more specialized implementation of a tree, therefore not really the same as <b>Tree::Simple</b>.</dd> 
<dt>Tree::Fat</dt> 
<dd>Is a wrapper around a C library, again <b>Tree::Simple</b> is pure-perl. The author describes FAT-trees as a combination of a Tree and an array. It looks like a pretty mean and lean module, and good if you need speed and are implementing a custom data-store of some kind. The author points out too that the module is designed for embedding and there is not default embedding, so you cannot really use it &quot;out of the box&quot;.</dd>
</dl> <h2>ACKNOWLEDGEMENTS</h2>
<dl> 
<dt>Thanks to Nadim Ibn Hamouda El Khemir for making Data::TreeDumper work with <b>Tree::Simple</b>.</dt> 
 
<dt>Thanks to Brett Nuske for his idea for the &quot;getUID&quot; and &quot;setUID&quot; methods.</dt> 
 
<dt>Thanks to whomever submitted the memory leak bug to RT (#7512).</dt> 
 
<dt>Thanks to Mark Thomas for his insight into how to best handle the <i>height</i> and <i>width</i> properties without unnecessary recursion.</dt> 
 
<dt>Thanks for Mark Lawrence for the &amp;traverse post-func patch, tests and docs.</dt> 

</dl> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/ronsavage/Tree-Simple&gt;.</p> <h2>SUPPORT</h2>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;https://github.com/ronsavage/Tree-Simple/issues&gt;</p> <h2>AUTHOR</h2>
<p>Stevan Little, &lt;stevan@iinteractive.com&gt;</p>
<p>Rob Kinyon, &lt;rob@iinteractive.com&gt;</p>
<p>Ron Savage &lt;ron@savage.net.au&gt; has taken over maintenance as of V 1.19.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004-2006 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
