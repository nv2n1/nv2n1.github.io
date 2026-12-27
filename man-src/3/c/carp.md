---
title: "Carp(3)"
name: "carp"
section: "3"
letter: "c"
url: "/docs/linux/man/3-carp/"
description: "Carp – alternative warn and die for modules"
---

<p>Carp – alternative warn and die for modules</p> <h2>SYNOPSIS</h2>
<pre><code>    use Carp;
    # warn user (from perspective of caller)
    carp "string trimmed to 80 chars";
    # die of errors (from perspective of caller)
    croak "We're outta here!";
    # die of errors with stack backtrace
    confess "not implemented";
    # cluck, longmess and shortmess not exported by default
    use Carp qw(cluck longmess shortmess);
    cluck "This is how we got here!"; # warn with stack backtrace
    my $long_message   = longmess( "message from cluck() or confess()" );
    my $short_message  = shortmess( "message from carp() or croak()" );</code></pre><h2>DESCRIPTION</h2>
<p>The Carp routines are useful in your own modules because they act like die() or warn(), but with a message which is more likely to be useful to a user of your module. In the case of cluck() and confess(), that context is a summary of every call in the call-stack; longmess() returns the contents of the error message.</p>
<p>For a shorter message you can use carp() or croak() which report the error as being from where your module was called. shortmess() returns the contents of this error message. There is no guarantee that that is where the error was, but it is a good educated guess.</p>
<p>&quot;Carp&quot; takes care not to clobber the status variables $! and $^E in the course of assembling its error messages. This means that a $SIG{__DIE__} or $SIG{__WARN__} handler can capture the error information held in those variables, if it is required to augment the error message, and if the code calling &quot;Carp&quot; left useful values there. Of course, &quot;Carp&quot; can't guarantee the latter.</p>
<p>You can also alter the way the output and logic of &quot;Carp&quot; works, by changing some global variables in the &quot;Carp&quot; namespace. See the section on &quot;GLOBAL VARIABLES&quot; below.</p>
<p>Here is a more complete description of how &quot;carp&quot; and &quot;croak&quot; work. What they do is search the call-stack for a function call stack where they have not been told that there shouldn't be an error. If every call is marked safe, they give up and give a full stack backtrace instead. In other words they presume that the first likely looking potential suspect is guilty. Their rules for telling whether a call shouldn't generate errors work as follows:</p>
<dl> 
<dt>1.</dt> 
<dd>Any call from a package to itself is safe.</dd> 
<dt>2.</dt> 
<dd>Packages claim that there won't be errors on calls to or from packages explicitly marked as safe by inclusion in @CARP_NOT, or (if that array is empty) @ISA. The ability to override what @ISA says is new in 5.8.</dd> 
<dt>3.</dt> 
<dd>The trust in item 2 is transitive. If A trusts B, and B trusts C, then A trusts C. So if you do not override @ISA with @CARP_NOT, then this trust relationship is identical to, &quot;inherits from&quot;.</dd> 
<dt>4.</dt> 
<dd>Any call from an internal Perl module is safe. (Nothing keeps user modules from marking themselves as internal to Perl, but this practice is discouraged.)</dd> 
<dt>5.</dt> 
<dd>Any call to Perl's warning system (eg Carp itself) is safe. (This rule is what keeps it from reporting the error at the point where you call &quot;carp&quot; or &quot;croak&quot;.)</dd> 
<dt>6.</dt> 
<dd>$Carp::CarpLevel can be set to skip a fixed number of additional call levels. Using this is not recommended because it is very difficult to get it to behave correctly.</dd>
</dl> <h3>Forcing a Stack Trace</h3>
<p>As a debugging aid, you can force Carp to treat a croak as a confess and a carp as a cluck across <i>all</i> modules. In other words, force a detailed stack trace to be given. This can be very helpful when trying to understand why, or from where, a warning or error is being generated.</p>
<p>This feature is enabled by 'importing' the non-existent symbol 'verbose'. You would typically enable it by saying</p>

<pre>    perl -MCarp=verbose script.pl
</pre>
<p>or by including the string &quot;-MCarp=verbose&quot; in the PERL5OPT environment variable.</p>
<p>Alternately, you can set the global variable $Carp::Verbose to true. See the &quot;GLOBAL VARIABLES&quot; section below.</p> <h3>Stack Trace formatting</h3>
<p>At each stack level, the subroutine's name is displayed along with its parameters. For simple scalars, this is sufficient. For complex data types, such as objects and other references, this can simply display 'HASH(0x1ab36d8)'.</p>
<p>Carp gives two ways to control this.</p>
<dl> 
<dt>1.</dt> 
<dd>For objects, a method, &quot;CARP_TRACE&quot;, will be called, if it exists. If this method doesn't exist, or it recurses into &quot;Carp&quot;, or it otherwise throws an exception, this is skipped, and Carp moves on to the next option, otherwise checking stops and the string returned is used. It is recommended that the object's type is part of the string to make debugging easier.</dd> 
<dt>2.</dt> 
<dd>For any type of reference, $Carp::RefArgFormatter is checked (see below). This variable is expected to be a code reference, and the current parameter is passed in. If this function doesn't exist (the variable is undef), or it recurses into &quot;Carp&quot;, or it otherwise throws an exception, this is skipped, and Carp moves on to the next option, otherwise checking stops and the string returned is used.</dd> 
<dt>3.</dt> 
<dd>Otherwise, if neither &quot;CARP_TRACE&quot; nor $Carp::RefArgFormatter is available, stringify the value ignoring any overloading.</dd>
</dl> <h2>GLOBAL VARIABLES</h2> <h3>$Carp::MaxEvalLen</h3>
<p>This variable determines how many characters of a string-eval are to be shown in the output. Use a value of 0 to show all text.</p>
<p>Defaults to 0.</p> <h3>$Carp::MaxArgLen</h3>
<p>This variable determines how many characters of each argument to a function to print. Use a value of 0 to show the full length of the argument.</p>
<p>Defaults to 64.</p> <h3>$Carp::MaxArgNums</h3>
<p>This variable determines how many arguments to each function to show. Use a false value to show all arguments to a function call. To suppress all arguments, use -1 or '0 but true'.</p>
<p>Defaults to 8.</p> <h3>$Carp::Verbose</h3>
<p>This variable makes carp() and croak() generate stack backtraces just like cluck() and confess(). This is how &quot;use Carp 'verbose'&quot; is implemented internally.</p>
<p>Defaults to 0.</p> <h3>$Carp::RefArgFormatter</h3>
<p>This variable sets a general argument formatter to display references. Plain scalars and objects that implement &quot;CARP_TRACE&quot; will not go through this formatter. Calling &quot;Carp&quot; from within this function is not supported.</p>

<pre>    local $Carp::RefArgFormatter = sub {
        require Data::Dumper;
        Data::Dumper-&gt;Dump($_[0]); # not necessarily safe
    };
</pre> <h3>@CARP_NOT</h3>
<p>This variable, <i>in your package</i>, says which packages are <i>not</i> to be considered as the location of an error. The carp() and cluck() functions will skip over callers when reporting where an error occurred.</p>
<p>NB: This variable must be in the package's symbol table, thus:</p>

<pre>    # These work
    our @CARP_NOT; # file scope
    use vars qw(@CARP_NOT); # package scope
    @My::Package::CARP_NOT = ... ; # explicit package variable
    # These don't work
    sub xyz { ... @CARP_NOT = ... } # w/o declarations above
    my @CARP_NOT; # even at top-level
</pre>
<p>Example of use:</p>

<pre>    package My::Carping::Package;
    use Carp;
    our @CARP_NOT;
    sub bar     { .... or _error('Wrong input') }
    sub _error  {
        # temporary control of where'ness, __PACKAGE__ is implicit
        local @CARP_NOT = qw(My::Friendly::Caller);
        carp(@_)
    }
</pre>
<p>This would make &quot;Carp&quot; report the error as coming from a caller not in &quot;My::Carping::Package&quot;, nor from &quot;My::Friendly::Caller&quot;.</p>
<p>Also read the &quot;DESCRIPTION&quot; section above, about how &quot;Carp&quot; decides where the error is reported from.</p>
<p>Use @CARP_NOT, instead of $Carp::CarpLevel.</p>
<p>Overrides &quot;Carp&quot;'s use of @ISA.</p> <h3>%Carp::Internal</h3>
<p>This says what packages are internal to Perl. &quot;Carp&quot; will never report an error as being from a line in a package that is internal to Perl. For example:</p>

<pre>    $Carp::Internal{ (__PACKAGE__) }++;
    # time passes...
    sub foo { ... or confess(&quot;whatever&quot;) };
</pre>
<p>would give a full stack backtrace starting from the first caller outside of __PACKAGE__. (Unless that package was also internal to Perl.)</p> <h3>%Carp::CarpInternal</h3>
<p>This says which packages are internal to Perl's warning system. For generating a full stack backtrace this is the same as being internal to Perl, the stack backtrace will not start inside packages that are listed in %Carp::CarpInternal. But it is slightly different for the summary message generated by &quot;carp&quot; or &quot;croak&quot;. There errors will not be reported on any lines that are calling packages in %Carp::CarpInternal.</p>
<p>For example &quot;Carp&quot; itself is listed in %Carp::CarpInternal. Therefore the full stack backtrace from &quot;confess&quot; will not start inside of &quot;Carp&quot;, and the short message from calling &quot;croak&quot; is not placed on the line where &quot;croak&quot; was called.</p> <h3>$Carp::CarpLevel</h3>
<p>This variable determines how many additional call frames are to be skipped that would not otherwise be when reporting where an error occurred on a call to one of &quot;Carp&quot;'s functions. It is fairly easy to count these call frames on calls that generate a full stack backtrace. However it is much harder to do this accounting for calls that generate a short message. Usually people skip too many call frames. If they are lucky they skip enough that &quot;Carp&quot; goes all of the way through the call stack, realizes that something is wrong, and then generates a full stack backtrace. If they are unlucky then the error is reported from somewhere misleading very high in the call stack.</p>
<p>Therefore it is best to avoid $Carp::CarpLevel. Instead use @CARP_NOT, %Carp::Internal and %Carp::CarpInternal.</p>
<p>Defaults to 0.</p> <h2>BUGS</h2>
<p>The Carp routines don't handle exception objects currently. If called with a first argument that is a reference, they simply call <b>die()</b> or <b>warn()</b>, as appropriate.</p> <h2>SEE ALSO</h2>
<p>Carp::Always, Carp::Clan</p> <h2>CONTRIBUTING</h2>
<p>Carp is maintained by the perl 5 porters as part of the core perl 5 version control repository. Please see the perlhack perldoc for how to submit patches and contribute to it.</p> <h2>AUTHOR</h2>
<p>The Carp module first appeared in Larry Wall's perl 5.000 distribution. Since then it has been modified by several of the perl 5 porters. Andrew Main (Zefram) &lt;zefram@fysh.org&gt; divested Carp into an independent distribution.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1994-2013 Larry Wall</p>
<p>Copyright (C) 2011, 2012, 2013 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
