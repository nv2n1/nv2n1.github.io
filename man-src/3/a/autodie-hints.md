---
title: "autodie::hints(3)"
name: "autodie-hints"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autodie-hints/"
description: "autodie::hints – Provide hints about user subroutines to autodie"
---

<p>autodie::hints – Provide hints about user subroutines to autodie</p> <h2>SYNOPSIS</h2>
<pre><code>    package Your::Module;
    our %DOES = ( 'autodie::hints::provider' =&gt; 1 );
    sub AUTODIE_HINTS {
        return {
            foo =&gt; { scalar =&gt; HINTS, list =&gt; SOME_HINTS },
            bar =&gt; { scalar =&gt; HINTS, list =&gt; MORE_HINTS },
        }
    }
    # Later, in your main program...
    use Your::Module qw(foo bar);
    use autodie      qw(:default foo bar);
    foo();         # succeeds or dies based on scalar hints
    # Alternatively, hints can be set on subroutines we've
    # imported.
    use autodie::hints;
    use Some::Module qw(think_positive);
    BEGIN {
        autodie::hints-&gt;set_hints_for(
            \&amp;think_positive,
            {
                fail =&gt; sub { $_[0] &lt;= 0 }
            }
        )
    }
    use autodie qw(think_positive);
    think_positive(...);    # Returns positive or dies.</code></pre><h2>DESCRIPTION</h2> <h3>Introduction</h3>
<p>The autodie pragma is very smart when it comes to working with Perl's built-in functions. The behaviour for these functions are fixed, and &quot;autodie&quot; knows exactly how they try to signal failure.</p>
<p>But what about user-defined subroutines from modules? If you use &quot;autodie&quot; on a user-defined subroutine then it assumes the following behaviour to demonstrate failure:</p>
<ul> <li>A false value, in scalar context</li> <li>An empty list, in list context</li> <li>A list containing a single undef, in list context</li>
</ul>
<p>All other return values (including the list of the single zero, and the list containing a single empty string) are considered successful. However, real-world code isn't always that easy. Perhaps the code you're working with returns a string containing the word &quot;FAIL&quot; upon failure, or a two element list containing &quot;(undef, &quot;human error message&quot;)&quot;. To make autodie work with these sorts of subroutines, we have the <i>hinting interface</i>.</p>
<p>The hinting interface allows <i>hints</i> to be provided to &quot;autodie&quot; on how it should detect failure from user-defined subroutines. While these <i>can</i> be provided by the end-user of &quot;autodie&quot;, they are ideally written into the module itself, or into a helper module or sub-class of &quot;autodie&quot; itself.</p> <h3>What are hints?</h3>
<p>A <i>hint</i> is a subroutine or value that is checked against the return value of an autodying subroutine. If the match returns true, &quot;autodie&quot; considers the subroutine to have failed.</p>
<p>If the hint provided is a subroutine, then &quot;autodie&quot; will pass the complete return value to that subroutine. If the hint is a regexp object, then &quot;autodie&quot; will match it against the return value. If the hint is undef, the return value must be undef. On Perl versions 5.10 and newer, any other value can be provided and it will be smart matched against the value provided. However, smart matched values like this are deprecated.</p>
<p>Hints can be provided for both scalar and list contexts. Note that an autodying subroutine will never see a void context, as &quot;autodie&quot; always needs to capture the return value for examination. Autodying subroutines called in void context act as if they're called in a scalar context, but their return value is discarded after it has been checked.</p> <h3>Example hints</h3>
<p>Hints may consist of subroutine references, objects overloading smart-match, regular expressions, and depending on Perl version possibly other things. You can specify different hints for how failure should be identified in scalar and list contexts.</p>
<p>These examples apply for use in the &quot;AUTODIE_HINTS&quot; subroutine and when calling &quot;autodie::hints-&gt;set_hints_for()&quot;.</p>
<p>The most common context-specific hints are:</p>

<pre>        # Scalar failures always return undef:
            {  scalar =&gt; sub { !defined($_[0]) }  }
        # Scalar failures return any false value [default expectation]:
            {  scalar =&gt; sub { ! $_[0] }  }
        # Scalar failures always return zero explicitly:
            {  scalar =&gt; sub { defined($_[0]) &amp;&amp; $_[0] eq '0' }  }
        # List failures always return an empty list:
            {  list =&gt; sub { !@_ }  }
        # List failures return () or (undef) [default expectation]:
            {  list =&gt; sub { ! @_ || @_ == 1 &amp;&amp; !defined $_[0] }  }
        # List failures return () or a single false value:
            {  list =&gt; sub { ! @_ || @_ == 1 &amp;&amp; !$_[0] }  }
        # List failures return (undef, &quot;some string&quot;)
            {  list =&gt; sub { @_ == 2 &amp;&amp; !defined $_[0] }  }
        # Unsuccessful foo() returns 'FAIL' or '_FAIL' in scalar context,
        #                    returns (-1) in list context...
        autodie::hints-&gt;set_hints_for(
            \&amp;foo,
            {
                scalar =&gt; qr/^ _? FAIL $/xms,
                list   =&gt; sub { @_ == 1 &amp;&amp; $_[0] eq -1 },
            }
        );
        # Unsuccessful foo() returns 0 in all contexts...
        autodie::hints-&gt;set_hints_for(
            \&amp;foo,
            {
                scalar =&gt; sub { defined($_[0]) &amp;&amp; $_[0] == 0 },
                list   =&gt; sub { @_ == 1 &amp;&amp; defined($_[0]) &amp;&amp; $_[0] == 0 },
            }
        );
</pre>
<p>This &quot;in all contexts&quot; construction is very common, and can be abbreviated, using the 'fail' key. This sets both the &quot;scalar&quot; and &quot;list&quot; hints to the same value:</p>

<pre>        # Unsuccessful foo() returns 0 in all contexts...
        autodie::hints-&gt;set_hints_for(
            \&amp;foo,
            {
                fail =&gt; sub { @_ == 1 and defined $_[0] and $_[0] == 0 }
            }
        );
        # Unsuccessful think_positive() returns negative number on failure...
        autodie::hints-&gt;set_hints_for(
            \&amp;think_positive,
            {
                fail =&gt; sub { $_[0] &lt; 0 }
            }
        );
        # Unsuccessful my_system() returns non-zero on failure...
        autodie::hints-&gt;set_hints_for(
            \&amp;my_system,
            {
                fail =&gt; sub { $_[0] != 0 }
            }
        );
</pre> <h2>Manually setting hints from within your program</h2>
<p>If you are using a module which returns something special on failure, then you can manually create hints for each of the desired subroutines. Once the hints are specified, they are available for all files and modules loaded thereafter, thus you can move this work into a module and it will still work.</p>

<pre>        use Some::Module qw(foo bar);
        use autodie::hints;
        autodie::hints-&gt;set_hints_for(
                \&amp;foo,
                {
                        scalar =&gt; SCALAR_HINT,
                        list   =&gt; LIST_HINT,
                }
        );
        autodie::hints-&gt;set_hints_for(
                \&amp;bar,
                { fail =&gt; SOME_HINT, }
        );
</pre>
<p>It is possible to pass either a subroutine reference (recommended) or a fully qualified subroutine name as the first argument. This means you can set hints on modules that <i>might</i> get loaded:</p>

<pre>        use autodie::hints;
        autodie::hints-&gt;set_hints_for(
                'Some::Module:bar', { fail =&gt; SCALAR_HINT, }
        );
</pre>
<p>This technique is most useful when you have a project that uses a lot of third-party modules. You can define all your possible hints in one-place. This can even be in a sub-class of autodie. For example:</p>

<pre>        package my::autodie;
        use parent qw(autodie);
        use autodie::hints;
        autodie::hints-&gt;set_hints_for(...);
        1;
</pre>
<p>You can now &quot;use my::autodie&quot;, which will work just like the standard &quot;autodie&quot;, but is now aware of any hints that you've set.</p> <h2>Adding hints to your module</h2>
<p>&quot;autodie&quot; provides a passive interface to allow you to declare hints for your module. These hints will be found and used by &quot;autodie&quot; if it is loaded, but otherwise have no effect (or dependencies) without autodie. To set these, your module needs to declare that it <i>does</i> the &quot;autodie::hints::provider&quot; role. This can be done by writing your own &quot;DOES&quot; method, using a system such as &quot;Class::DOES&quot; to handle the heavy-lifting for you, or declaring a %DOES package variable with a &quot;autodie::hints::provider&quot; key and a corresponding true value.</p>
<p>Note that checking for a %DOES hash is an &quot;autodie&quot;-only short-cut. Other modules do not use this mechanism for checking roles, although you can use the &quot;Class::DOES&quot; module from the CPAN to allow it.</p>
<p>In addition, you must define a &quot;AUTODIE_HINTS&quot; subroutine that returns a hash-reference containing the hints for your subroutines:</p>

<pre>        package Your::Module;
        # We can use the Class::DOES from the CPAN to declare adherence
        # to a role.
        use Class::DOES 'autodie::hints::provider' =&gt; 1;
        # Alternatively, we can declare the role in %DOES.  Note that
        # this is an autodie specific optimisation, although Class::DOES
        # can be used to promote this to a true role declaration.
        our %DOES = ( 'autodie::hints::provider' =&gt; 1 );
        # Finally, we must define the hints themselves.
        sub AUTODIE_HINTS {
            return {
                foo =&gt; { scalar =&gt; HINTS, list =&gt; SOME_HINTS },
                bar =&gt; { scalar =&gt; HINTS, list =&gt; MORE_HINTS },
                baz =&gt; { fail =&gt; HINTS },
            }
        }
</pre>
<p>This allows your code to set hints without relying on &quot;autodie&quot; and &quot;autodie::hints&quot; being loaded, or even installed. In this way your code can do the right thing when &quot;autodie&quot; is installed, but does not need to depend upon it to function.</p> <h2>Insisting on hints</h2>
<p>When a user-defined subroutine is wrapped by &quot;autodie&quot;, it will use hints if they are available, and otherwise reverts to the <i>default behaviour</i> described in the introduction of this document. This can be problematic if we expect a hint to exist, but (for whatever reason) it has not been loaded.</p>
<p>We can ask autodie to <i>insist</i> that a hint be used by prefixing an exclamation mark to the start of the subroutine name. A lone exclamation mark indicates that <i>all</i> subroutines after it must have hints declared.</p>

<pre>        # foo() and bar() must have their hints defined
        use autodie qw( !foo !bar baz );
        # Everything must have hints (recommended).
        use autodie qw( ! foo bar baz );
        # bar() and baz() must have their hints defined
        use autodie qw( foo ! bar baz );
        # Enable autodie for all of Perl's supported built-ins,
        # as well as for foo(), bar() and baz().  Everything must
        # have hints.
        use autodie qw( ! :all foo bar baz );
</pre>
<p>If hints are not available for the specified subroutines, this will cause a compile-time error. Insisting on hints for Perl's built-in functions (eg, &quot;open&quot; and &quot;close&quot;) is always successful.</p>
<p>Insisting on hints is <i>strongly</i> recommended.</p> <h2>Diagnostics</h2>
<dl> 
<dt>Attempts to set_hints_for unidentifiable subroutine</dt> 
<dd>You've called &quot;autodie::hints-&gt;set_hints_for()&quot; using a subroutine reference, but that reference could not be resolved back to a subroutine name. It may be an anonymous subroutine (which can't be made autodying), or may lack a name for other reasons. <p>If you receive this error with a subroutine that has a real name, then you may have found a bug in autodie. See &quot;BUGS&quot; in autodie for how to report this.</p> </dd> 
<dt>fail hints cannot be provided with either scalar or list hints for %s</dt> 
<dd>When defining hints, you can either supply both &quot;list&quot; and &quot;scalar&quot; keywords, <i>or</i> you can provide a single &quot;fail&quot; keyword. You can't mix and match them.</dd> 
<dt>%s hint missing for %s</dt> 
<dd>You've provided either a &quot;scalar&quot; hint without supplying a &quot;list&quot; hint, or vice-versa. You <i>must</i> supply both &quot;scalar&quot; and &quot;list&quot; hints, <i>or</i> a single &quot;fail&quot; hint.</dd>
</dl> <h2>ACKNOWLEDGEMENTS</h2>
<ul> <li>Dr Damian Conway for suggesting the hinting interface and providing the example usage.</li> <li>Jacinta Richardson for translating much of my ideas into this documentation.</li>
</ul> <h2>AUTHOR</h2>
<p>Copyright 2009, Paul Fenwick &lt;pjf@perltraining.com.au&gt;</p> <h2>LICENSE</h2>
<p>This module is free software. You may distribute it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>autodie, Class::DOES</p>
