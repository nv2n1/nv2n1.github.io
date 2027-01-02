---
title: "Future::Phrasebook(3)"
name: "future-phrasebook"
section: "3"
letter: "f"
url: "/docs/linux/man/3-future-phrasebook/"
description: "\"Future::Phrasebook\" – coding examples for \"Future\" and \"Future::Utils\""
---

<p>&quot;Future::Phrasebook&quot; – coding examples for &quot;Future&quot; and &quot;Future::Utils&quot;</p>
<p>This documentation-only module provides a phrasebook-like approach to giving examples on how to use Future and Future::Utils to structure Future-driven asynchronous or concurrent logic. As with any inter-dialect phrasebook it is structured into pairs of examples; each given first in a traditional call/return Perl style, and second in a style using Futures. In each case, the generic function or functions in the example are named in &quot;ALL_CAPITALS()&quot; to make them stand out.</p>
<p>In the examples showing use of Futures, any function that is expected to return a &quot;Future&quot; instance is named with a leading &quot;F_&quot; prefix. Each example is also constructed so as to yield an overall future in a variable called &quot;$f&quot;, which represents the entire operation.</p> <h2>SEQUENCING</h2>
<p>The simplest example of a sequencing operation is simply running one piece of code, then immediately running a second. In call/return code we can just place one after the other.</p>

<pre> FIRST();
 SECOND();
</pre>
<p>Using a Future it is necessary to await the result of the first &quot;Future&quot; before calling the second.</p>

<pre> my $f = F_FIRST()
    -&gt;then( sub { F_SECOND(); } );
</pre>
<p>Here, the anonymous closure is invoked once the &quot;Future&quot; returned by F_FIRST() succeeds. Because &quot;then&quot; invokes the code block only if the first Future succeeds, it shortcircuits around failures similar to the way that die() shortcircuits around thrown exceptions. A &quot;Future&quot; representing the entire combination is returned by the method.</p>
<p>Because the &quot;then&quot; method itself returns a &quot;Future&quot; representing the overall operation, it can itself be further chained.</p>

<pre> FIRST();
 SECOND();
 THIRD();
</pre>

<pre> my $f = F_FIRST()
    -&gt;then( sub { F_SECOND(); } )
    -&gt;then( sub { F_THIRD(); } );
</pre>
<p>See below for examples of ways to handle exceptions.</p> <h3>Passing Results</h3>
<p>Often the result of one function can be passed as an argument to another function.</p>

<pre> OUTER( INNER() );
</pre>
<p>The result of the first &quot;Future&quot; is passed into the code block given to the &quot;then&quot; method.</p>

<pre> my $f = F_INNER()
    -&gt;then( sub { F_OUTER( @_ ) } );
</pre> <h2>CONDITIONALS</h2>
<p>It may be that the result of one function call is used to determine whether or not another operation is taken.</p>

<pre> if( COND() == $value ) {
    ACTION();
 }
</pre>
<p>Because the &quot;then_with_f&quot; code block is given the first future in addition to its results it can decide whether to call the second function to return a new future, or simply return the one it was given.</p>

<pre> my $f = F_COND()
    -&gt;then_with_f( sub {
       my ( $f_cond, $result ) = @_;
       if( $result == $value ) {
          return F_ACTION();
       }
       else {
          return $f_cond;
       }
    });
</pre> <h2>EXCEPTION HANDLING</h2>
<p>In regular call/return style code, if any function throws an exception, the remainder of the block is not executed, the containing &quot;try&quot; or &quot;eval&quot; is aborted, and control is passed to the corresponding &quot;catch&quot; or line after the &quot;eval&quot;.</p>

<pre> try {
    FIRST();
 }
 catch {
    my $e = $_;
    ERROR( $e );
 };
</pre>
<p>The &quot;else&quot; method on a &quot;Future&quot; can be used here. It behaves similar to &quot;then&quot;, but is only invoked if the initial &quot;Future&quot; fails; not if it succeeds.</p>

<pre> my $f = F_FIRST()
    -&gt;else( sub { F_ERROR( @_ ); } );
</pre>
<p>Alternatively, the second argument to the &quot;then&quot; method can be applied, which is invoked only on case of failure.</p>

<pre> my $f = F_FIRST()
    -&gt;then( undef, sub { F_ERROR( @_ ); } );
</pre>
<p>Often it may be the case that the failure-handling code is in fact immediate, and doesn't return a &quot;Future&quot;. In that case, the &quot;else&quot; code block can return an immediate &quot;Future&quot; instance.</p>

<pre> my $f = F_FIRST()
    -&gt;else( sub {
       ERROR( @_ );
       return Future-&gt;done;
    });
</pre>
<p>Sometimes the failure handling code simply needs to be aware of the failure, but rethrow it further up.</p>

<pre> try {
    FIRST();
 }
 catch {
    my $e = $_;
    ERROR( $e );
    die $e;
 };
</pre>
<p>In this case, while the &quot;else&quot; block could return a new &quot;Future&quot; failed with the same exception, the &quot;else_with_f&quot; block is passed the failed &quot;Future&quot; itself in addition to the failure details so it can just return that.</p>

<pre> my $f = F_FIRST()
    -&gt;else_with_f( sub {
       my ( $f1, @failure ) = @_;
       ERROR( @failure );
       return $f1;
    });
</pre>
<p>The &quot;followed_by&quot; method is similar again, though it invokes the code block regardless of the success or failure of the initial &quot;Future&quot;. It can be used to create &quot;finally&quot; semantics. By returning the &quot;Future&quot; instance that it was passed, the &quot;followed_by&quot; code ensures it doesn't affect the result of the operation.</p>

<pre> try {
    FIRST();
 }
 catch {
    ERROR( $_ );
 }
 finally {
    CLEANUP();
 };
</pre>

<pre> my $f = F_FIRST()
    -&gt;else( sub {
       ERROR( @_ );
       return Future-&gt;done;
    })
    -&gt;followed_by( sub {
       CLEANUP();
       return shift;
    });
</pre> <h2>ITERATION</h2>
<p>To repeat a single block of code multiple times, a &quot;while&quot; block is often used.</p>

<pre> while( COND() ) {
    FUNC();
 }
</pre>
<p>The &quot;Future::Utils::repeat&quot; function can be used to repeatedly iterate a given &quot;Future&quot;-returning block of code until its ending condition is satisfied.</p>

<pre> use Future::Utils qw( repeat );
 my $f = repeat {
    F_FUNC();
 } while =&gt; sub { COND() };
</pre>
<p>Unlike the statement nature of perl's &quot;while&quot; block, this &quot;repeat&quot; &quot;Future&quot; can yield a value; the value returned by &quot;$f-&gt;get&quot; is the result of the final trial of the code block.</p>
<p>Here, the condition function it expected to return its result immediately. If the repeat condition function itself returns a &quot;Future&quot;, it can be combined along with the loop body. The trial &quot;Future&quot; returned by the code block is passed to the &quot;while&quot; condition function.</p>

<pre> my $f = repeat {
    F_FUNC()
       -&gt;followed_by( sub { F_COND(); } );
 } while =&gt; sub { shift-&gt;result };
</pre>
<p>The condition can be negated by using &quot;until&quot; instead</p>

<pre> until( HALTING_COND() ) {
    FUNC();
 }
</pre>

<pre> my $f = repeat {
    F_FUNC();
 } until =&gt; sub { HALTING_COND() };
</pre> <h3>Iterating with Exceptions</h3>
<p>Technically, this loop isn't quite the same as the equivalent &quot;while&quot; loop in plain Perl, because the &quot;while&quot; loop will also stop executing if the code within it throws an exception. This can be handled in &quot;repeat&quot; by testing for a failed &quot;Future&quot; in the &quot;until&quot; condition.</p>

<pre> while(1) {
    TRIAL();
 }
</pre>

<pre> my $f = repeat {
    F_TRIAL();
 } until =&gt; sub { shift-&gt;failure };
</pre>
<p>When a repeat loop is required to retry a failure, the &quot;try_repeat&quot; function should be used. Currently this function behaves equivalently to &quot;repeat&quot;, except that it will not print a warning if it is asked to retry after a failure, whereas this behaviour is now deprecated for the regular &quot;repeat&quot; function so that yields a warning.</p>

<pre> my $f = try_repeat {
    F_TRIAL();
 } while =&gt; sub { shift-&gt;failure };
</pre>
<p>Another variation is the &quot;try_repeat_until_success&quot; function, which provides a convenient shortcut to calling &quot;try_repeat&quot; with a condition that makes another attempt each time the previous one fails; stopping once it achieves a successful result.</p>

<pre> while(1) {
    eval { TRIAL(); 1 } and last;
 }
</pre>

<pre> my $f = try_repeat_until_success {
    F_TRIAL();
 };
</pre> <h3>Iterating over a List</h3>
<p>A variation on the idea of the &quot;while&quot; loop is the &quot;foreach&quot; loop; a loop that executes once for each item in a given list, with a variable set to one value from that list each time.</p>

<pre> foreach my $thing ( @THINGS ) {
    INSPECT( $thing );
 }
</pre>
<p>This can be performed with &quot;Future&quot; using the &quot;foreach&quot; parameter to the &quot;repeat&quot; function. When this is in effect, the block of code is passed each item of the given list as the first parameter.</p>

<pre> my $f = repeat {
    my $thing = shift;
    F_INSPECT( $thing );
 } foreach =&gt; \@THINGS;
</pre> <h3>Recursing over a Tree</h3>
<p>A regular call/return function can use recursion to walk over a tree-shaped structure, where each item yields a list of child items.</p>

<pre> sub WALK
 {
    my ( $item ) = @_;
    ...
    WALK($_) foreach CHILDREN($item);
 }
</pre>
<p>This recursive structure can be turned into a while()-based repeat loop by using an array to store the remaining items to walk into, instead of using the perl stack directly:</p>

<pre> sub WALK
 {
    my @more = ( $root );
    while( @more ) {
       my $item = shift @more;
       ...
       unshift @more, CHILDREN($item)
    }
 }
</pre>
<p>This arrangement then allows us to use &quot;fmap_void&quot; to walk this structure using Futures, possibly concurrently. A lexical array variable is captured that holds the stack of remaining items, which is captured by the item code so it can &quot;unshift&quot; more into it, while also being used as the actual &quot;fmap&quot; control array.</p>

<pre> my @more = ( $root );
 my $f = fmap_void {
    my $item = shift;
    ...-&gt;on_done( sub {
       unshift @more, @CHILDREN;
    })
 } foreach =&gt; \@more;
</pre>
<p>By choosing to either &quot;unshift&quot; or &quot;push&quot; more items onto this list, the tree can be walked in either depth-first or breadth-first order.</p> <h2>SHORT-CIRCUITING</h2>
<p>Sometimes a result is determined that should be returned through several levels of control structure. Regular Perl code has such keywords as &quot;return&quot; to return a value from a function immediately, or &quot;last&quot; for immediately stopping execution of a loop.</p>

<pre> sub func {
    foreach my $item ( @LIST ) {
       if( COND($item) ) {
          return $item;
       }
    }
    return MAKE_NEW_ITEM();
 }
</pre>
<p>The &quot;Future::Utils::call_with_escape&quot; function allows this general form of control flow, by calling a block of code that is expected to return a future, and itself returning a future. Under normal circumstances the result of this future propagates through to the one returned by &quot;call_with_escape&quot;.</p>
<p>However, the code is also passed in a future value, called here the &quot;escape future&quot;. If the code captures this future and completes it (either by calling &quot;done&quot; or &quot;fail&quot;), then the overall returned future immediately completes with that result instead, and the future returned by the code block is cancelled.</p>

<pre> my $f = call_with_escape {
    my $escape_f = shift;
    ( repeat {
       my $item = shift;
       COND($item)-&gt;then( sub {
          my ( $result ) = @_;
          if( $result ) {
             $escape_f-&gt;done( $item );
          }
          return Future-&gt;done;
       })
    } foreach =&gt; \@ITEMS )-&gt;then( sub {
       MAKE_NEW_ITEM();
    });
 };
</pre>
<p>Here, if $escape_f is completed by the condition test, the future chain returned by the code (that is, the &quot;then&quot; chain of the &quot;repeat&quot; block followed by MAKE_NEW_ITEM()) will be cancelled, and $f itself will receive this result.</p> <h2>CONCURRENCY</h2>
<p>This final section of the phrasebook demonstrates a number of abilities that are simple to do with &quot;Future&quot; but can't easily be done with regular call/return style programming, because they all involve an element of concurrency. In these examples the comparison with regular call/return code will be somewhat less accurate because of the inherent ability for the &quot;Future&quot;-using version to behave concurrently.</p> <h3>Waiting on Multiple Functions</h3>
<p>The &quot;Future-&gt;wait_all&quot; constructor creates a &quot;Future&quot; that waits for all of the component futures to complete. This can be used to form a sequence with concurrency.</p>

<pre> { FIRST_A(); FIRST_B() }
 SECOND();
</pre>

<pre> my $f = Future-&gt;wait_all( FIRST_A(), FIRST_B() )
    -&gt;then( sub { SECOND() } );
</pre>
<p>Unlike in the call/return case, this can perform the work of FIRST_A() and FIRST_B() concurrently, only proceeding to SECOND() when both are ready.</p>
<p>The result of the &quot;wait_all&quot; &quot;Future&quot; is the list of its component &quot;Future&quot;s. This can be used to obtain the results.</p>

<pre> SECOND( FIRST_A(), FIRST_B() );
</pre>

<pre> my $f = Future-&gt;wait_all( FIRST_A(), FIRST_B() )
    -&gt;then( sub {
       my ( $f_a, $f_b ) = @_
       SECOND( $f_a-&gt;result, $f_b-&gt;result );
    } );
</pre>
<p>Because the &quot;get&quot; method will re-raise an exception caused by a failure of either of the &quot;FIRST&quot; functions, the second stage will fail if any of the initial Futures failed.</p>
<p>As this is likely to be the desired behaviour most of the time, this kind of control flow can be written slightly neater using &quot;Future-&gt;needs_all&quot; instead.</p>

<pre> my $f = Future-&gt;needs_all( FIRST_A(), FIRST_B() )
    -&gt;then( sub { SECOND( @_ ) } );
</pre>
<p>The &quot;get&quot; method of a &quot;needs_all&quot; convergent Future returns a concatenated list of the results of all its component Futures, as the only way it will succeed is if all the components do.</p> <h3>Waiting on Multiple Calls of One Function</h3>
<p>Because the &quot;wait_all&quot; and &quot;needs_all&quot; constructors take an entire list of &quot;Future&quot; instances, they can be conveniently used with &quot;map&quot; to wait on the result of calling a function concurrently once per item in a list.</p>

<pre> my @RESULT = map { FUNC( $_ ) } @ITEMS;
 PROCESS( @RESULT );
</pre>
<p>Again, the &quot;needs_all&quot; version allows more convenient access to the list of results.</p>

<pre> my $f = Future-&gt;needs_all( map { F_FUNC( $_ ) } @ITEMS )
    -&gt;then( sub {
       my @RESULT = @_;
       F_PROCESS( @RESULT )
    } );
</pre>
<p>This form of the code starts every item's future concurrently, then waits for all of them. If the list of @ITEMS is potentially large, this may cause a problem due to too many items running at once. Instead, the &quot;Future::Utils::fmap&quot; family of functions can be used to bound the concurrency, keeping at most some given number of items running, starting new ones as existing ones complete.</p>

<pre> my $f = fmap {
    my $item = shift;
    F_FUNC( $item )
 } foreach =&gt; \@ITEMS;
</pre>
<p>By itself, this will not actually act concurrently as it will only keep one Future outstanding at a time. The &quot;concurrent&quot; flag lets it keep a larger number &quot;in flight&quot; at any one time:</p>

<pre> my $f = fmap {
    my $item = shift;
    F_FUNC( $item )
 } foreach =&gt; \@ITEMS, concurrent =&gt; 10;
</pre>
<p>The &quot;fmap&quot; and &quot;fmap_scalar&quot; functions return a Future that will eventually give the collected results of the individual item futures, thus making them similar to perl's &quot;map&quot; operator.</p>
<p>Sometimes, no result is required, and the items are run in a loop simply for some side-effect of the body.</p>

<pre> foreach my $item ( @ITEMS ) {
    FUNC( $item );
 }
</pre>
<p>To avoid having to collect a potentially-large set of results only to throw them away, the &quot;fmap_void&quot; function variant of the &quot;fmap&quot; family yields a Future that completes with no result after all the items are complete.</p>

<pre> my $f = fmap_void {
    my $item = shift;
    F_FIRST( $item )
 } foreach =&gt; \@ITEMS, concurrent =&gt; 10;
</pre> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
