---
title: "HTML::Element(3)"
name: "html-element"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-element/"
description: "HTML::Element – Class for objects that represent HTML elements"
---

<p>HTML::Element – Class for objects that represent HTML elements</p> <h2>VERSION</h2>
<p>This document describes version 5.07 of HTML::Element, released August 31, 2017 as part of HTML-Tree.</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTML::Element;
    $a = HTML::Element-&gt;new('a', href =&gt; 'http://www.perl.com/');
    $a-&gt;push_content("The Perl Homepage");
    $tag = $a-&gt;tag;
    print "$tag starts out as:",  $a-&gt;starttag, "\n";
    print "$tag ends as:",  $a-&gt;endtag, "\n";
    print "$tag\'s href attribute is: ", $a-&gt;attr('href'), "\n";
    $links_r = $a-&gt;extract_links();
    print "Hey, I found ", scalar(@$links_r), " links.\n";
    print "And that, as HTML, is: ", $a-&gt;as_HTML, "\n";
    $a = $a-&gt;delete;</code></pre><h2>DESCRIPTION</h2>
<p>(This class is part of the HTML::Tree dist.)</p>
<p>Objects of the HTML::Element class can be used to represent elements of HTML document trees. These objects have attributes, notably attributes that designates each element's parent and content. The content is an array of text segments and other HTML::Element objects. A tree with HTML::Element objects as nodes can represent the syntax tree for a HTML document.</p> <h2>HOW WE REPRESENT TREES</h2>
<p>Consider this HTML document:</p>

<pre>  &lt;html lang='en-US'&gt;
    &lt;head&gt;
      &lt;title&gt;Stuff&lt;/title&gt;
      &lt;meta name='author' content='Jojo'&gt;
    &lt;/head&gt;
    &lt;body&gt;
     &lt;h1&gt;I like potatoes!&lt;/h1&gt;
    &lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>Building a syntax tree out of it makes a tree-structure in memory that could be diagrammed as:</p>

<pre>                     html (lang='en-US')
                      / \
                    /     \
                  /         \
                head        body
               /\               \
             /    \               \
           /        \               \
         title     meta              h1
          |       (name='author',     |
       &quot;Stuff&quot;    content='Jojo')    &quot;I like potatoes&quot;
</pre>
<p>This is the traditional way to diagram a tree, with the &quot;root&quot; at the top, and it's this kind of diagram that people have in mind when they say, for example, that &quot;the meta element is under the head element instead of under the body element&quot;. (The same is also said with &quot;inside&quot; instead of &quot;under&quot; -- the use of &quot;inside&quot; makes more sense when you're looking at the HTML source.)</p>
<p>Another way to represent the above tree is with indenting:</p>

<pre>  html (attributes: lang='en-US')
    head
      title
        &quot;Stuff&quot;
      meta (attributes: name='author' content='Jojo')
    body
      h1
        &quot;I like potatoes&quot;
</pre>
<p>Incidentally, diagramming with indenting works much better for very large trees, and is easier for a program to generate. The &quot;$tree-&gt;dump&quot; method uses indentation just that way.</p>
<p>However you diagram the tree, it's stored the same in memory -- it's a network of objects, each of which has attributes like so:</p>

<pre>  element #1:  _tag: 'html'
               _parent: none
               _content: [element #2, element #5]
               lang: 'en-US'
  element #2:  _tag: 'head'
               _parent: element #1
               _content: [element #3, element #4]
  element #3:  _tag: 'title'
               _parent: element #2
               _content: [text segment &quot;Stuff&quot;]
  element #4   _tag: 'meta'
               _parent: element #2
               _content: none
               name: author
               content: Jojo
  element #5   _tag: 'body'
               _parent: element #1
               _content: [element #6]
  element #6   _tag: 'h1'
               _parent: element #5
               _content: [text segment &quot;I like potatoes&quot;]
</pre>
<p>The &quot;treeness&quot; of the tree-structure that these elements comprise is not an aspect of any particular object, but is emergent from the relatedness attributes (_parent and _content) of these element-objects and from how you use them to get from element to element.</p>
<p>While you could access the content of a tree by writing code that says &quot;access the 'src' attribute of the root's <i>first</i> child's <i>seventh</i> child's <i>third</i> child&quot;, you're more likely to have to scan the contents of a tree, looking for whatever nodes, or kinds of nodes, you want to do something with. The most straightforward way to look over a tree is to &quot;traverse&quot; it; an HTML::Element method (&quot;$h-&gt;traverse&quot;) is provided for this purpose; and several other HTML::Element methods are based on it.</p>
<p>(For everything you ever wanted to know about trees, and then some, see Niklaus Wirth's <i>Algorithms + Data Structures = Programs</i> or Donald Knuth's <i>The Art of Computer Programming, Volume 1</i>.)</p> <h3>Weak References</h3>
<p>TL;DR summary: &quot;use HTML::TreeBuilder 5 -weak;&quot; and forget about the &quot;delete&quot; method (except for pruning a node from a tree).</p>
<p>Because HTML::Element stores a reference to the parent element, Perl's reference-count garbage collection doesn't work properly with HTML::Element trees. Starting with version 5.00, HTML::Element uses weak references (if available) to prevent that problem. Weak references were introduced in Perl 5.6.0, but you also need a version of Scalar::Util that provides the &quot;weaken&quot; function.</p>
<p>Weak references are enabled by default. If you want to be certain they're in use, you can say &quot;use HTML::Element 5 -weak;&quot;. You must include the version number; previous versions of HTML::Element ignored the import list entirely.</p>
<p>To disable weak references, you can say &quot;use HTML::Element -noweak;&quot;. This is a global setting. <b>This feature is deprecated</b> and is provided only as a quick fix for broken code. If your code does not work properly with weak references, you should fix it immediately, as weak references may become mandatory in a future version. Generally, all you need to do is keep a reference to the root of the tree until you're done working with it.</p>
<p>Because HTML::TreeBuilder is a subclass of HTML::Element, you can also import &quot;-weak&quot; or &quot;-noweak&quot; from HTML::TreeBuilder: e.g. &quot;use HTML::TreeBuilder: 5 -weak;&quot;.</p> <h2>BASIC METHODS</h2> <h3>new</h3>
<pre>  $h = HTML::Element-&gt;new('tag', 'attrname' =&gt; 'value', ... );
</pre>
<p>This constructor method returns a new HTML::Element object. The tag name is a required argument; it will be forced to lowercase. Optionally, you can specify other initial attributes at object creation time.</p> <h3>attr</h3>
<pre>  $value = $h-&gt;attr('attr');
  $old_value = $h-&gt;attr('attr', $new_value);
</pre>
<p>Returns (optionally sets) the value of the given attribute of $h. The attribute name (but not the value, if provided) is forced to lowercase. If trying to read the value of an attribute not present for this element, the return value is undef. If setting a new value, the old value of that attribute is returned.</p>
<p>If methods are provided for accessing an attribute (like &quot;$h-&gt;tag&quot; for &quot;_tag&quot;, &quot;$h-&gt;content_list&quot;, etc. below), use those instead of calling attr &quot;$h-&gt;attr&quot;, whether for reading or setting.</p>
<p>Note that setting an attribute to &quot;undef&quot; (as opposed to &quot;&quot;, the empty string) actually deletes the attribute.</p> <h3>tag</h3>
<pre>  $tagname = $h-&gt;tag();
  $h-&gt;tag('tagname');
</pre>
<p>Returns (optionally sets) the tag name (also known as the generic identifier) for the element $h. In setting, the tag name is always converted to lower case.</p>
<p>There are four kinds of &quot;pseudo-elements&quot; that show up as HTML::Element objects:</p>
<dl> 
<dt>Comment pseudo-elements</dt> 
<dd>These are element objects with a &quot;$h-&gt;tag&quot; value of &quot;~comment&quot;, and the content of the comment is stored in the &quot;text&quot; attribute (&quot;$h-&gt;attr(&quot;text&quot;)&quot;). For example, parsing this code with HTML::TreeBuilder...  <pre>  &lt;!-- I like Pie.
     Pie is good
  --&gt;
    </pre> <p>produces an HTML::Element object with these attributes:</p>  <pre>  &quot;_tag&quot;,
  &quot;~comment&quot;,
  &quot;text&quot;,
  &quot; I like Pie.\n     Pie is good\n  &quot;
    </pre> </dd> 
<dt>Declaration pseudo-elements</dt> 
<dd>Declarations (rarely encountered) are represented as HTML::Element objects with a tag name of &quot;~declaration&quot;, and content in the &quot;text&quot; attribute. For example, this:  <pre>  &lt;!DOCTYPE foo&gt;
    </pre> <p>produces an element whose attributes include:</p>  <pre>  &quot;_tag&quot;, &quot;~declaration&quot;, &quot;text&quot;, &quot;DOCTYPE foo&quot;
    </pre> </dd> 
<dt>Processing instruction pseudo-elements</dt> 
<dd>PIs (rarely encountered) are represented as HTML::Element objects with a tag name of &quot;~pi&quot;, and content in the &quot;text&quot; attribute. For example, this:  <pre>  &lt;?stuff foo?&gt;
    </pre> <p>produces an element whose attributes include:</p>  <pre>  &quot;_tag&quot;, &quot;~pi&quot;, &quot;text&quot;, &quot;stuff foo?&quot;
    </pre> <p>(assuming a recent version of HTML::Parser)</p> </dd> 
<dt>~literal pseudo-elements</dt> 
<dd>These objects are not currently produced by HTML::TreeBuilder, but can be used to represent a &quot;super-literal&quot; -- i.e., a literal you want to be immune from escaping. (Yes, I just made that term up.) <p>That is, this is useful if you want to insert code into a tree that you plan to dump out with &quot;as_HTML&quot;, where you want, for some reason, to suppress &quot;as_HTML&quot;'s normal behavior of amp-quoting text segments.</p> <p>For example, this:</p>  <pre>  my $literal = HTML::Element-&gt;new('~literal',
    'text' =&gt; 'x &lt; 4 &amp; y &gt; 7'
  );
  my $span = HTML::Element-&gt;new('span');
  $span-&gt;push_content($literal);
  print $span-&gt;as_HTML;
    </pre> <p>prints this:</p>  <pre>  &lt;span&gt;x &lt; 4 &amp; y &gt; 7&lt;/span&gt;
    </pre> <p>Whereas this:</p>  <pre>  my $span = HTML::Element-&gt;new('span');
  $span-&gt;push_content('x &lt; 4 &amp; y &gt; 7');
    # normal text segment
  print $span-&gt;as_HTML;
    </pre> <p>prints this:</p>  <pre>  &lt;span&gt;x &amp;lt; 4 &amp;amp; y &amp;gt; 7&lt;/span&gt;
    </pre> <p>Unless you're inserting lots of pre-cooked code into existing trees, and dumping them out again, it's not likely that you'll find &quot;~literal&quot; pseudo-elements useful.</p> </dd>
</dl> <h3>parent</h3>
<pre>  $parent = $h-&gt;parent();
  $h-&gt;parent($new_parent);
</pre>
<p>Returns (optionally sets) the parent (aka &quot;container&quot;) for this element. The parent should either be undef, or should be another element.</p>
<p>You <b>should not</b> use this to directly set the parent of an element. Instead use any of the other methods under &quot;Structure-Modifying Methods&quot;, below.</p>
<p>Note that &quot;not($h-&gt;parent)&quot; is a simple test for whether $h is the root of its subtree.</p> <h3>content_list</h3>
<pre>  @content = $h-&gt;content_list();
  $num_children = $h-&gt;content_list();
</pre>
<p>Returns a list of the child nodes of this element -- i.e., what nodes (elements or text segments) are inside/under this element. (Note that this may be an empty list.)</p>
<p>In a scalar context, this returns the count of the items, as you may expect.</p> <h3>content</h3>
<pre>  $content_array_ref = $h-&gt;content(); # may return undef
</pre>
<p>This somewhat deprecated method returns the content of this element; but unlike content_list, this returns either undef (which you should understand to mean no content), or a <i>reference to the array</i> of content items, each of which is either a text segment (a string, i.e., a defined non-reference scalar value), or an HTML::Element object. Note that even if an arrayref is returned, it may be a reference to an empty array.</p>
<p>While older code should feel free to continue to use &quot;$h-&gt;content&quot;, new code should use &quot;$h-&gt;content_list&quot; in almost all conceivable cases. It is my experience that in most cases this leads to simpler code anyway, since it means one can say:</p>

<pre>    @children = $h-&gt;content_list;
</pre>
<p>instead of the inelegant:</p>

<pre>    @children = @{$h-&gt;content || []};
</pre>
<p>If you do use &quot;$h-&gt;content&quot; (or &quot;$h-&gt;content_array_ref&quot;), you should not use the reference returned by it (assuming it returned a reference, and not undef) to directly set or change the content of an element or text segment! Instead use content_refs_list or any of the other methods under &quot;Structure-Modifying Methods&quot;, below.</p> <h3>content_array_ref</h3>
<pre>  $content_array_ref = $h-&gt;content_array_ref(); # never undef
</pre>
<p>This is like &quot;content&quot; (with all its caveats and deprecations) except that it is guaranteed to return an array reference. That is, if the given node has no &quot;_content&quot; attribute, the &quot;content&quot; method would return that undef, but &quot;content_array_ref&quot; would set the given node's &quot;_content&quot; value to &quot;[]&quot; (a reference to a new, empty array), and return that.</p> <h3>content_refs_list</h3>
<pre>  @content_refs = $h-&gt;content_refs_list;
</pre>
<p>This returns a list of scalar references to each element of $h's content list. This is useful in case you want to in-place edit any large text segments without having to get a copy of the current value of that segment value, modify that copy, then use the &quot;splice_content&quot; to replace the old with the new. Instead, here you can in-place edit:</p>

<pre>    foreach my $item_r ($h-&gt;content_refs_list) {
        next if ref $$item_r;
        $$item_r =~ s/honour/honor/g;
    }
</pre>
<p>You <i>could</i> currently achieve the same affect with:</p>

<pre>    foreach my $item (@{ $h-&gt;content_array_ref }) {
        # deprecated!
        next if ref $item;
        $item =~ s/honour/honor/g;
    }
</pre>
<p>...except that using the return value of &quot;$h-&gt;content&quot; or &quot;$h-&gt;content_array_ref&quot; to do that is deprecated, and just might stop working in the future.</p> <h3>implicit</h3>
<pre>  $is_implicit = $h-&gt;implicit();
  $h-&gt;implicit($make_implicit);
</pre>
<p>Returns (optionally sets) the &quot;_implicit&quot; attribute. This attribute is a flag that's used for indicating that the element was not originally present in the source, but was added to the parse tree (by HTML::TreeBuilder, for example) in order to conform to the rules of HTML structure.</p> <h3>pos</h3>
<pre>  $pos = $h-&gt;pos();
  $h-&gt;pos($element);
</pre>
<p>Returns (and optionally sets) the &quot;_pos&quot; (for &quot;current <i>pos</i>ition&quot;) pointer of $h. This attribute is a pointer used during some parsing operations, whose value is whatever HTML::Element element at or under $h is currently &quot;open&quot;, where &quot;$h-&gt;insert_element(NEW)&quot; will actually insert a new element.</p>
<p>(This has nothing to do with the Perl function called &quot;pos&quot;, for controlling where regular expression matching starts.)</p>
<p>If you set &quot;$h-&gt;pos($element)&quot;, be sure that $element is either $h, or an element under $h.</p>
<p>If you've been modifying the tree under $h and are no longer sure &quot;$h-&gt;pos&quot; is valid, you can enforce validity with:</p>

<pre>    $h-&gt;pos(undef) unless $h-&gt;pos-&gt;is_inside($h);
</pre> <h3>all_attr</h3>
<pre>  %attr = $h-&gt;all_attr();
</pre>
<p>Returns all this element's attributes and values, as key-value pairs. This will include any &quot;internal&quot; attributes (i.e., ones not present in the original element, and which will not be represented if/when you call &quot;$h-&gt;as_HTML&quot;). Internal attributes are distinguished by the fact that the first character of their key (not value! key!) is an underscore (&quot;_&quot;).</p>
<p>Example output of &quot;$h-&gt;all_attr()&quot; : &quot;'_parent', &quot;<i>[object_value]</i>&quot; , '_tag', 'em', 'lang', 'en-US', '_content', &quot;<i>[array-ref value]</i>.</p> <h3>all_attr_names</h3>
<pre>  @names = $h-&gt;all_attr_names();
  $num_attrs = $h-&gt;all_attr_names();
</pre>
<p>Like &quot;all_attr&quot;, but only returns the names of the attributes. In scalar context, returns the number of attributes.</p>
<p>Example output of &quot;$h-&gt;all_attr_names()&quot; : &quot;'_parent', '_tag', 'lang', '_content', &quot;.</p> <h3>all_external_attr</h3>
<pre>  %attr = $h-&gt;all_external_attr();
</pre>
<p>Like &quot;all_attr&quot;, except that internal attributes are not present.</p> <h3>all_external_attr_names</h3>
<pre>  @names = $h-&gt;all_external_attr_names();
  $num_attrs = $h-&gt;all_external_attr_names();
</pre>
<p>Like &quot;all_attr_names&quot;, except that internal attributes' names are not present (or counted).</p> <h3>id</h3>
<pre>  $id = $h-&gt;id();
  $h-&gt;id($string);
</pre>
<p>Returns (optionally sets to $string) the &quot;id&quot; attribute. &quot;$h-&gt;id(undef)&quot; deletes the &quot;id&quot; attribute.</p>
<p>&quot;$h-&gt;id(...)&quot; is basically equivalent to &quot;$h-&gt;attr('id', ...)&quot;, except that when setting the attribute, this method returns the new value, not the old value.</p> <h3>idf</h3>
<pre>  $id = $h-&gt;idf();
  $h-&gt;idf($string);
</pre>
<p>Just like the &quot;id&quot; method, except that if you call &quot;$h-&gt;idf()&quot; and no &quot;id&quot; attribute is defined for this element, then it's set to a likely-to-be-unique value, and returned. (The &quot;f&quot; is for &quot;force&quot;.)</p> <h2>STRUCTURE-MODIFYING METHODS</h2>
<p>These methods are provided for modifying the content of trees by adding or changing nodes as parents or children of other nodes.</p> <h3>push_content</h3>
<pre>  $h-&gt;push_content($element_or_text, ...);
</pre>
<p>Adds the specified items to the <i>end</i> of the content list of the element $h. The items of content to be added should each be either a text segment (a string), an HTML::Element object, or an arrayref. Arrayrefs are fed thru &quot;$h-&gt;new_from_lol(that_arrayref)&quot; to convert them into elements, before being added to the content list of $h. This means you can say things concise things like:</p>

<pre>  $body-&gt;push_content(
    ['br'],
    ['ul',
      map ['li', $_], qw(Peaches Apples Pears Mangos)
    ]
  );
</pre>
<p>See the &quot;new_from_lol&quot; method's documentation, far below, for more explanation.</p>
<p>Returns $h (the element itself).</p>
<p>The push_content method will try to consolidate adjacent text segments while adding to the content list. That's to say, if $h's &quot;content_list&quot; is</p>

<pre>  ('foo bar ', $some_node, 'baz!')
</pre>
<p>and you call</p>

<pre>   $h-&gt;push_content('quack?');
</pre>
<p>then the resulting content list will be this:</p>

<pre>  ('foo bar ', $some_node, 'baz!quack?')
</pre>
<p>and not this:</p>

<pre>  ('foo bar ', $some_node, 'baz!', 'quack?')
</pre>
<p>If that latter is what you want, you'll have to override the feature of consolidating text by using splice_content, as in:</p>

<pre>  $h-&gt;splice_content(scalar($h-&gt;content_list),0,'quack?');
</pre>
<p>Similarly, if you wanted to add 'Skronk' to the beginning of the content list, calling this:</p>

<pre>   $h-&gt;unshift_content('Skronk');
</pre>
<p>then the resulting content list will be this:</p>

<pre>  ('Skronkfoo bar ', $some_node, 'baz!')
</pre>
<p>and not this:</p>

<pre>  ('Skronk', 'foo bar ', $some_node, 'baz!')
</pre>
<p>What you'd to do get the latter is:</p>

<pre>  $h-&gt;splice_content(0,0,'Skronk');
</pre> <h3>unshift_content</h3>
<pre>  $h-&gt;unshift_content($element_or_text, ...)
</pre>
<p>Just like &quot;push_content&quot;, but adds to the <i>beginning</i> of the $h element's content list.</p>
<p>The items of content to be added should each be either a text segment (a string), an HTML::Element object, or an arrayref (which is fed thru &quot;new_from_lol&quot;).</p>
<p>The unshift_content method will try to consolidate adjacent text segments while adding to the content list. See above for a discussion of this.</p>
<p>Returns $h (the element itself).</p> <h3>splice_content</h3>
<pre>  @removed = $h-&gt;splice_content($offset, $length,
                                $element_or_text, ...);
</pre>
<p>Detaches the elements from $h's list of content-nodes, starting at $offset and continuing for $length items, replacing them with the elements of the following list, if any. Returns the elements (if any) removed from the content-list. If $offset is negative, then it starts that far from the end of the array, just like Perl's normal &quot;splice&quot; function. If $length and the following list is omitted, removes everything from $offset onward.</p>
<p>The items of content to be added (if any) should each be either a text segment (a string), an arrayref (which is fed thru &quot;new_from_lol&quot;), or an HTML::Element object that's not already a child of $h.</p> <h3>detach</h3>
<pre>  $old_parent = $h-&gt;detach();
</pre>
<p>This unlinks $h from its parent, by setting its 'parent' attribute to undef, and by removing it from the content list of its parent (if it had one). The return value is the parent that was detached from (or undef, if $h had no parent to start with). Note that neither $h nor its parent are explicitly destroyed.</p> <h3>detach_content</h3>
<pre>  @old_content = $h-&gt;detach_content();
</pre>
<p>This unlinks all of $h's children from $h, and returns them. Note that these are not explicitly destroyed; for that, you can just use &quot;$h-&gt;delete_content&quot;.</p> <h3>replace_with</h3>
<pre>  $h-&gt;replace_with( $element_or_text, ... )
</pre>
<p>This replaces $h in its parent's content list with the nodes specified. The element $h (which by then may have no parent) is returned. This causes a fatal error if $h has no parent. The list of nodes to insert may contain $h, but at most once. Aside from that possible exception, the nodes to insert should not already be children of $h's parent.</p>
<p>Also, note that this method does not destroy $h if weak references are turned off -- use &quot;$h-&gt;replace_with(...)-&gt;delete&quot; if you need that.</p> <h3>preinsert</h3>
<pre>  $h-&gt;preinsert($element_or_text...);
</pre>
<p>Inserts the given nodes right BEFORE $h in $h's parent's content list. This causes a fatal error if $h has no parent. None of the given nodes should be $h or other children of $h. Returns $h.</p> <h3>postinsert</h3>
<pre>  $h-&gt;postinsert($element_or_text...)
</pre>
<p>Inserts the given nodes right AFTER $h in $h's parent's content list. This causes a fatal error if $h has no parent. None of the given nodes should be $h or other children of $h. Returns $h.</p> <h3>replace_with_content</h3>
<pre>  $h-&gt;replace_with_content();
</pre>
<p>This replaces $h in its parent's content list with its own content. The element $h (which by then has no parent or content of its own) is returned. This causes a fatal error if $h has no parent. Also, note that this does not destroy $h if weak references are turned off -- use &quot;$h-&gt;replace_with_content-&gt;delete&quot; if you need that.</p> <h3>delete_content</h3>
<pre>  $h-&gt;delete_content();
  $h-&gt;destroy_content(); # alias
</pre>
<p>Clears the content of $h, calling &quot;$h-&gt;delete&quot; for each content element. Compare with &quot;$h-&gt;detach_content&quot;.</p>
<p>Returns $h.</p>
<p>&quot;destroy_content&quot; is an alias for this method.</p> <h3>delete</h3>
<pre>  $h-&gt;delete();
  $h-&gt;destroy(); # alias
</pre>
<p>Detaches this element from its parent (if it has one) and explicitly destroys the element and all its descendants. The return value is the empty list (or &quot;undef&quot; in scalar context).</p>
<p>Before version 5.00 of HTML::Element, you had to call &quot;delete&quot; when you were finished with the tree, or your program would leak memory. This is no longer necessary if weak references are enabled, see &quot;Weak References&quot;.</p> <h3>destroy</h3>
<p>An alias for &quot;delete&quot;.</p> <h3>destroy_content</h3>
<p>An alias for &quot;delete_content&quot;.</p> <h3>clone</h3>
<pre>  $copy = $h-&gt;clone();
</pre>
<p>Returns a copy of the element (whose children are clones (recursively) of the original's children, if any).</p>
<p>The returned element is parentless. Any '_pos' attributes present in the source element/tree will be absent in the copy. For that and other reasons, the clone of an HTML::TreeBuilder object that's in mid-parse (i.e, the head of a tree that HTML::TreeBuilder is elaborating) cannot (currently) be used to continue the parse.</p>
<p>You are free to clone HTML::TreeBuilder trees, just as long as: 1) they're done being parsed, or 2) you don't expect to resume parsing into the clone. (You can continue parsing into the original; it is never affected.)</p> <h3>clone_list</h3>
<pre>  @copies = HTML::Element-&gt;clone_list(...nodes...);
</pre>
<p>Returns a list consisting of a copy of each node given. Text segments are simply copied; elements are cloned by calling &quot;$it-&gt;clone&quot; on each of them.</p>
<p>Note that this must be called as a class method, not as an instance method. &quot;clone_list&quot; will croak if called as an instance method. You can also call it like so:</p>

<pre>    ref($h)-&gt;clone_list(...nodes...)
</pre> <h3>normalize_content</h3>
<pre>  $h-&gt;normalize_content
</pre>
<p>Normalizes the content of $h -- i.e., concatenates any adjacent text nodes. (Any undefined text segments are turned into empty-strings.) Note that this does not recurse into $h's descendants.</p> <h3>delete_ignorable_whitespace</h3>
<pre>  $h-&gt;delete_ignorable_whitespace()
</pre>
<p>This traverses under $h and deletes any text segments that are ignorable whitespace. You should not use this if $h is under a &quot;&lt;pre&gt;&quot; element.</p> <h3>insert_element</h3>
<pre>  $h-&gt;insert_element($element, $implicit);
</pre>
<p>Inserts (via push_content) a new element under the element at &quot;$h-&gt;pos()&quot;. Then updates &quot;$h-&gt;pos()&quot; to point to the inserted element, unless $element is a prototypically empty element like &quot;&lt;br&gt;&quot;, &quot;&lt;hr&gt;&quot;, &quot;&lt;img&gt;&quot;, etc. The new &quot;$h-&gt;pos()&quot; is returned. This method is useful only if your particular tree task involves setting &quot;$h-&gt;pos()&quot;.</p> <h2>DUMPING METHODS</h2> <h3>dump</h3>
<pre>  $h-&gt;dump()
  $h-&gt;dump(*FH)  ; # or *FH{IO} or $fh_obj
</pre>
<p>Prints the element and all its children to STDOUT (or to a specified filehandle), in a format useful only for debugging. The structure of the document is shown by indentation (no end tags).</p> <h3>as_HTML</h3>
<pre>  $s = $h-&gt;as_HTML();
  $s = $h-&gt;as_HTML($entities);
  $s = $h-&gt;as_HTML($entities, $indent_char);
  $s = $h-&gt;as_HTML($entities, $indent_char, \%optional_end_tags);
</pre>
<p>Returns a string representing in HTML the element and its descendants. The optional argument $entities specifies a string of the entities to encode. For compatibility with previous versions, specify '&lt;&gt;&amp;' here. If omitted or undef, <i>all</i> unsafe characters are encoded as HTML entities. See HTML::Entities for details. If passed an empty string, no entities are encoded.</p>
<p>If $indent_char is specified and defined, the HTML to be output is intented, using the string you specify (which you probably should set to &quot;\t&quot;, or some number of spaces, if you specify it).</p>
<p>If &quot;\%optional_end_tags&quot; is specified and defined, it should be a reference to a hash that holds a true value for every tag name whose end tag is optional. Defaults to &quot;\%HTML::Element::optionalEndTag&quot;, which is an alias to %HTML::Tagset::optionalEndTag, which, at time of writing, contains true values for &quot;p, li, dt, dd&quot;. A useful value to pass is an empty hashref, &quot;{}&quot;, which means that no end-tags are optional for this dump. Otherwise, possibly consider copying %HTML::Tagset::optionalEndTag to a hash of your own, adding or deleting values as you like, and passing a reference to that hash.</p> <h3>as_text</h3>
<pre>  $s = $h-&gt;as_text();
  $s = $h-&gt;as_text(skip_dels =&gt; 1);
</pre>
<p>Returns a string consisting of only the text parts of the element's descendants. Any whitespace inside the element is included unchanged, but whitespace not in the tree is never added. But remember that whitespace may be ignored or compacted by HTML::TreeBuilder during parsing (depending on the value of the &quot;ignore_ignorable_whitespace&quot; and &quot;no_space_compacting&quot; attributes). Also, since whitespace is never added during parsing,</p>

<pre>  HTML::TreeBuilder-&gt;new_from_content(&quot;&lt;p&gt;a&lt;/p&gt;&lt;p&gt;b&lt;/p&gt;&quot;)
                   -&gt;as_text;
</pre>
<p>returns &quot;ab&quot;, not &quot;a b&quot; or &quot;a\nb&quot;.</p>
<p>Text under &quot;&lt;script&gt;&quot; or &quot;&lt;style&gt;&quot; elements is never included in what's returned. If &quot;skip_dels&quot; is true, then text content under &quot;&lt;del&gt;&quot; nodes is not included in what's returned.</p> <h3>as_trimmed_text</h3>
<pre>  $s = $h-&gt;as_trimmed_text(...);
  $s = $h-&gt;as_trimmed_text(extra_chars =&gt; '\xA0'); # remove &amp;nbsp;
  $s = $h-&gt;as_text_trimmed(...); # alias
</pre>
<p>This is just like &quot;as_text(...)&quot; except that leading and trailing whitespace is deleted, and any internal whitespace is collapsed.</p>
<p>This will not remove non-breaking spaces, Unicode spaces, or any other non-ASCII whitespace unless you supply the extra characters as a string argument (e.g. &quot;$h-&gt;as_trimmed_text(extra_chars =&gt; '\xA0')&quot;). &quot;extra_chars&quot; may be any string that can appear inside a character class, including ranges like &quot;a-z&quot;, POSIX character classes like &quot;[:alpha:]&quot;, and character class escapes like &quot;\p{Zs}&quot;.</p> <h3>as_XML</h3>
<pre>  $s = $h-&gt;as_XML()
</pre>
<p>Returns a string representing in XML the element and its descendants.</p>
<p>The XML is not indented.</p> <h3>as_Lisp_form</h3>
<pre>  $s = $h-&gt;as_Lisp_form();
</pre>
<p>Returns a string representing the element and its descendants as a Lisp form. Unsafe characters are encoded as octal escapes.</p>
<p>The Lisp form is indented, and contains external (&quot;href&quot;, etc.) as well as internal attributes (&quot;_tag&quot;, &quot;_content&quot;, &quot;_implicit&quot;, etc.), except for &quot;_parent&quot;, which is omitted.</p>
<p>Current example output for a given element:</p>

<pre>  (&quot;_tag&quot; &quot;img&quot; &quot;border&quot; &quot;0&quot; &quot;src&quot; &quot;pie.png&quot; &quot;usemap&quot; &quot;#main.map&quot;)
</pre> <h3>format</h3>
<pre>  $s = $h-&gt;format; # use HTML::FormatText
  $s = $h-&gt;format($formatter);
</pre>
<p>Formats text output. Defaults to HTML::FormatText.</p>
<p>Takes a second argument that is a reference to a formatter.</p> <h3>starttag</h3>
<pre>  $start = $h-&gt;starttag();
  $start = $h-&gt;starttag($entities);
</pre>
<p>Returns a string representing the complete start tag for the element. I.e., leading &quot;&lt;&quot;, tag name, attributes, and trailing &quot;&gt;&quot;. All values are surrounded with double-quotes, and appropriate characters are encoded. If $entities is omitted or undef, <i>all</i> unsafe characters are encoded as HTML entities. See HTML::Entities for details. If you specify some value for $entities, remember to include the double-quote character in it. (Previous versions of this module would basically behave as if '&amp;&quot;&gt;' were specified for $entities.) If $entities is an empty string, no entity is escaped.</p> <h3>starttag_XML</h3>
<pre>  $start = $h-&gt;starttag_XML();
</pre>
<p>Returns a string representing the complete start tag for the element.</p> <h3>endtag</h3>
<pre>  $end = $h-&gt;endtag();
</pre>
<p>Returns a string representing the complete end tag for this element. I.e., &quot;&lt;/&quot;, tag name, and &quot;&gt;&quot;.</p> <h3>endtag_XML</h3>
<pre>  $end = $h-&gt;endtag_XML();
</pre>
<p>Returns a string representing the complete end tag for this element. I.e., &quot;&lt;/&quot;, tag name, and &quot;&gt;&quot;.</p> <h2>SECONDARY STRUCTURAL METHODS</h2>
<p>These methods all involve some structural aspect of the tree; either they report some aspect of the tree's structure, or they involve traversal down the tree, or walking up the tree.</p> <h3>is_inside</h3>
<pre>  $inside = $h-&gt;is_inside('tag', $element, ...);
</pre>
<p>Returns true if the $h element is, or is contained anywhere inside an element that is any of the ones listed, or whose tag name is any of the tag names listed. You can use any mix of elements and tag names.</p> <h3>is_empty</h3>
<pre>  $empty = $h-&gt;is_empty();
</pre>
<p>Returns true if $h has no content, i.e., has no elements or text segments under it. In other words, this returns true if $h is a leaf node, AKA a terminal node. Do not confuse this sense of &quot;empty&quot; with another sense that it can have in SGML/HTML/XML terminology, which means that the element in question is of the type (like HTML's &quot;&lt;hr&gt;&quot;, &quot;&lt;br&gt;&quot;, &quot;&lt;img&gt;&quot;, etc.) that <i>can't</i> have any content.</p>
<p>That is, a particular &quot;&lt;p&gt;&quot; element may happen to have no content, so $that_p_element-&gt;is_empty will be true -- even though the prototypical &quot;&lt;p&gt;&quot; element isn't &quot;empty&quot; (not in the way that the prototypical &quot;&lt;hr&gt;&quot; element is).</p>
<p>If you think this might make for potentially confusing code, consider simply using the clearer exact equivalent: &quot;not($h-&gt;content_list)&quot;.</p> <h3>pindex</h3>
<pre>  $index = $h-&gt;pindex();
</pre>
<p>Return the index of the element in its parent's contents array, such that $h would equal</p>

<pre>  $h-&gt;parent-&gt;content-&gt;[$h-&gt;pindex]
  # or
  ($h-&gt;parent-&gt;content_list)[$h-&gt;pindex]
</pre>
<p>assuming $h isn't root. If the element $h is root, then &quot;$h-&gt;pindex&quot; returns &quot;undef&quot;.</p> <h3>left</h3>
<pre>  $element = $h-&gt;left();
  @elements = $h-&gt;left();
</pre>
<p>In scalar context: returns the node that's the immediate left sibling of $h. If $h is the leftmost (or only) child of its parent (or has no parent), then this returns undef.</p>
<p>In list context: returns all the nodes that're the left siblings of $h (starting with the leftmost). If $h is the leftmost (or only) child of its parent (or has no parent), then this returns an empty list.</p>
<p>(See also &quot;$h-&gt;preinsert(LIST)&quot;.)</p> <h3>right</h3>
<pre>  $element = $h-&gt;right();
  @elements = $h-&gt;right();
</pre>
<p>In scalar context: returns the node that's the immediate right sibling of $h. If $h is the rightmost (or only) child of its parent (or has no parent), then this returns &quot;undef&quot;.</p>
<p>In list context: returns all the nodes that're the right siblings of $h, starting with the leftmost. If $h is the rightmost (or only) child of its parent (or has no parent), then this returns an empty list.</p>
<p>(See also &quot;$h-&gt;postinsert(LIST)&quot;.)</p> <h3>address</h3>
<pre>  $address = $h-&gt;address();
  $element_or_text = $h-&gt;address($address);
</pre>
<p>The first form (with no parameter) returns a string representing the location of $h in the tree it is a member of. The address consists of numbers joined by a '.', starting with '0', and followed by the pindexes of the nodes in the tree that are ancestors of $h, starting from the top.</p>
<p>So if the way to get to a node starting at the root is to go to child 2 of the root, then child 10 of that, and then child 0 of that, and then you're there -- then that node's address is &quot;0.2.10.0&quot;.</p>
<p>As a bit of a special case, the address of the root is simply &quot;0&quot;.</p>
<p>I forsee this being used mainly for debugging, but you may find your own uses for it.</p>

<pre>  $element_or_text = $h-&gt;address($address);
</pre>
<p>This form returns the node (whether element or text-segment) at the given address in the tree that $h is a part of. (That is, the address is resolved starting from &quot;$h-&gt;root&quot;.)</p>
<p>If there is no node at the given address, this returns &quot;undef&quot;.</p>
<p>You can specify &quot;relative addressing&quot; (i.e., that indexing is supposed to start from $h and not from &quot;$h-&gt;root&quot;) by having the address start with a period -- e.g., &quot;$h-&gt;address(&quot;.3.2&quot;)&quot; will look at child 3 of $h, and child 2 of that.</p> <h3>depth</h3>
<pre>  $depth = $h-&gt;depth();
</pre>
<p>Returns a number expressing $h's depth within its tree, i.e., how many steps away it is from the root. If $h has no parent (i.e., is root), its depth is 0.</p> <h3>root</h3>
<pre>  $root = $h-&gt;root();
</pre>
<p>Returns the element that's the top of $h's tree. If $h is root, this just returns $h. (If you want to test whether $h <i>is</i> the root, instead of asking what its root is, just test &quot;not($h-&gt;parent)&quot;.)</p> <h3>lineage</h3>
<pre>  @lineage = $h-&gt;lineage();
</pre>
<p>Returns the list of $h's ancestors, starting with its parent, and then that parent's parent, and so on, up to the root. If $h is root, this returns an empty list.</p>
<p>If you simply want a count of the number of elements in $h's lineage, use &quot;$h-&gt;depth&quot;.</p> <h3>lineage_tag_names</h3>
<pre>  @names = $h-&gt;lineage_tag_names();
</pre>
<p>Returns the list of the tag names of $h's ancestors, starting with its parent, and that parent's parent, and so on, up to the root. If $h is root, this returns an empty list. Example output: &quot;('em', 'td', 'tr', 'table', 'body', 'html')&quot;</p>
<p>Equivalent to:</p>

<pre>  map { $_-&gt;tag } $h-&gt;lineage;
</pre> <h3>descendants</h3>
<pre>  @descendants = $h-&gt;descendants();
</pre>
<p>In list context, returns the list of all $h's descendant elements, listed in pre-order (i.e., an element appears before its content-elements). Text segments DO NOT appear in the list. In scalar context, returns a count of all such elements.</p> <h3>descendents</h3>
<p>This is just an alias to the &quot;descendants&quot; method, for people who can't spell.</p> <h3>find_by_tag_name</h3>
<pre>  @elements = $h-&gt;find_by_tag_name('tag', ...);
  $first_match = $h-&gt;find_by_tag_name('tag', ...);
</pre>
<p>In list context, returns a list of elements at or under $h that have any of the specified tag names. In scalar context, returns the first (in pre-order traversal of the tree) such element found, or undef if none.</p> <h3>find</h3>
<p>This is just an alias to &quot;find_by_tag_name&quot;. (There was once going to be a whole find_* family of methods, but then &quot;look_down&quot; filled that niche, so there turned out not to be much reason for the verboseness of the name &quot;find_by_tag_name&quot;.)</p> <h3>find_by_attribute</h3>
<pre>  @elements = $h-&gt;find_by_attribute('attribute', 'value');
  $first_match = $h-&gt;find_by_attribute('attribute', 'value');
</pre>
<p>In a list context, returns a list of elements at or under $h that have the specified attribute, and have the given value for that attribute. In a scalar context, returns the first (in pre-order traversal of the tree) such element found, or undef if none.</p>
<p>This method is <b>deprecated</b> in favor of the more expressive &quot;look_down&quot; method, which new code should use instead.</p> <h3>look_down</h3>
<pre>  @elements = $h-&gt;look_down( ...criteria... );
  $first_match = $h-&gt;look_down( ...criteria... );
</pre>
<p>This starts at $h and looks thru its element descendants (in pre-order), looking for elements matching the criteria you specify. In list context, returns all elements that match all the given criteria; in scalar context, returns the first such element (or undef, if nothing matched).</p>
<p>There are three kinds of criteria you can specify:</p>
<dl> 
<dt>(attr_name, attr_value)</dt> 
<dd>This means you're looking for an element with that value for that attribute. Example: &quot;alt&quot;, &quot;pix!&quot;. Consider that you can search on internal attribute values too: &quot;_tag&quot;, &quot;p&quot;.</dd> 
<dt>(attr_name, qr/.../)</dt> 
<dd>This means you're looking for an element whose value for that attribute matches the specified Regexp object.</dd> 
<dt>a coderef</dt> 
<dd>This means you're looking for elements where coderef-&gt;(each_element) returns true. Example:  <pre>  my @wide_pix_images = $h-&gt;look_down(
    _tag =&gt; &quot;img&quot;,
    alt  =&gt; &quot;pix!&quot;,
    sub { $_[0]-&gt;attr('width') &gt; 350 }
  );
    </pre> </dd>
</dl>
<p>Note that &quot;(attr_name, attr_value)&quot; and &quot;(attr_name, qr/.../)&quot; criteria are almost always faster than coderef criteria, so should presumably be put before them in your list of criteria. That is, in the example above, the sub ref is called only for elements that have already passed the criteria of having a &quot;_tag&quot; attribute with value &quot;img&quot;, and an &quot;alt&quot; attribute with value &quot;pix!&quot;. If the coderef were first, it would be called on every element, and <i>then</i> what elements pass that criterion (i.e., elements for which the coderef returned true) would be checked for their &quot;_tag&quot; and &quot;alt&quot; attributes.</p>
<p>Note that comparison of string attribute-values against the string value in &quot;(attr_name, attr_value)&quot; is case-INsensitive! A criterion of &quot;('align', 'right')&quot; <i>will</i> match an element whose &quot;align&quot; value is &quot;RIGHT&quot;, or &quot;right&quot; or &quot;rIGhT&quot;, etc.</p>
<p>Note also that &quot;look_down&quot; considers &quot;&quot; (empty-string) and undef to be different things, in attribute values. So this:</p>

<pre>  $h-&gt;look_down(&quot;alt&quot;, &quot;&quot;)
</pre>
<p>will find elements <i>with</i> an &quot;alt&quot; attribute, but where the value for the &quot;alt&quot; attribute is &quot;&quot;. But this:</p>

<pre>  $h-&gt;look_down(&quot;alt&quot;, undef)
</pre>
<p>is the same as:</p>

<pre>  $h-&gt;look_down(sub { !defined($_[0]-&gt;attr('alt')) } )
</pre>
<p>That is, it finds elements that do not have an &quot;alt&quot; attribute at all (or that do have an &quot;alt&quot; attribute, but with a value of undef -- which is not normally possible).</p>
<p>Note that when you give several criteria, this is taken to mean you're looking for elements that match <i>all</i> your criterion, not just <i>any</i> of them. In other words, there is an implicit &quot;and&quot;, not an &quot;or&quot;. So if you wanted to express that you wanted to find elements with a &quot;name&quot; attribute with the value &quot;foo&quot; <i>or</i> with an &quot;id&quot; attribute with the value &quot;baz&quot;, you'd have to do it like:</p>

<pre>  @them = $h-&gt;look_down(
    sub {
      # the lcs are to fold case
      lc($_[0]-&gt;attr('name')) eq 'foo'
      or lc($_[0]-&gt;attr('id')) eq 'baz'
    }
  );
</pre>
<p>Coderef criteria are more expressive than &quot;(attr_name, attr_value)&quot; and &quot;(attr_name, qr/.../)&quot; criteria, and all &quot;(attr_name, attr_value)&quot; and &quot;(attr_name, qr/.../)&quot; criteria could be expressed in terms of coderefs. However, &quot;(attr_name, attr_value)&quot; and &quot;(attr_name, qr/.../)&quot; criteria are a convenient shorthand. (In fact, &quot;look_down&quot; itself is basically &quot;shorthand&quot; too, since anything you can do with &quot;look_down&quot; you could do by traversing the tree, either with the &quot;traverse&quot; method or with a routine of your own. However, &quot;look_down&quot; often makes for very concise and clear code.)</p> <h3>look_up</h3>
<pre>  @elements = $h-&gt;look_up( ...criteria... );
  $first_match = $h-&gt;look_up( ...criteria... );
</pre>
<p>This is identical to &quot;$h-&gt;look_down&quot;, except that whereas &quot;$h-&gt;look_down&quot; basically scans over the list:</p>

<pre>   ($h, $h-&gt;descendants)
</pre>
<p>&quot;$h-&gt;look_up&quot; instead scans over the list</p>

<pre>   ($h, $h-&gt;lineage)
</pre>
<p>So, for example, this returns all ancestors of $h (possibly including $h itself) that are &quot;&lt;td&gt;&quot; elements with an &quot;align&quot; attribute with a value of &quot;right&quot; (or &quot;RIGHT&quot;, etc.):</p>

<pre>   $h-&gt;look_up(&quot;_tag&quot;, &quot;td&quot;, &quot;align&quot;, &quot;right&quot;);
</pre> <h3>traverse</h3>
<pre>  $h-&gt;traverse(...options...)
</pre>
<p>Lengthy discussion of HTML::Element's unnecessary and confusing &quot;traverse&quot; method has been moved to a separate file: HTML::Element::traverse</p> <h3>attr_get_i</h3>
<pre>  @values = $h-&gt;attr_get_i('attribute');
  $first_value = $h-&gt;attr_get_i('attribute');
</pre>
<p>In list context, returns a list consisting of the values of the given attribute for $h and for all its ancestors starting from $h and working its way up. Nodes with no such attribute are skipped. (&quot;attr_get_i&quot; stands for &quot;attribute get, with inheritance&quot;.) In scalar context, returns the first such value, or undef if none.</p>
<p>Consider a document consisting of:</p>

<pre>   &lt;html lang='i-klingon'&gt;
     &lt;head&gt;&lt;title&gt;Pati Pata&lt;/title&gt;&lt;/head&gt;
     &lt;body&gt;
       &lt;h1 lang='la'&gt;Stuff&lt;/h1&gt;
       &lt;p lang='es-MX' align='center'&gt;
         Foo bar baz &lt;cite&gt;Quux&lt;/cite&gt;.
       &lt;/p&gt;
       &lt;p&gt;Hooboy.&lt;/p&gt;
     &lt;/body&gt;
   &lt;/html&gt;
</pre>
<p>If $h is the &quot;&lt;cite&gt;&quot; element, &quot;$h-&gt;attr_get_i(&quot;lang&quot;)&quot; in list context will return the list &quot;('es-MX', 'i-klingon')&quot;. In scalar context, it will return the value 'es-MX'.</p>
<p>If you call with multiple attribute names...</p>

<pre>  @values = $h-&gt;attr_get_i('a1', 'a2', 'a3');
  $first_value = $h-&gt;attr_get_i('a1', 'a2', 'a3');
</pre>
<p>...in list context, this will return a list consisting of the values of these attributes which exist in $h and its ancestors. In scalar context, this returns the first value (i.e., the value of the first existing attribute from the first element that has any of the attributes listed). So, in the above example,</p>

<pre>  $h-&gt;attr_get_i('lang', 'align');
</pre>
<p>will return:</p>

<pre>   ('es-MX', 'center', 'i-klingon') # in list context
  or
   'es-MX' # in scalar context.
</pre>
<p>But note that this:</p>

<pre> $h-&gt;attr_get_i('align', 'lang');
</pre>
<p>will return:</p>

<pre>   ('center', 'es-MX', 'i-klingon') # in list context
  or
   'center' # in scalar context.
</pre> <h3>tagname_map</h3>
<pre>  $hash_ref = $h-&gt;tagname_map();
</pre>
<p>Scans across $h and all its descendants, and makes a hash (a reference to which is returned) where each entry consists of a key that's a tag name, and a value that's a reference to a list to all elements that have that tag name. I.e., this method returns:</p>

<pre>   {
     # Across $h and all descendants...
     'a'   =&gt; [ ...list of all &lt;a&gt;   elements... ],
     'em'  =&gt; [ ...list of all &lt;em&gt;  elements... ],
     'img' =&gt; [ ...list of all &lt;img&gt; elements... ],
   }
</pre>
<p>(There are entries in the hash for only those tagnames that occur at/under $h -- so if there's no &quot;&lt;img&gt;&quot; elements, there'll be no &quot;img&quot; entry in the returned hashref.)</p>
<p>Example usage:</p>

<pre>    my $map_r = $h-&gt;tagname_map();
    my @heading_tags = sort grep m/^h\d$/s, keys %$map_r;
    if(@heading_tags) {
      print &quot;Heading levels used: @heading_tags\n&quot;;
    } else {
      print &quot;No headings.\n&quot;
    }
</pre> <h3>extract_links</h3>
<pre>  $links_array_ref = $h-&gt;extract_links();
  $links_array_ref = $h-&gt;extract_links(@wantedTypes);
</pre>
<p>Returns links found by traversing the element and all of its children and looking for attributes (like &quot;href&quot; in an &quot;&lt;a&gt;&quot; element, or &quot;src&quot; in an &quot;&lt;img&gt;&quot; element) whose values represent links. The return value is a <i>reference</i> to an array. Each element of the array is reference to an array with <i>four</i> items: the link-value, the element that has the attribute with that link-value, and the name of that attribute, and the tagname of that element. (Example: &quot;['http://www.suck.com/',&quot; <i></i><i>$elem_obj</i><i></i> &quot;, 'href', 'a']&quot;.) You may or may not end up using the element itself -- for some purposes, you may use only the link value.</p>
<p>You might specify that you want to extract links from just some kinds of elements (instead of the default, which is to extract links from <i>all</i> the kinds of elements known to have attributes whose values represent links). For instance, if you want to extract links from only &quot;&lt;a&gt;&quot; and &quot;&lt;img&gt;&quot; elements, you could code it like this:</p>

<pre>  for (@{  $e-&gt;extract_links('a', 'img')  }) {
      my($link, $element, $attr, $tag) = @$_;
      print
        &quot;Hey, there's a $tag that links to &quot;,
        $link, &quot;, in its $attr attribute, at &quot;,
        $element-&gt;address(), &quot;.\n&quot;;
  }
</pre> <h3>simplify_pres</h3>
<pre>  $h-&gt;simplify_pres();
</pre>
<p>In text bits under PRE elements that are at/under $h, this routine nativizes all newlines, and expands all tabs.</p>
<p>That is, if you read a file with lines delimited by &quot;\cm\cj&quot;'s, the text under PRE areas will have &quot;\cm\cj&quot;'s instead of &quot;\n&quot;'s. Calling &quot;$h-&gt;simplify_pres&quot; on such a tree will turn &quot;\cm\cj&quot;'s into &quot;\n&quot;'s.</p>
<p>Tabs are expanded to however many spaces it takes to get to the next 8th column -- the usual way of expanding them.</p> <h3>same_as</h3>
<pre>  $equal = $h-&gt;same_as($i)
</pre>
<p>Returns true if $h and $i are both elements representing the same tree of elements, each with the same tag name, with the same explicit attributes (i.e., not counting attributes whose names start with &quot;_&quot;), and with the same content (textual, comments, etc.).</p>
<p>Sameness of descendant elements is tested, recursively, with &quot;$child1-&gt;same_as($child_2)&quot;, and sameness of text segments is tested with &quot;$segment1 eq $segment2&quot;.</p> <h3>new_from_lol</h3>
<pre>  $h = HTML::Element-&gt;new_from_lol($array_ref);
  @elements = HTML::Element-&gt;new_from_lol($array_ref, ...);
</pre>
<p>Recursively constructs a tree of nodes, based on the (non-cyclic) data structure represented by each $array_ref, where that is a reference to an array of arrays (of arrays (of arrays (etc.))).</p>
<p>In each arrayref in that structure, different kinds of values are treated as follows:</p>
<ul> <li>Arrayrefs <p>Arrayrefs are considered to designate a sub-tree representing children for the node constructed from the current arrayref.</p> </li> <li>Hashrefs <p>Hashrefs are considered to contain attribute-value pairs to add to the element to be constructed from the current arrayref</p> </li> <li>Text segments <p>Text segments at the start of any arrayref will be considered to specify the name of the element to be constructed from the current arrayref; all other text segments will be considered to specify text segments as children for the current arrayref.</p> </li> <li>Elements <p>Existing element objects are either inserted into the treelet constructed, or clones of them are. That is, when the lol-tree is being traversed and elements constructed based what's in it, if an existing element object is found, if it has no parent, then it is added directly to the treelet constructed; but if it has a parent, then &quot;$that_node-&gt;clone&quot; is added to the treelet at the appropriate place.</p> </li>
</ul>
<p>An example will hopefully make this more obvious:</p>

<pre>  my $h = HTML::Element-&gt;new_from_lol(
    ['html',
      ['head',
        [ 'title', 'I like stuff!' ],
      ],
      ['body',
        {'lang', 'en-JP', _implicit =&gt; 1},
        'stuff',
        ['p', 'um, p &lt; 4!', {'class' =&gt; 'par123'}],
        ['div', {foo =&gt; 'bar'}, '123'],
      ]
    ]
  );
  $h-&gt;dump;
</pre>
<p>Will print this:</p>

<pre>  &lt;html&gt; @0
    &lt;head&gt; @0.0
      &lt;title&gt; @0.0.0
        &quot;I like stuff!&quot;
    &lt;body lang=&quot;en-JP&quot;&gt; @0.1 (IMPLICIT)
      &quot;stuff&quot;
      &lt;p class=&quot;par123&quot;&gt; @0.1.1
        &quot;um, p &lt; 4!&quot;
      &lt;div foo=&quot;bar&quot;&gt; @0.1.2
        &quot;123&quot;
</pre>
<p>And printing $h-&gt;as_HTML will give something like:</p>

<pre>  &lt;html&gt;&lt;head&gt;&lt;title&gt;I like stuff!&lt;/title&gt;&lt;/head&gt;
  &lt;body lang=&quot;en-JP&quot;&gt;stuff&lt;p class=&quot;par123&quot;&gt;um, p &amp;lt; 4!
  &lt;div foo=&quot;bar&quot;&gt;123&lt;/div&gt;&lt;/body&gt;&lt;/html&gt;
</pre>
<p>You can even do fancy things with &quot;map&quot;:</p>

<pre>  $body-&gt;push_content(
    # push_content implicitly calls new_from_lol on arrayrefs...
    ['br'],
    ['blockquote',
      ['h2', 'Pictures!'],
      map ['p', $_],
      $body2-&gt;look_down(&quot;_tag&quot;, &quot;img&quot;),
        # images, to be copied from that other tree.
    ],
    # and more stuff:
    ['ul',
      map ['li', ['a', {'href'=&gt;&quot;$_.png&quot;}, $_ ] ],
      qw(Peaches Apples Pears Mangos)
    ],
  );
</pre>
<p>In scalar context, you must supply exactly one arrayref. In list context, you can pass a list of arrayrefs, and new_from_lol will return a list of elements, one for each arrayref.</p>

<pre>  @elements = HTML::Element-&gt;new_from_lol(
    ['hr'],
    ['p', 'And there, on the door, was a hook!'],
  );
   # constructs two elements.
</pre> <h3>objectify_text</h3>
<pre>  $h-&gt;objectify_text();
</pre>
<p>This turns any text nodes under $h from mere text segments (strings) into real objects, pseudo-elements with a tag-name of &quot;~text&quot;, and the actual text content in an attribute called &quot;text&quot;. (For a discussion of pseudo-elements, see the &quot;tag&quot; method, far above.) This method is provided because, for some purposes, it is convenient or necessary to be able, for a given text node, to ask what element is its parent; and clearly this is not possible if a node is just a text string.</p>
<p>Note that these &quot;~text&quot; objects are not recognized as text nodes by methods like &quot;as_text&quot;. Presumably you will want to call &quot;$h-&gt;objectify_text&quot;, perform whatever task that you needed that for, and then call &quot;$h-&gt;deobjectify_text&quot; before calling anything like &quot;$h-&gt;as_text&quot;.</p> <h3>deobjectify_text</h3>
<pre>  $h-&gt;deobjectify_text();
</pre>
<p>This undoes the effect of &quot;$h-&gt;objectify_text&quot;. That is, it takes any &quot;~text&quot; pseudo-elements in the tree at/under $h, and deletes each one, replacing each with the content of its &quot;text&quot; attribute.</p>
<p>Note that if $h itself is a &quot;~text&quot; pseudo-element, it will be destroyed -- a condition you may need to treat specially in your calling code (since it means you can't very well do anything with $h after that). So that you can detect that condition, if $h is itself a &quot;~text&quot; pseudo-element, then this method returns the value of the &quot;text&quot; attribute, which should be a defined value; in all other cases, it returns undef.</p>
<p>(This method assumes that no &quot;~text&quot; pseudo-element has any children.)</p> <h3>number_lists</h3>
<pre>  $h-&gt;number_lists();
</pre>
<p>For every UL, OL, DIR, and MENU element at/under $h, this sets a &quot;_bullet&quot; attribute for every child LI element. For LI children of an OL, the &quot;_bullet&quot; attribute's value will be something like &quot;4.&quot;, &quot;d.&quot;, &quot;D.&quot;, &quot;IV.&quot;, or &quot;iv.&quot;, depending on the OL element's &quot;type&quot; attribute. LI children of a UL, DIR, or MENU get their &quot;_bullet&quot; attribute set to &quot;*&quot;. There should be no other LIs (i.e., except as children of OL, UL, DIR, or MENU elements), and if there are, they are unaffected.</p> <h3>has_insane_linkage</h3>
<pre>  $h-&gt;has_insane_linkage
</pre>
<p>This method is for testing whether this element or the elements under it have linkage attributes (_parent and _content) whose values are deeply aberrant: if there are undefs in a content list; if an element appears in the content lists of more than one element; if the _parent attribute of an element doesn't match its actual parent; or if an element appears as its own descendant (i.e., if there is a cyclicity in the tree).</p>
<p>This returns empty list (or false, in scalar context) if the subtree's linkage methods are sane; otherwise it returns two items (or true, in scalar context): the element where the error occurred, and a string describing the error.</p>
<p>This method is provided is mainly for debugging and troubleshooting -- it should be <i>quite impossible</i> for any document constructed via HTML::TreeBuilder to parse into a non-sane tree (since it's not the content of the tree per se that's in question, but whether the tree in memory was properly constructed); and it <i>should</i> be impossible for you to produce an insane tree just thru reasonable use of normal documented structure-modifying methods. But if you're constructing your own trees, and your program is going into infinite loops as during calls to <b>traverse()</b> or any of the secondary structural methods, as part of debugging, consider calling &quot;has_insane_linkage&quot; on the tree.</p> <h3>element_class</h3>
<pre>  $classname = $h-&gt;element_class();
</pre>
<p>This method returns the class which will be used for new elements. It defaults to HTML::Element, but can be overridden by subclassing or esoteric means best left to those will will read the source and then not complain when those esoteric means change. (Just subclass.)</p> <h2>CLASS METHODS</h2> <h3>Use_Weak_Refs</h3>
<pre>  $enabled = HTML::Element-&gt;Use_Weak_Refs;
  HTML::Element-&gt;Use_Weak_Refs( $enabled );
</pre>
<p>This method allows you to check whether weak reference support is enabled, and to enable or disable it. For details, see &quot;Weak References&quot;. $enabled is true if weak references are enabled.</p>
<p>You should not switch this in the middle of your program, and you probably shouldn't use it at all. Existing trees are not affected by this method (until you start modifying nodes in them).</p>
<p>Throws an exception if you attempt to enable weak references and your Perl or Scalar::Util does not support them.</p>
<p>Disabling weak reference support is deprecated.</p> <h2>SUBROUTINES</h2> <h3>Version</h3>
<p>This subroutine is deprecated. Please use the standard VERSION method (e.g. &quot;HTML::Element-&gt;VERSION&quot;) instead.</p> <h3>ABORT OK PRUNE PRUNE_SOFTLY PRUNE_UP</h3>
<p>Constants for signalling back to the traverser</p> <h2>BUGS</h2>
<p>* If you want to free the memory associated with a tree built of HTML::Element nodes, and you have disabled weak references, then you will have to delete it explicitly using the &quot;delete&quot; method. See &quot;Weak References&quot;.</p>
<p>* There's almost nothing to stop you from making a &quot;tree&quot; with cyclicities (loops) in it, which could, for example, make the traverse method go into an infinite loop. So don't make cyclicities! (If all you're doing is parsing HTML files, and looking at the resulting trees, this will never be a problem for you.)</p>
<p>* There's no way to represent comments or processing directives in a tree with HTML::Elements. Not yet, at least.</p>
<p>* There's (currently) nothing to stop you from using an undefined value as a text segment. If you're running under &quot;perl -w&quot;, however, this may make HTML::Element's code produce a slew of warnings.</p> <h2>NOTES ON SUBCLASSING</h2>
<p>You are welcome to derive subclasses from HTML::Element, but you should be aware that the code in HTML::Element makes certain assumptions about elements (and I'm using &quot;element&quot; to mean ONLY an object of class HTML::Element, or of a subclass of HTML::Element):</p>
<p>* The value of an element's _parent attribute must either be undef or otherwise false, or must be an element.</p>
<p>* The value of an element's _content attribute must either be undef or otherwise false, or a reference to an (unblessed) array. The array may be empty; but if it has items, they must ALL be either mere strings (text segments), or elements.</p>
<p>* The value of an element's _tag attribute should, at least, be a string of printable characters.</p>
<p>Moreover, bear these rules in mind:</p>
<p>* Do not break encapsulation on objects. That is, access their contents only thru $obj-&gt;attr or more specific methods.</p>
<p>* You should think twice before completely overriding any of the methods that HTML::Element provides. (Overriding with a method that calls the superclass method is not so bad, though.)</p> <h2>SEE ALSO</h2>
<p>HTML::Tree; HTML::TreeBuilder; HTML::AsSubs; HTML::Tagset; and, for the morbidly curious, HTML::Element::traverse.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Mark-Jason Dominus for a POD suggestion.</p> <h2>AUTHOR</h2>
<p>Current maintainers:</p>
<ul> <li>Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;</li> <li>Jeff Fearn &quot;&lt;jfearn AT cpan.org&gt;&quot;</li>
</ul>
<p>Original HTML-Tree author:</p>
<dl> 
<dt>•</dt> 
<dd>Gisle Aas</dd>
</dl>
<p>Former maintainers:</p>
<ul> <li>Sean M. Burke</li> <li>Andy Lester</li> <li>Pete Krawczyk &quot;&lt;petek AT cpan.org&gt;&quot;</li>
</ul>
<p>You can follow or contribute to HTML-Tree's development at &lt;https://github.com/kentfredric/HTML-Tree&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 1995-1998 Gisle Aas, 1999-2004 Sean M. Burke, 2005 Andy Lester, 2006 Pete Krawczyk, 2010 Jeff Fearn, 2012 Christopher J. Madsen.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The programs in this library are distributed in the hope that they will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
