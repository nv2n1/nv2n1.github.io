---
title: "HTML::Element::traverse(3)"
name: "html-element-traverse"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-element-traverse/"
description: "HTML::Element::traverse – discussion of HTML::Element's traverse method"
---

<p>HTML::Element::traverse – discussion of HTML::Element's traverse method</p> <h2>VERSION</h2>
<p>This document describes version 5.07 of HTML::Element::traverse, released August 31, 2017 as part of HTML-Tree.</p> <h2>SYNOPSIS</h2>
<pre><code>  # $element-&gt;traverse is unnecessary and obscure.
  #   Don't use it in new code.</code></pre><h2>DESCRIPTION</h2>
<p>&quot;HTML::Element&quot; provides a method &quot;traverse&quot; that traverses the tree and calls user-specified callbacks for each node, in pre- or post-order. However, use of the method is quite superfluous: if you want to recursively visit every node in the tree, it's almost always simpler to write a subroutine does just that, than it is to bundle up the pre- and/or post-order code in callbacks for the &quot;traverse&quot; method.</p> <h2>EXAMPLES</h2>
<p>Suppose you want to traverse at/under a node $tree and give elements an 'id' attribute unless they already have one.</p>
<p>You can use the &quot;traverse&quot; method:</p>

<pre>  {
    my $counter = 'x0000';
    $start_node-&gt;traverse(
      [ # Callbacks;
        # pre-order callback:
        sub {
          my $x = $_[0];
          $x-&gt;attr('id', $counter++) unless defined $x-&gt;attr('id');
          return HTML::Element::OK; # keep traversing
        },
        # post-order callback:
        undef
      ],
      1, # don't call the callbacks for text nodes
    );
  }
</pre>
<p>or you can just be simple and clear (and not have to understand the calling format for &quot;traverse&quot;) by writing a sub that traverses the tree by just calling itself:</p>

<pre>  {
    my $counter = 'x0000';
    sub give_id {
      my $x = $_[0];
      $x-&gt;attr('id', $counter++) unless defined $x-&gt;attr('id');
      foreach my $c ($x-&gt;content_list) {
        give_id($c) if ref $c; # ignore text nodes
      }
    };
    give_id($start_node);
  }
</pre>
<p>See, isn't that nice and clear?</p>
<p>But, if you really need to know:</p> <h2>THE TRAVERSE METHOD</h2>
<p>The &quot;traverse()&quot; method is a general object-method for traversing a tree or subtree and calling user-specified callbacks. It accepts the following syntaxes:</p>
<dl> 
<dt>$h-&gt;traverse(\&amp;callback)</dt> 
 
<dt>or $h-&gt;traverse(\&amp;callback, $ignore_text)</dt> 
 
<dt>or $h-&gt;traverse( [\&amp;pre_callback,\&amp;post_callback] , $ignore_text)</dt> 

</dl>
<p>These all mean to traverse the element and all of its children. That is, this method starts at node $h, &quot;pre-order visits&quot; $h, traverses its children, and then will &quot;post-order visit&quot; $h. &quot;Visiting&quot; means that the callback routine is called, with these arguments:</p>

<pre>    $_[0] : the node (element or text segment),
    $_[1] : a startflag, and
    $_[2] : the depth
</pre>
<p>If the $ignore_text parameter is given and true, then the pre-order call <i>will not</i> be happen for text content.</p>
<p>The startflag is 1 when we enter a node (i.e., in pre-order calls) and 0 when we leave the node (in post-order calls).</p>
<p>Note, however, that post-order calls don't happen for nodes that are text segments or are elements that are prototypically empty (like &quot;br&quot;, &quot;hr&quot;, etc.).</p>
<p>If we visit text nodes (i.e., unless $ignore_text is given and true), then when text nodes are visited, we will also pass two extra arguments to the callback:</p>

<pre>    $_[3] : the element that's the parent
             of this text node
    $_[4] : the index of this text node
             in its parent's content list
</pre>
<p>Note that you can specify that the pre-order routine can be a different routine from the post-order one:</p>

<pre>    $h-&gt;traverse( [\&amp;pre_callback,\&amp;post_callback], ...);
</pre>
<p>You can also specify that no post-order calls are to be made, by providing a false value as the post-order routine:</p>

<pre>    $h-&gt;traverse([ \&amp;pre_callback,0 ], ...);
</pre>
<p>And similarly for suppressing pre-order callbacks:</p>

<pre>    $h-&gt;traverse([ 0,\&amp;post_callback ], ...);
</pre>
<p>Note that these two syntaxes specify the same operation:</p>

<pre>    $h-&gt;traverse([\&amp;foo,\&amp;foo], ...);
    $h-&gt;traverse( \&amp;foo       , ...);
</pre>
<p>The return values from calls to your pre- or post-order routines are significant, and are used to control recursion into the tree.</p>
<p>These are the values you can return, listed in descending order of my estimation of their usefulness:</p>
<dl> 
<dt>HTML::Element::OK, 1, or any other true value</dt> 
<dd>...to keep on traversing. <p>Note that &quot;HTML::Element::OK&quot; et al are constants. So if you're running under &quot;use strict&quot; (as I hope you are), and you say: &quot;return HTML::Element::PRUEN&quot; the compiler will flag this as an error (an unallowable bareword, specifically), whereas if you spell PRUNE correctly, the compiler will not complain.</p> </dd> 
<dt>undef, 0, '0', '', or HTML::Element::PRUNE</dt> 
<dd>...to block traversing under the current element's content. (This is ignored if received from a post-order callback, since by then the recursion has already happened.) If this is returned by a pre-order callback, no post-order callback for the current node will happen. (Recall that if your callback exits with just &quot;return;&quot;, it is returning undef -- at least in scalar context, and &quot;traverse&quot; always calls your callbacks in scalar context.)</dd> 
<dt>HTML::Element::ABORT</dt> 
<dd>...to abort the whole traversal immediately. This is often useful when you're looking for just the first node in the tree that meets some criterion of yours.</dd> 
<dt>HTML::Element::PRUNE_UP</dt> 
<dd>...to abort continued traversal into this node and its parent node. No post-order callback for the current or parent node will happen.</dd> 
<dt>HTML::Element::PRUNE_SOFTLY</dt> 
<dd>Like PRUNE, except that the post-order call for the current node is not blocked.</dd>
</dl>
<p>Almost every task to do with extracting information from a tree can be expressed in terms of traverse operations (usually in only one pass, and usually paying attention to only pre-order, or to only post-order), or operations based on traversing. (In fact, many of the other methods in this class are basically calls to <b>traverse()</b> with particular arguments.)</p>
<p>The source code for HTML::Element and HTML::TreeBuilder contain several examples of the use of the &quot;traverse&quot; method to gather information about the content of trees and subtrees.</p>
<p>(Note: you should not change the structure of a tree <i>while</i> you are traversing it.)</p>
<p>[End of documentation for the &quot;traverse()&quot; method]</p> <h3>Traversing with Recursive Anonymous Routines</h3>
<p>Now, if you've been reading <i>Structure and Interpretation of Computer Programs</i> too much, maybe you even want a recursive lambda. Go ahead:</p>

<pre>  {
    my $counter = 'x0000';
    my $give_id;
    $give_id = sub {
      my $x = $_[0];
      $x-&gt;attr('id', $counter++) unless defined $x-&gt;attr('id');
      foreach my $c ($x-&gt;content_list) {
        $give_id-&gt;($c) if ref $c; # ignore text nodes
      }
    };
    $give_id-&gt;($start_node);
    undef $give_id;
  }
</pre>
<p>It's a bit nutty, and it's <i>still</i> more concise than a call to the &quot;traverse&quot; method!</p>
<p>It is left as an exercise to the reader to figure out how to do the same thing without using a $give_id symbol at all.</p>
<p>It is also left as an exercise to the reader to figure out why I undefine $give_id, above; and why I could achieved the same effect with any of:</p>

<pre>    $give_id = 'I like pie!';
   # or...
    $give_id = [];
   # or even;
    $give_id = sub { print &quot;Mmmm pie!\n&quot; };
</pre>
<p>But not:</p>

<pre>    $give_id = sub { print &quot;I'm $give_id and I like pie!\n&quot; };
   # nor...
    $give_id = \$give_id;
   # nor...
    $give_id = { 'pie' =&gt; \$give_id, 'mode' =&gt; 'a la' };
</pre> <h3>Doing Recursive Things Iteratively</h3>
<p>Note that you may at times see an iterative implementation of pre-order traversal, like so:</p>

<pre>   {
     my @to_do = ($tree); # start-node
     while(@to_do) {
       my $this = shift @to_do;
       # &quot;Visit&quot; the node:
       $this-&gt;attr('id', $counter++)
        unless defined $this-&gt;attr('id');
       unshift @to_do, grep ref $_, $this-&gt;content_list;
        # Put children on the stack -- they'll be visited next
     }
   }
</pre>
<p>This can <i>under certain circumstances</i> be more efficient than just a normal recursive routine, but at the cost of being rather obscure. It gains efficiency by avoiding the overhead of function-calling, but since there are several method dispatches however you do it (to &quot;attr&quot; and &quot;content_list&quot;), the overhead for a simple function call is insignificant.</p> <h3>Pruning and Whatnot</h3>
<p>The &quot;traverse&quot; method does have the fairly neat features of the &quot;ABORT&quot;, &quot;PRUNE_UP&quot; and &quot;PRUNE_SOFTLY&quot; signals. None of these can be implemented <i>totally</i> straightforwardly with recursive routines, but it is quite possible. &quot;ABORT&quot;-like behavior can be implemented either with using non-local returning with &quot;eval&quot;/&quot;die&quot;:</p>

<pre>  my $died_on; # if you need to know where...
  sub thing {
    ... visits $_[0]...
    ... maybe set $died_on to $_[0] and die &quot;ABORT_TRAV&quot; ...
    ... else call thing($child) for each child...
    ...any post-order visiting $_[0]...
  }
  eval { thing($node) };
  if($@) {
    if($@ =~ m&lt;^ABORT_TRAV&gt;) {
      ...it died (aborted) on $died_on...
    } else {
      die $@; # some REAL error happened
    }
  }
</pre>
<p>or you can just do it with flags:</p>

<pre>  my($abort_flag, $died_on);
  sub thing {
    ... visits $_[0]...
    ... maybe set $abort_flag = 1; $died_on = $_[0]; return;
    foreach my $c ($_[0]-&gt;content_list) {
      thing($c);
      return if $abort_flag;
    }
    ...any post-order visiting $_[0]...
    return;
  }
  $abort_flag = $died_on = undef;
  thing($node);
  ...if defined $abort_flag, it died on $died_on
</pre> <h2>SEE ALSO</h2>
<p>HTML::Element</p> <h2>AUTHOR</h2>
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
<p>You can follow or contribute to HTML-Tree's development at &lt;https://github.com/kentfredric/HTML-Tree&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000,2001 Sean M. Burke</p>
