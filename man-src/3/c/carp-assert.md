---
title: "Carp::Assert(3)"
name: "carp-assert"
section: "3"
letter: "c"
url: "/docs/linux/man/3-carp-assert/"
description: "Carp::Assert – executable comments"
---

<p>Carp::Assert – executable comments</p> <h2>SYNOPSIS</h2>
<pre><code>    # Assertions are on.
    use Carp::Assert;
    $next_sunrise_time = sunrise();
    # Assert that the sun must rise in the next 24 hours.
    assert(($next_sunrise_time - time) &lt; 24*60*60) if DEBUG;
    # Assert that your customer's primary credit card is active
    affirm {
        my @cards = @{$customer-&gt;credit_cards};
        $cards[0]-&gt;is_active;
    };
    # Assertions are off.
    no Carp::Assert;
    $next_pres = divine_next_president();
    # Assert that if you predict Dan Quayle will be the next president
    # your crystal ball might need some polishing.  However, since
    # assertions are off, IT COULD HAPPEN!
    shouldnt($next_pres, 'Dan Quayle') if DEBUG;</code></pre><h2>DESCRIPTION</h2>
<pre>    &quot;We are ready for any unforseen event that may or may not 
    occur.&quot;
        - Dan Quayle
</pre>
<p>Carp::Assert is intended for a purpose like the ANSI C library assert.h &lt;http://en.wikipedia.org/wiki/Assert.h&gt;. If you're already familiar with assert.h, then you can probably skip this and go straight to the FUNCTIONS section.</p>
<p>Assertions are the explicit expressions of your assumptions about the reality your program is expected to deal with, and a declaration of those which it is not. They are used to prevent your program from blissfully processing garbage inputs (garbage in, garbage out becomes garbage in, error out) and to tell you when you've produced garbage output. (If I was going to be a cynic about Perl and the user nature, I'd say there are no user inputs but garbage, and Perl produces nothing but...)</p>
<p>An assertion is used to prevent the impossible from being asked of your code, or at least tell you when it does. For example:</p>

<pre>    # Take the square root of a number.
    sub my_sqrt {
        my($num) = shift;
        # the square root of a negative number is imaginary.
        assert($num &gt;= 0);
        return sqrt $num;
    }
</pre>
<p>The assertion will warn you if a negative number was handed to your subroutine, a reality the routine has no intention of dealing with.</p>
<p>An assertion should also be used as something of a reality check, to make sure what your code just did really did happen:</p>

<pre>    open(FILE, $filename) || die $!;
    @stuff = &lt;FILE&gt;;
    @stuff = do_something(@stuff);
    # I should have some stuff.
    assert(@stuff &gt; 0);
</pre>
<p>The assertion makes sure you have some @stuff at the end. Maybe the file was empty, maybe <b>do_something()</b> returned an empty list... either way, the <b>assert()</b> will give you a clue as to where the problem lies, rather than 50 lines down at when you wonder why your program isn't printing anything.</p>
<p>Since assertions are designed for debugging and will remove themelves from production code, your assertions should be carefully crafted so as to not have any side-effects, change any variables, or otherwise have any effect on your program. Here is an example of a bad assertation:</p>

<pre>    assert($error = 1 if $king ne 'Henry');  # Bad!
</pre>
<p>It sets an error flag which may then be used somewhere else in your program. When you shut off your assertions with the $DEBUG flag, $error will no longer be set.</p>
<p>Here's another example of <b>bad</b> use:</p>

<pre>    assert($next_pres ne 'Dan Quayle' or goto Canada);  # Bad!
</pre>
<p>This assertion has the side effect of moving to Canada should it fail. This is a very bad assertion since error handling should not be placed in an assertion, nor should it have side-effects.</p>
<p>In short, an assertion is an executable comment. For instance, instead of writing this</p>

<pre>    # $life ends with a '!'
    $life = begin_life();
</pre>
<p>you'd replace the comment with an assertion which <b>enforces</b> the comment.</p>

<pre>    $life = begin_life();
    assert( $life =~ /!$/ );
</pre> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>assert</b></dt> 
<dd> <pre>    assert(EXPR) if DEBUG;
    assert(EXPR, $name) if DEBUG;
    </pre> <p>assert's functionality is effected by compile time value of the DEBUG constant, controlled by saying &quot;use Carp::Assert&quot; or &quot;no Carp::Assert&quot;. In the former case, assert will function as below. Otherwise, the assert function will compile itself out of the program. See &quot;Debugging vs Production&quot; for details.</p> <p>Give assert an expression, assert will <b>Carp::confess()</b> if that expression is false, otherwise it does nothing. (DO NOT use the return value of assert for anything, I mean it... really!).</p> <p>The error from assert will look something like this:</p>  <pre>    Assertion failed!
            Carp::Assert::assert(0) called at prog line 23
            main::foo called at prog line 50
    </pre> <p>Indicating that in the file &quot;prog&quot; an assert failed inside the function <b>main::foo()</b> on line 23 and that <b>foo()</b> was in turn called from line 50 in the same file.</p> <p>If given a $name, <b>assert()</b> will incorporate this into your error message, giving users something of a better idea what's going on.</p>  <pre>    assert( Dogs-&gt;isa('People'), 'Dogs are people, too!' ) if DEBUG;
    # Result - &quot;Assertion (Dogs are people, too!) failed!&quot;
    </pre> </dd> 
<dt><b>affirm</b></dt> 
<dd> <pre>    affirm BLOCK if DEBUG;
    affirm BLOCK $name if DEBUG;
    </pre> <p>Very similar to <b>assert()</b>, but instead of taking just a simple expression it takes an entire block of code and evaluates it to make sure its true. This can allow more complicated assertions than <b>assert()</b> can without letting the debugging code leak out into production and without having to smash together several statements into one.</p>  <pre>    affirm {
        my $customer = Customer-&gt;new($customerid);
        my @cards = $customer-&gt;credit_cards;
        grep { $_-&gt;is_active } @cards;
    } &quot;Our customer has an active credit card&quot;;
    </pre> <p><b>affirm()</b> also has the nice side effect that if you forgot the &quot;if DEBUG&quot; suffix its arguments will not be evaluated at all. This can be nice if you stick <b>affirm()</b>s with expensive checks into hot loops and other time-sensitive parts of your program.</p> <p>If the $name is left off and your Perl version is 5.6 or higher the <b>affirm()</b> diagnostics will include the code begin affirmed.</p> </dd> 
<dt><b>should</b></dt> 
 
<dt><b>shouldnt</b></dt> 
<dd> <pre>    should  ($this, $shouldbe)   if DEBUG;
    shouldnt($this, $shouldntbe) if DEBUG;
    </pre> <p>Similar to <b>assert()</b>, it is specially for simple &quot;this should be that&quot; or &quot;this should be anything but that&quot; style of assertions.</p> <p>Due to Perl's lack of a good macro system, <b>assert()</b> can only report where something failed, but it can't report <i>what</i> failed or <i>how</i>. <b>should()</b> and <b>shouldnt()</b> can produce more informative error messages:</p>  <pre>    Assertion ('this' should be 'that'!) failed!
            Carp::Assert::should('this', 'that') called at moof line 29
            main::foo() called at moof line 58
    </pre> <p>So this:</p>  <pre>    should($this, $that) if DEBUG;
    </pre> <p>is similar to this:</p>  <pre>    assert($this eq $that) if DEBUG;
    </pre> <p>except for the better error message.</p> <p>Currently, <b>should()</b> and <b>shouldnt()</b> can only do simple eq and ne tests (respectively). Future versions may allow regexes.</p> </dd>
</dl> <h2>Debugging vs Production</h2>
<p>Because assertions are extra code and because it is sometimes necessary to place them in 'hot' portions of your code where speed is paramount, Carp::Assert provides the option to remove its <b>assert()</b> calls from your program.</p>
<p>So, we provide a way to force Perl to inline the switched off <b>assert()</b> routine, thereby removing almost all performance impact on your production code.</p>

<pre>    no Carp::Assert;  # assertions are off.
    assert(1==1) if DEBUG;
</pre>
<p>DEBUG is a constant set to 0. Adding the 'if DEBUG' condition on your <b>assert()</b> call gives perl the cue to go ahead and remove <b>assert()</b> call from your program entirely, since the if conditional will always be false.</p>

<pre>    # With C&lt;no Carp::Assert&gt; the assert() has no impact.
    for (1..100) {
        assert( do_some_really_time_consuming_check ) if DEBUG;
    }
</pre>
<p>If &quot;if DEBUG&quot; gets too annoying, you can always use <b>affirm()</b>.</p>

<pre>    # Once again, affirm() has (almost) no impact with C&lt;no Carp::Assert&gt;
    for (1..100) {
        affirm { do_some_really_time_consuming_check };
    }
</pre>
<p>Another way to switch off all asserts, system wide, is to define the NDEBUG or the PERL_NDEBUG environment variable.</p>
<p>You can safely leave out the &quot;if DEBUG&quot; part, but then your <b>assert()</b> function will always execute (and its arguments evaluated and time spent). To get around this, use <b>affirm()</b>. You still have the overhead of calling a function but at least its arguments will not be evaluated.</p> <h2>Differences from ANSI C</h2>
<p><b>assert()</b> is intended to act like the function from ANSI C fame. Unfortunately, due to Perl's lack of macros or strong inlining, it's not nearly as unobtrusive.</p>
<p>Well, the obvious one is the &quot;if DEBUG&quot; part. This is cleanest way I could think of to cause each <b>assert()</b> call and its arguments to be removed from the program at compile-time, like the ANSI C macro does.</p>
<p>Also, this version of assert does not report the statement which failed, just the line number and call frame via Carp::confess. You can't do &quot;assert('$a == $b')&quot; because $a and $b will probably be lexical, and thus unavailable to <b>assert()</b>. But with Perl, unlike C, you always have the source to look through, so the need isn't as great.</p> <h2>EFFICIENCY</h2>
<p>With &quot;no Carp::Assert&quot; (or NDEBUG) and using the &quot;if DEBUG&quot; suffixes on all your assertions, Carp::Assert has almost no impact on your production code. I say almost because it does still add some load-time to your code (I've tried to reduce this as much as possible).</p>
<p>If you forget the &quot;if DEBUG&quot; on an &quot;assert()&quot;, &quot;should()&quot; or &quot;shouldnt()&quot;, its arguments are still evaluated and thus will impact your code. You'll also have the extra overhead of calling a subroutine (even if that subroutine does nothing).</p>
<p>Forgetting the &quot;if DEBUG&quot; on an &quot;affirm()&quot; is not so bad. While you still have the overhead of calling a subroutine (one that does nothing) it will <b>not</b> evaluate its code block and that can save a lot.</p>
<p>Try to remember the <b>if DEBUG</b>.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>NDEBUG</dt> 
<dd>Defining NDEBUG switches off all assertions. It has the same effect as changing &quot;use Carp::Assert&quot; to &quot;no Carp::Assert&quot; but it effects all code.</dd> 
<dt>PERL_NDEBUG</dt> 
<dd>Same as NDEBUG and will override it. Its provided to give you something which won't conflict with any C programs you might be working on at the same time.</dd>
</dl> <h2>BUGS, CAVETS and other MUSINGS</h2> <h3>Conflicts with &quot;POSIX.pm&quot;</h3>
<p>The &quot;POSIX&quot; module exports an &quot;assert&quot; routine which will conflict with &quot;Carp::Assert&quot; if both are used in the same namespace. If you are using both together, prevent &quot;POSIX&quot; from exporting like so:</p>

<pre>    use POSIX ();
    use Carp::Assert;
</pre>
<p>Since &quot;POSIX&quot; exports way too much, you should be using it like that anyway.</p> <h3>&quot;affirm&quot; and $^S</h3>
<p><b>affirm()</b> mucks with the expression's caller and it is run in an eval so anything that checks $^S will be wrong.</p> <h3>missing &quot;if DEBUG&quot;</h3>
<p>It would be nice if we could warn about missing &quot;if DEBUG&quot;.</p> <h2>SEE ALSO</h2>
<p>assert.h &lt;http://en.wikipedia.org/wiki/Assert.h&gt; - the wikipedia page about &quot;assert.h&quot;.</p>
<p>Carp::Assert::More provides a set of convenience functions that are wrappers around &quot;Carp::Assert&quot;.</p>
<p>Sub::Assert provides support for subroutine pre- and post-conditions. The documentation says it's slow.</p>
<p>PerlX::Assert provides compile-time assertions, which are usually optimised away at compile time. Currently part of the Moops distribution, but may get its own distribution sometime in 2014.</p>
<p>Devel::Assert also provides an &quot;assert&quot; function, for Perl &gt;= 5.8.1.</p>
<p>assertions provides an assertion mechanism for Perl &gt;= 5.9.0.</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/schwern/Carp-Assert&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2007 by Michael G Schwern &lt;schwern@pobox.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p> <h2>AUTHOR</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt;</p>
