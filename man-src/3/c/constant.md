---
title: "constant(3)"
name: "constant"
section: "3"
letter: "c"
url: "/docs/linux/man/3-constant/"
description: "constant – Perl pragma to declare constants"
---

<p>constant – Perl pragma to declare constants</p> <h2>SYNOPSIS</h2>
<pre><code>    use constant PI    =&gt; 4 * atan2(1, 1);
    use constant DEBUG =&gt; 0;
    print "Pi equals ", PI, "...\n" if DEBUG;
    use constant {
        SEC   =&gt; 0,
        MIN   =&gt; 1,
        HOUR  =&gt; 2,
        MDAY  =&gt; 3,
        MON   =&gt; 4,
        YEAR  =&gt; 5,
        WDAY  =&gt; 6,
        YDAY  =&gt; 7,
        ISDST =&gt; 8,
    };
    use constant WEEKDAYS =&gt; qw(
        Sunday Monday Tuesday Wednesday Thursday Friday Saturday
    );
    print "Today is ", (WEEKDAYS)[ (localtime)[WDAY] ], ".\n";</code></pre><h2>DESCRIPTION</h2>
<p>This pragma allows you to declare constants at compile-time.</p>
<p>When you declare a constant such as &quot;PI&quot; using the method shown above, each machine your script runs upon can have as many digits of accuracy as it can use. Also, your program will be easier to read, more likely to be maintained (and maintained correctly), and far less likely to send a space probe to the wrong planet because nobody noticed the one equation in which you wrote 3.14195.</p>
<p>When a constant is used in an expression, Perl replaces it with its value at compile time, and may then optimize the expression further. In particular, any code in an &quot;if (CONSTANT)&quot; block will be optimized away if the constant is false.</p> <h2>NOTES</h2>
<p>As with all &quot;use&quot; directives, defining a constant happens at compile time. Thus, it's probably not correct to put a constant declaration inside of a conditional statement (like &quot;if ($foo) { use constant ... }&quot;).</p>
<p>Constants defined using this module cannot be interpolated into strings like variables. However, concatenation works just fine:</p>

<pre>    print &quot;Pi equals PI...\n&quot;;        # WRONG: does not expand &quot;PI&quot;
    print &quot;Pi equals &quot;.PI.&quot;...\n&quot;;    # right
</pre>
<p>Even though a reference may be declared as a constant, the reference may point to data which may be changed, as this code shows.</p>

<pre>    use constant ARRAY =&gt; [ 1,2,3,4 ];
    print ARRAY-&gt;[1];
    ARRAY-&gt;[1] = &quot; be changed&quot;;
    print ARRAY-&gt;[1];
</pre>
<p>Constants belong to the package they are defined in. To refer to a constant defined in another package, specify the full package name, as in &quot;Some::Package::CONSTANT&quot;. Constants may be exported by modules, and may also be called as either class or instance methods, that is, as &quot;Some::Package-&gt;CONSTANT&quot; or as &quot;$obj-&gt;CONSTANT&quot; where $obj is an instance of &quot;Some::Package&quot;. Subclasses may define their own constants to override those in their base class.</p>
<p>As of version 1.32 of this module, constants can be defined in packages other than the caller, by including the package name in the name of the constant:</p>

<pre>    use constant &quot;OtherPackage::FWIBBLE&quot; =&gt; 7865;
    constant-&gt;import(&quot;Other::FWOBBLE&quot;,$value); # dynamically at run time
</pre>
<p>The use of all caps for constant names is merely a convention, although it is recommended in order to make constants stand out and to help avoid collisions with other barewords, keywords, and subroutine names. Constant names must begin with a letter or underscore. Names beginning with a double underscore are reserved. Some poor choices for names will generate warnings, if warnings are enabled at compile time.</p> <h3>List constants</h3>
<p>Constants may be lists of more (or less) than one value. A constant with no values evaluates to &quot;undef&quot; in scalar context. Note that constants with more than one value do <i>not</i> return their last value in scalar context as one might expect. They currently return the number of values, but <b>this may change in the future</b>. Do not use constants with multiple values in scalar context.</p>
<p><b>NOTE:</b> This implies that the expression defining the value of a constant is evaluated in list context. This may produce surprises:</p>

<pre>    use constant TIMESTAMP =&gt; localtime;                # WRONG!
    use constant TIMESTAMP =&gt; scalar localtime;         # right
</pre>
<p>The first line above defines &quot;TIMESTAMP&quot; as a 9-element list, as returned by localtime() in list context. To set it to the string returned by localtime() in scalar context, an explicit &quot;scalar&quot; keyword is required.</p>
<p>List constants are lists, not arrays. To index or slice them, they must be placed in parentheses.</p>

<pre>    my @workdays = WEEKDAYS[1 .. 5];            # WRONG!
    my @workdays = (WEEKDAYS)[1 .. 5];          # right
</pre> <h3>Defining multiple constants at once</h3>
<p>Instead of writing multiple &quot;use constant&quot; statements, you may define multiple constants in a single statement by giving, instead of the constant name, a reference to a hash where the keys are the names of the constants to be defined. Obviously, all constants defined using this method must have a single value.</p>

<pre>    use constant {
        FOO =&gt; &quot;A single value&quot;,
        BAR =&gt; &quot;This&quot;, &quot;won't&quot;, &quot;work!&quot;,        # Error!
    };
</pre>
<p>This is a fundamental limitation of the way hashes are constructed in Perl. The error messages produced when this happens will often be quite cryptic -- in the worst case there may be none at all, and you'll only later find that something is broken.</p>
<p>When defining multiple constants, you cannot use the values of other constants defined in the same declaration. This is because the calling package doesn't know about any constant within that group until <i>after</i> the &quot;use&quot; statement is finished.</p>

<pre>    use constant {
        BITMASK =&gt; 0xAFBAEBA8,
        NEGMASK =&gt; ~BITMASK,                    # Error!
    };
</pre> <h3>Magic constants</h3>
<p>Magical values and references can be made into constants at compile time, allowing for way cool stuff like this. (These error numbers aren't totally portable, alas.)</p>

<pre>    use constant E2BIG =&gt; ($! = 7);
    print   E2BIG, &quot;\n&quot;;        # something like &quot;Arg list too long&quot;
    print 0+E2BIG, &quot;\n&quot;;        # &quot;7&quot;
</pre>
<p>You can't produce a tied constant by giving a tied scalar as the value. References to tied variables, however, can be used as constants without any problems.</p> <h2>TECHNICAL NOTES</h2>
<p>In the current implementation, scalar constants are actually inlinable subroutines. As of version 5.004 of Perl, the appropriate scalar constant is inserted directly in place of some subroutine calls, thereby saving the overhead of a subroutine call. See &quot;Constant Functions&quot; in perlsub for details about how and when this happens.</p>
<p>In the rare case in which you need to discover at run time whether a particular constant has been declared via this module, you may use this function to examine the hash %constant::declared. If the given constant name does not include a package name, the current package is used.</p>

<pre>    sub declared ($) {
        use constant 1.01;              # don't omit this!
        my $name = shift;
        $name =~ s/^::/main::/;
        my $pkg = caller;
        my $full_name = $name =~ /::/ ? $name : &quot;${pkg}::$name&quot;;
        $constant::declared{$full_name};
    }
</pre> <h2>CAVEATS</h2>
<p>List constants are not inlined unless you are using Perl v5.20 or higher. In v5.20 or higher, they are still not read-only, but that may change in future versions.</p>
<p>It is not possible to have a subroutine or a keyword with the same name as a constant in the same package. This is probably a Good Thing.</p>
<p>A constant with a name in the list &quot;STDIN STDOUT STDERR ARGV ARGVOUT ENV INC SIG&quot; is not allowed anywhere but in package &quot;main::&quot;, for technical reasons.</p>
<p>Unlike constants in some languages, these cannot be overridden on the command line or via environment variables.</p>
<p>You can get into trouble if you use constants in a context which automatically quotes barewords (as is true for any subroutine call). For example, you can't say $hash{CONSTANT} because &quot;CONSTANT&quot; will be interpreted as a string. Use $hash{CONSTANT()} or $hash{+CONSTANT} to prevent the bareword quoting mechanism from kicking in. Similarly, since the &quot;=&gt;&quot; operator quotes a bareword immediately to its left, you have to say &quot;CONSTANT() =&gt; 'value'&quot; (or simply use a comma in place of the big arrow) instead of &quot;CONSTANT =&gt; 'value'&quot;.</p> <h2>SEE ALSO</h2>
<p>Readonly - Facility for creating read-only scalars, arrays, hashes.</p>
<p>Attribute::Constant - Make read-only variables via attribute</p>
<p>Scalar::Readonly - Perl extension to the &quot;SvREADONLY&quot; scalar flag</p>
<p>Hash::Util - A selection of general-utility hash subroutines (mostly to lock/unlock keys and values)</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests via the <b><a href="/docs/linux/man/1-perlbug/">perlbug</a></b>(1) utility.</p> <h2>AUTHORS</h2>
<p>Tom Phoenix, &lt;<i>rootbeer@redcat.com</i>&gt;, with help from many other folks.</p>
<p>Multiple constant declarations at once added by Casey West, &lt;<i>casey@geeknest.com</i>&gt;.</p>
<p>Documentation mostly rewritten by Ilmari Karonen, &lt;<i>perl@itz.pp.sci.fi</i>&gt;.</p>
<p>This program is maintained by the Perl 5 Porters. The CPAN distribution is maintained by Sébastien Aperghis-Tramoni &lt;<i>sebastien@aperghis.net</i>&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 1997, 1999 Tom Phoenix</p>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
