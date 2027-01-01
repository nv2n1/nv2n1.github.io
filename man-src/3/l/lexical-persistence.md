---
title: "Lexical::Persistence(3)"
name: "lexical-persistence"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lexical-persistence/"
description: "Lexical::Persistence – Persistent lexical variable values for arbitrary calls."
---

<p>Lexical::Persistence – Persistent lexical variable values for arbitrary calls.</p> <h2>VERSION</h2>
<p>version 1.023</p> <h2>SYNOPSIS</h2>
<pre><code>        #!/usr/bin/perl
        use Lexical::Persistence;
        my $persistence = Lexical::Persistence-&gt;new();
        foreach my $number (qw(one two three four five)) {
                $persistence-&gt;call(\&amp;target, number =&gt; $number);
        }
        exit;
        sub target {
                my $arg_number;   # Argument.
                my $narf_x++;     # Persistent.
                my $_i++;         # Dynamic.
                my $j++;          # Persistent.
                print "arg_number = $arg_number\n";
                print "\tnarf_x = $narf_x\n";
                print "\t_i = $_i\n";
                print "\tj = $j\n";
        }</code></pre><h2>DESCRIPTION</h2>
<p>Lexical::Persistence does a few things, all related. Note that all the behaviors listed here are the defaults. Subclasses can override nearly every aspect of Lexical::Persistence's behavior.</p>
<p>Lexical::Persistence lets your code access persistent data through lexical variables. This example prints &quot;some value&quot; because the value of $x persists in the $lp object between <b>setter()</b> and <b>getter()</b>.</p>

<pre>        use Lexical::Persistence;
        my $lp = Lexical::Persistence-&gt;new();
        $lp-&gt;call(\&amp;setter);
        $lp-&gt;call(\&amp;getter);
        sub setter { my $x = &quot;some value&quot; }
        sub getter { print my $x, &quot;\n&quot; }
</pre>
<p>Lexicals with leading underscores are not persistent.</p>
<p>By default, Lexical::Persistence supports accessing data from multiple sources through the use of variable prefixes. The <b>set_context()</b> member sets each data source. It takes a prefix name and a hash of key/value pairs. By default, the keys must have sigils representing their variable types.</p>

<pre>        use Lexical::Persistence;
        my $lp = Lexical::Persistence-&gt;new();
        $lp-&gt;set_context( pi =&gt; { '$member' =&gt; 3.141 } );
        $lp-&gt;set_context( e =&gt; { '@member' =&gt; [ 2, '.', 7, 1, 8 ] } );
        $lp-&gt;set_context(
                animal =&gt; {
                        '%member' =&gt; { cat =&gt; &quot;meow&quot;, dog =&gt; &quot;woof&quot; }
                }
        );
        $lp-&gt;call(\&amp;display);
        sub display {
                my ($pi_member, @e_member, %animal_member);
                print &quot;pi = $pi_member\n&quot;;
                print &quot;e = @e_member\n&quot;;
                while (my ($animal, $sound) = each %animal_member) {
                        print &quot;The $animal goes... $sound!\n&quot;;
                }
        }
</pre>
<p>And the corresponding output:</p>

<pre>        pi = 3.141
        e = 2 . 7 1 8
        The cat goes... meow!
        The dog goes... woof!
</pre>
<p>By default, <b>call()</b> takes a single subroutine reference and an optional list of named arguments. The arguments will be passed directly to the called subroutine, but Lexical::Persistence also makes the values available from the &quot;arg&quot; prefix.</p>

<pre>        use Lexical::Persistence;
        my %animals = (
                snake =&gt; &quot;hiss&quot;,
                plane =&gt; &quot;I'm Cartesian&quot;,
        );
        my $lp = Lexical::Persistence-&gt;new();
        while (my ($animal, $sound) = each %animals) {
                $lp-&gt;call(\&amp;display, animal =&gt; $animal, sound =&gt; $sound);
        }
        sub display {
                my ($arg_animal, $arg_sound);
                print &quot;The $arg_animal goes... $arg_sound!\n&quot;;
        }
</pre>
<p>And the corresponding output:</p>

<pre>        The plane goes... I'm Cartesian!
        The snake goes... hiss!
</pre>
<p>Sometimes you want to call functions normally. The <b>wrap()</b> method will wrap your function in a small thunk that does the <b>call()</b> for you, returning a coderef.</p>

<pre>        use Lexical::Persistence;
        my $lp = Lexical::Persistence-&gt;new();
        my $thunk = $lp-&gt;wrap(\&amp;display);
        $thunk-&gt;(animal =&gt; &quot;squirrel&quot;, sound =&gt; &quot;nuts&quot;);
        sub display {
                my ($arg_animal, $arg_sound);
                print &quot;The $arg_animal goes... $arg_sound!\n&quot;;
        }
</pre>
<p>And the corresponding output:</p>

<pre>        The squirrel goes... nuts!
</pre>
<p>Prefixes are the characters leading up to the first underscore in a lexical variable's name. However, there's also a default context named underscore. It's literally &quot;_&quot; because the underscore is not legal in a context name by default. Variables without prefixes, or with prefixes that have not been previously defined by <b>set_context()</b>, are stored in that context.</p>
<p>The <b>get_context()</b> member returns a hash for a named context. This allows your code to manipulate the values within a persistent context.</p>

<pre>        use Lexical::Persistence;
        my $lp = Lexical::Persistence-&gt;new();
        $lp-&gt;set_context(
                _ =&gt; {
                        '@mind' =&gt; [qw(My mind is going. I can feel it.)]
                }
        );
        while (1) {
                $lp-&gt;call(\&amp;display);
                my $mind = $lp-&gt;get_context(&quot;_&quot;)-&gt;{'@mind'};
                splice @$mind, rand(@$mind), 1;
                last unless @$mind;
        }
        sub display {
                my @mind;
                print &quot;@mind\n&quot;;
        }
</pre>
<p>Displays something like:</p>

<pre>        My mind is going. I can feel it.
        My is going. I can feel it.
        My is going. I feel it.
        My going. I feel it.
        My going. I feel
        My I feel
        My I
        My
</pre>
<p>It's possible to create multiple Lexical::Persistence objects, each with a unique state.</p>

<pre>        use Lexical::Persistence;
        my $lp_1 = Lexical::Persistence-&gt;new();
        $lp_1-&gt;set_context( _ =&gt; { '$foo' =&gt; &quot;context 1's foo&quot; } );
        my $lp_2 = Lexical::Persistence-&gt;new();
        $lp_2-&gt;set_context( _ =&gt; { '$foo' =&gt; &quot;the foo in context 2&quot; } );
        $lp_1-&gt;call(\&amp;display);
        $lp_2-&gt;call(\&amp;display);
        sub display {
                print my $foo, &quot;\n&quot;;
        }
</pre>
<p>Gets you this output:</p>

<pre>        context 1's foo
        the foo in context 2
</pre>
<p>You can also compile and execute perl code contained in plain strings in a a lexical environment that already contains the persisted variables.</p>

<pre>        use Lexical::Persistence;
        my $lp = Lexical::Persistence-&gt;new();
        $lp-&gt;do( 'my $message = &quot;Hello, world&quot; );
        $lp-&gt;do( 'print &quot;$message\n&quot;' );
</pre>
<p>Which gives the output:</p>

<pre>        Hello, world
</pre>
<p>If you come up with other fun uses, let us know.</p> <h3>new</h3>
<p>Create a new lexical persistence object. This object will store one or more persistent contexts. When called by this object, lexical variables will take on the values kept in this object.</p> <h3>initialize_contexts</h3>
<p>This method is called by <b>new()</b> to declare the initial contexts for a new Lexical::Persistence object. The default implementation declares the default &quot;_&quot; context.</p>
<p>Override or extend it to create others as needed.</p> <h3>set_context NAME, HASH</h3>
<p>Store a context HASH within the persistence object, keyed on a NAME. Members of the context HASH are unprefixed versions of the lexicals they'll persist, including the sigil. For example, this <b>set_context()</b> call declares a &quot;request&quot; context with predefined values for three variables: $request_foo, @request_foo, and %request_foo:</p>

<pre>        $lp-&gt;set_context(
                request =&gt; {
                        '$foo' =&gt; 'value of $request_foo',
                        '@foo' =&gt; [qw( value of @request_foo )],
                        '%foo' =&gt; { key =&gt; 'value of $request_foo{key}' }
                }
        );
</pre>
<p>See <b>parse_variable()</b> for information about how Lexical::Persistence decides which context a lexical belongs to and how you can change that.</p> <h3>get_context NAME</h3>
<p>Returns a context hash associated with a particular context name. Autovivifies the context if it doesn't already exist, so be careful there.</p> <h3>call CODEREF, ARGUMENT_LIST</h3>
<p>Call CODEREF with lexical persistence and an optional ARGUMENT_LIST, consisting of name =&gt; value pairs. Unlike with <b>set_context()</b>, however, argument names do not need sigils. This may change in the future, however, as it's easy to access an argument with the wrong variable type.</p>
<p>The ARGUMENT_LIST is passed to the called CODEREF through @_ in the usual way. They're also available as $arg_name variables for convenience.</p>
<p>See <b>push_arg_context()</b> for information about how $arg_name works, and what you can do to change that behavior.</p> <h3>invoke OBJECT, METHOD, ARGUMENT_LIST</h3>
<p>Invoke OBJECT-&gt;METHOD(ARGUMENT_LIST) while maintaining state for the METHOD's lexical variables. Written in terms of <b>call()</b>, except that it takes OBJECT and METHOD rather than CODEREF. See <b>call()</b> for more details.</p>
<p>May have issues with methods invoked via AUTOLOAD, as <b>invoke()</b> uses <b>can()</b> to find the method's CODEREF for <b>call()</b>.</p> <h3>wrap CODEREF</h3>
<p>Wrap a function or anonymous CODEREF so that it's transparently called via <b>call()</b>. Returns a coderef which can be called directly. Named arguments to the call will automatically become available as $arg_name lexicals within the called CODEREF.</p>
<p>See <b>call()</b> and <b>push_arg_context()</b> for more details.</p> <h3>prepare CODE</h3>
<p>Wrap a CODE string in a subroutine definition, and prepend declarations for all the variables stored in the Lexical::Persistence default context. This avoids having to declare variables explicitly in the code using 'my'. Returns a new code string ready for Perl's built-in <b>eval()</b>. From there, a program may $lp-&gt;<b>call()</b> the code or $lp-&gt;<b>wrap()</b> it.</p>
<p>Also see &quot;<b>compile()</b>&quot;, which is a convenient wrapper for <b>prepare()</b> and Perl's built-in <b>eval()</b>.</p>
<p>Also see &quot;<b>do()</b>&quot;, which is a convenient way to <b>prepare()</b>, <b>eval()</b> and <b>call()</b> in one step.</p> <h3>compile CODE</h3>
<p><b>compile()</b> is a convenience method to <b>prepare()</b> a CODE string, <b>eval()</b> it, and then return the resulting coderef. If it fails, it returns false, and $@ will explain why.</p> <h3>do CODE</h3>
<p><b>do()</b> is a convenience method to <b>compile()</b> a CODE string and execute it. It returns the result of CODE's execution, or it throws an exception on failure.</p>
<p>This example prints the numbers 1 through 10. Note, however, that <b>do()</b> compiles the same code each time.</p>

<pre>        use Lexical::Persistence;
        my $lp = Lexical::Persistence-&gt;new();
        $lp-&gt;do('my $count = 0');
        $lp-&gt;do('print ++$count, &quot;\\n&quot;') for 1..10;
</pre>
<p>Lexical declarations are preserved across <b>do()</b> invocations, such as with $count in the surrounding examples. This behavior is part of <b>prepare()</b>, which <b>do()</b> uses via <b>compile()</b>.</p>
<p>The previous example may be rewritten in terms of <b>compile()</b> and <b>call()</b> to avoid recompiling code every iteration. Lexical declarations are preserved between <b>do()</b> and <b>compile()</b> as well:</p>

<pre>        use Lexical::Persistence;
        my $lp = Lexical::Persistence-&gt;new();
        $lp-&gt;do('my $count = 0');
        my $coderef = $lp-&gt;compile('print ++$count, &quot;\\n&quot;');
        $lp-&gt;call($coderef) for 1..10;
</pre>
<p><b>do()</b> inherits some limitations from PadWalker's <b>peek_sub()</b>. For instance, it cannot alias lexicals within <b>sub()</b> definitions in the supplied CODE string. However, Lexical::Persistence can do this with careful use of <b>eval()</b> and some custom CODE preparation.</p> <h3>parse_variable VARIABLE_NAME</h3>
<p>This method determines whether VARIABLE_NAME should be persistent. If it should, <b>parse_variable()</b> will return three values: the variable's sigil ('$', '@' or '%'), the context name in which the variable persists (see <b>set_context()</b>), and the name of the member within that context where the value is stored. <b>parse_variable()</b> returns nothing if VARIABLE_NAME should not be persistent.</p>
<p><b>parse_variable()</b> also determines whether the member name includes its sigil. By default, the &quot;arg&quot; context is the only one with members that have no sigils. This is done to support the unadorned argument names used by <b>call()</b>.</p>
<p>This method implements a default behavior. It's intended to be overridden or extended by subclasses.</p> <h3>get_member_ref SIGIL, CONTEXT, MEMBER</h3>
<p>This method fetches a reference to the named MEMBER of a particular named CONTEXT. The returned value type will be governed by the given SIGIL.</p>
<p>Scalar values are stored internally as scalars to be consistent with how most people store scalars.</p>
<p>The persistent value is created if it doesn't exist. The initial value is undef or empty, depending on its type.</p>
<p>This method implements a default behavior. It's intended to be overridden or extended by subclasses.</p> <h3>push_arg_context ARGUMENT_LIST</h3>
<p>Convert a named ARGUMENT_LIST into members of an argument context, and call <b>set_context()</b> to declare that context. This is how $arg_foo variables are supported. This method returns the previous context, fetched by <b>get_context()</b> before the new context is set.</p>
<p>This method implements a default behavior. It's intended to be overridden or extended by subclasses. For example, to redefine the parameters as $param_foo.</p>
<p>See <b>pop_arg_context()</b> for the other side of this coin.</p> <h3>pop_arg_context OLD_ARG_CONTEXT</h3>
<p>Restores OLD_ARG_CONTEXT after a target function has returned. The OLD_ARG_CONTEXT is the return value from the <b>push_arg_context()</b> call just prior to the target function's call.</p>
<p>This method implements a default behavior. It's intended to be overridden or extended by subclasses.</p> <h2>SEE ALSO</h2>
<p>POE::Stage, Devel::LexAlias, PadWalker, Catalyst::Controller::BindLex.</p> <h3>BUG TRACKER</h3>
<p>https://rt.cpan.org/Dist/Display.html?Status=Active&amp;Queue=Lexical-Persistence</p> <h3>REPOSITORY</h3>
<p>http://github.com/rcaputo/lexical-persistence http://gitorious.org/lexical-persistence</p> <h3>OTHER RESOURCES</h3>
<p>http://search.cpan.org/dist/Lexical-Persistence/</p> <h2>COPYRIGHT</h2>
<p>Lexical::Persistence in copyright 2006-2013 by Rocco Caputo. All rights reserved. Lexical::Persistence is free software. It is released under the same terms as Perl itself.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Matt Trout and Yuval Kogman for lots of inspiration. They were the demon and the other demon sitting on my shoulders.</p>
<p>Nick Perez convinced me to make this a class rather than persist with the original, functional design. While Higher Order Perl is fun for development, I have to say the move to OO was a good one.</p>
<p>Paul &quot;LeoNerd&quot; Evans contributed the <b>compile()</b> and <b>eval()</b> methods.</p>
<p>The South Florida Perl Mongers, especially Jeff Bisbee and Marlon Bailey, for documentation feedback.</p>
<p>irc://irc.perl.org/poe for support and feedback.</p>
