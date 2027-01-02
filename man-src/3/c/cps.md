---
title: "CPS(3)"
name: "cps"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cps/"
description: "\"CPS\" – manage flow of control in Continuation-Passing Style"
---

<p>&quot;CPS&quot; – manage flow of control in Continuation-Passing Style</p> <h2>OVERVIEW</h2>
<p><b>Note</b>: This module is entirely deprecated now. It is maintained for compatibility for any code still using it, but please consider rewriting to use Future instead, which offers a far neater method of representing asynchronous program and data flow. In addition, Future::AsyncAwait can further improve readability of &quot;Future&quot;-based code by letting it use the familiar kinds of Perl control structure while still being asynchronous.</p><p>At some later date this entire &quot;CPS&quot; module distribution may be deleted.</p> <p>The functions in this module implement or assist the writing of programs, or parts of them, in Continuation Passing Style (CPS). Briefly, CPS is a style of writing code where the normal call/return mechanism is replaced by explicit &quot;continuations&quot;, values passed in to functions which they should invoke, to implement return behaviour. For more detail on CPS, see the SEE ALSO section.</p>
<p>What this module implements is not in fact true CPS, as Perl does not natively support the idea of a real continuation (such as is created by a co-routine). Furthermore, for CPS to be efficient in languages that natively support it, their runtimes typically implement a lot of optimisation of CPS code, which the Perl interpreter would be unable to perform. Instead, CODE references are passed around to stand in their place. While not particularly useful for most regular cases, this becomes very useful whenever some form of asynchronous or event-based programming is being used. Continuations passed in to the body function of a control structure can be stored in the event handlers of the asynchronous or event-driven framework, so that when they are invoked later, the code continues, eventually arriving at its final answer at some point in the future.</p>
<p>In order for these examples to make sense, a fictional and simple asynchronisation framework has been invented. The exact details of operation should not be important, as it simply stands to illustrate the point. I hope its general intention should be obvious. :)</p>

<pre> read_stdin_line( \&amp;on_line ); # wait on a line from STDIN, then pass it
                               # to the handler function
</pre>
<p>This module itself provides functions that manage the flow of control through a continuation passing program. They do not directly facilitate the flow of data through a program. That can be managed by lexical variables captured by the closures passed around. See the EXAMPLES section.</p>
<p>For CPS versions of data-flow functionals, such as &quot;map&quot; and &quot;grep&quot;, see also CPS::Functional.</p> <h2>SYNOPSIS</h2>
<pre><code> use CPS qw( kloop );
 kloop( sub {
    my ( $knext, $klast ) = @_;
    print "Enter a number, or q to quit: ";
    read_stdin_line( sub {
       my ( $first ) = @_;
       chomp $first;
       return $klast-&gt;() if $first eq "q";
       print "Enter a second number: ";
       read_stdin_line( sub {
          my ( $second ) = @_;
          print "The sum is " . ( $first + $second ) . "\n";
          $knext-&gt;();
       } );
    } );
 },
 sub { exit }
 );</code></pre><h2>FUNCTIONS</h2>
<p>In all of the following functions, the &quot;\&amp;body&quot; function can provide results by invoking its continuation / one of its continuations, either synchronously or asynchronously at some point later (via some event handling or other mechanism); the next invocation of &quot;\&amp;body&quot; will not take place until the previous one exits if it is done synchronously.</p>
<p>They all take the prefix &quot;k&quot; before the name of the regular perl keyword or function they aim to replace. It is common in CPS code in other languages, such as Scheme or Haskell, to store a continuation in a variable called &quot;k&quot;. This convention is followed here.</p> <h3>kloop( \&amp;body, $k )</h3>
<p>CPS version of perl's &quot;while(true)&quot; loop. Repeatedly calls the &quot;body&quot; code until it indicates the end of the loop, then invoke $k.</p>

<pre> $body-&gt;( $knext, $klast )
    $knext-&gt;()
    $klast-&gt;()
 $k-&gt;()
</pre>
<p>If $knext is invoked, the body will be called again. If $klast is invoked, the continuation $k is invoked.</p> <h3>kwhile( \&amp;body, $k )</h3>
<p>Compatibility synonym for &quot;kloop&quot;; it was renamed after version 0.10. New code should use &quot;kloop&quot; instead.</p> <h3>kforeach( \@items, \&amp;body, $k )</h3>
<p>CPS version of perl's &quot;foreach&quot; loop. Calls the &quot;body&quot; code once for each element in @items, until either the items are exhausted or the &quot;body&quot; invokes its $klast continuation, then invoke $k.</p>

<pre> $body-&gt;( $item, $knext, $klast )
    $knext-&gt;()
    $klast-&gt;()
 $k-&gt;()
</pre> <h3>kdescendd( $root, \&amp;body, $k )</h3>
<p>CPS version of recursive descent on a tree-like structure, defined by a function, &quot;body&quot;, which when given a node in the tree, yields a list of child nodes.</p>

<pre> $body-&gt;( $node, $kmore )
    $kmore-&gt;( @child_nodes )
 $k-&gt;()
</pre>
<p>The first value to be passed into &quot;body&quot; is $root.</p>
<p>At each iteration, a node is given to the &quot;body&quot; function, and it is expected to pass a list of child nodes into its $kmore continuation. These will then be iterated over, in the order given. The tree-like structure is visited depth-first, descending fully into one subtree of a node before moving on to the next.</p>
<p>This function does not provide a way for the body to accumulate a resultant data structure to pass into its own continuation. The body is executed simply for its side-effects and its continuation is invoked with no arguments. A variable of some sort should be shared between the body and the continuation if this is required.</p> <h3>kdescendb( $root, \&amp;body, $k )</h3>
<p>A breadth-first variation of &quot;kdescendd&quot;. This function visits each child node of the parent, before iterating over all of these nodes's children, recursively until the bottom of the tree.</p> <h3>kpar( @bodies, $k )</h3>
<p>This CPS function takes a list of function bodies and calls them all immediately. Each is given its own continuation. Once every body has invoked its continuation, the main continuation $k is invoked.</p>

<pre> $body-&gt;( $kdone )
   $kdone-&gt;()
 $k-&gt;()
</pre>
<p>This allows running multiple operations in parallel, and waiting for them all to complete before continuing. It provides in a CPS form functionality similar to that provided in a more object-oriented fashion by modules such as Async::MergePoint or Event::Join.</p> <h3>kpareach( \@items, \&amp;body, $k )</h3>
<p>This CPS function takes a list of items and a function body, and calls the body immediately once for each item in the list. Each invocation is given its own continuation. Once every body has invoked its continuation, the main continuation $k is invoked.</p>

<pre> $body-&gt;( $item, $kdone )
   $kdone-&gt;()
 $k-&gt;()
</pre>
<p>This is similar to &quot;kforeach&quot;, except that the body is started concurrently for all items in the list list, rather than each item waiting for the previous to finish.</p> <h3>kseq( @bodies, $k )</h3>
<p>This CPS function takes a list of function bodies and calls them each, one at a time in sequence. Each is given a continuation to invoke, which will cause the next body to be invoked. When the last body has invoked its continuation, the main continuation $k is invoked.</p>

<pre> $body-&gt;( $kdone )
   $kdone-&gt;()
 $k-&gt;()
</pre>
<p>A benefit of this is that it allows a long operation that uses many continuation &quot;pauses&quot;, to be written without code indenting further and further to the right. Another is that it allows easy skipping of conditional parts of a computation, which would otherwise be tricky to write in a CPS form. See the EXAMPLES section.</p> <h2>GOVERNORS</h2>
<p>All of the above functions are implemented using a loop which repeatedly calls the body function until some terminating condition. By controlling the way this loop re-invokes itself, a program can control the behaviour of the functions.</p>
<p>For every one of the above functions, there also exists a variant which takes a CPS::Governor object as its first argument. These functions use the governor object to control their iteration.</p>

<pre> kloop( \&amp;body, $k )
 gkloop( $gov, \&amp;body, $k )
 kforeach( \@items, \&amp;body, $k )
 gkforeach( $gov, \@items, \&amp;body, $k )
 etc...
</pre>
<p>In this way, other governor objects can be constructed which have different running properties; such as interleaving iterations of their loop with other IO activity in an event-driven framework, or giving rate-limitation control on the speed of iteration of the loop.</p> <h2>CPS UTILITIES</h2>
<p>These function names do not begin with &quot;k&quot; because they are not themselves CPS primatives, but may be useful in CPS-oriented code.</p> <h3>$kfunc = liftk { BLOCK }</h3> <h3>$kfunc = liftk( \&amp;func )</h3>
<p>Returns a new CODE reference to a CPS-wrapped version of the code block or passed CODE reference. When $kfunc is invoked, the function &amp;func is called in list context, being passed all the arguments given to $kfunc apart from the last, expected to be its continuation. When &amp;func returns, the result is passed into the continuation.</p>

<pre> $kfunc-&gt;( @func_args, $k )
    $k-&gt;( @func_ret )
</pre>
<p>The following are equivalent</p>

<pre> print func( 1, 2, 3 );
 my $kfunc = liftk( \&amp;func );
 $kfunc-&gt;( 1, 2, 3, sub { print @_ } );
</pre>
<p>Note that the returned wrapper function only has one continuation slot in its arguments. It therefore cannot be used as the body for &quot;kloop()&quot;, &quot;kforeach()&quot; or &quot;kgenerate()&quot;, because these pass two continuations. There does not exist a &quot;natural&quot; way to lift a normal call/return function into a CPS function which requires more than one continuation, because there is no way to distinguish the different named returns.</p> <h3>$func = dropk { BLOCK } $kfunc</h3> <h3>$func = dropk $waitfunc, $kfunc</h3>
<p>Returns a new CODE reference to a plain call/return version of the passed CPS-style CODE reference. When the returned (&quot;dropped&quot;) function is called, it invokes the passed CPS function, then waits for it to invoke its continuation. When it does, the list that was passed to the continuation is returned by the dropped function. If called in scalar context, only the first value in the list is returned.</p>

<pre> $kfunc-&gt;( @func_args, $k )
    $k-&gt;( @func_ret )
 $waitfunc-&gt;()
 @func_ret = $func-&gt;( @func_args )
</pre>
<p>Given the following trivial CPS function:</p>

<pre> $kadd = sub { $_[2]-&gt;( $_[0] + $_[1] ) };
</pre>
<p>The following are equivalent</p>

<pre> $kadd-&gt;( 10, 20, sub { print &quot;The total is $_[0]\n&quot; } );
 $add = dropk { } $kadd;
 print &quot;The total is &quot;.$add-&gt;( 10, 20 ).&quot;\n&quot;;
</pre>
<p>In the general case the CPS function hasn't yet invoked its continuation by the time it returns (such as would be the case when using any sort of asynchronisation or event-driven framework). For &quot;dropk&quot; to actually work in this situation, it requires a way to run the event framework, to cause it to process events until the continuation has been invoked.</p>
<p>This is provided by the block, or the first passed CODE reference. When the returned function is invoked, it repeatedly calls the block or wait function, until the CPS function has invoked its continuation.</p> <h2>EXAMPLES</h2> <h3>Returning Data From Functions</h3>
<p>No facilities are provided directly to return data from CPS body functions in &quot;kloop&quot;, &quot;kpar&quot; and &quot;kseq&quot;. Instead, normal lexical variable capture may be used here.</p>

<pre> my $bat;
 my $ball;
 kpar(
    sub {
       my ( $k ) = @_;
       get_bat( on_bat =&gt; sub { $bat = shift; goto &amp;$k } );
    },
    sub {
       my ( $k ) = @_;
       serve_ball( on_ball =&gt; sub { $ball = shift; goto &amp;$k } );
    },
    sub {
       $bat-&gt;hit( $ball );
    },
 );
</pre>
<p>The body function can set the value of a variable that it and its final continuation both capture.</p> <h3>Using &quot;kseq&quot; For Conditionals</h3>
<p>Consider the call/return style of code</p>

<pre> A();
 if( $maybe ) {
    B();
 }
 C();
</pre>
<p>We cannot easily write this in CPS form without naming C twice</p>

<pre> kA( sub {
    $maybe ?
       kB( sub { kC() } ) :
       kC();
 } );
</pre>
<p>While not so problematic here, it could get awkward if C were in fact a large code block, or if more than a single conditional were employed in the logic; a likely scenario. A further issue is that the logical structure becomes much harder to read.</p>
<p>Using &quot;kseq&quot; allows us to name the continuation so each arm of &quot;kmaybe&quot; can invoke it indirectly.</p>

<pre> kseq(
    \&amp;kA,
    sub { my $k = shift; $maybe ? kB( $k ) : goto &amp;$k; },
    \&amp;kC
 );
</pre> <h2>SEE ALSO</h2>
<ul> <li>Future - represent an operation awaiting completion</li> <li>Future::AsyncAwait - deferred subroutine syntax for futures</li> <li>CPS::Functional - functional utilities in Continuation-Passing Style</li> <li>&lt;http://en.wikipedia.org/wiki/Continuation-passing_style&gt; on wikipedia</li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Matt S. Trout (mst) &lt;mst@shadowcat.co.uk&gt; - for the inspiration of &quot;kpareach&quot; and with apologies to for naming of the said. ;)</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
