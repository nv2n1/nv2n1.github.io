---
title: "Lexical::Failure(3)"
name: "lexical-failure"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lexical-failure/"
description: "Lexical::Failure – User-selectable lexically-scoped failure signaling"
---

<p>Lexical::Failure – User-selectable lexically-scoped failure signaling</p> <h2>VERSION</h2>
<p>This document describes Lexical::Failure version 0.001001</p> <h2>SYNOPSIS</h2>
<pre><code>    package Your::Module;
    # Set up this module for lexical failure handling...
    use Lexical::Failure;
    # Each time module is imported, set up failure handler...
    sub import {
        my ($package, %named_arg) = @_;
        ON_FAILURE( $named_arg{'fail'} );
    }
    # Then, in the module's subs/methods, call fail() to fail...
    sub inverse_square {
        my ($n) = @_;
        if ($n == 0) {
            fail "Can't invert zero";
        }
        return 1/$n**2;
    }
    sub load_file {
        my ($filename) = @_;
        fail 'No such file: ', $filename
            if ! -r $filename;
        local (@ARGV, $/) = $filename;
        return readline;
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module sets up two new keywords: &quot;fail&quot; and &quot;ON_FAILURE&quot;, with which you can quickly create modules whose failure signaling is lexicially scoped, under the control of client code.</p>
<p>Normally, modules specify some fixed mechanism for error handling and require client code to adapt to that policy. One module may signal errors by returning &quot;undef&quot;, or perhaps some special &quot;error object&quot;. Another may &quot;die&quot; or &quot;croak&quot; on failure. A third may set a flag variable. A fourth may require the client code to set up a callback, which is executed on failure.</p>
<p>If you are using all four modules, your own code now has to check for failure in four different ways, depending on where the failing component originated. If you would rather that <i>all</i> components throw exceptions, or all return &quot;undef&quot;, you will probably have to write wrappers around 3/4 of them, to convert from their &quot;native&quot; failure mechanism to your preferred one.</p>
<p>Lexical::Failure offers an alternative: a simple mechanism with which module authors can generically specify &quot;fail here with this message&quot; (using the &quot;fail&quot; keyword), but then allow each block of client code to decide how that failure is reported to it within its own lexical scope (using the &quot;ON_FAILURE&quot; keyword).</p>
<p>Module authors can still provide a default failure signaling mechanism, for when client code does not specify how errors are to be reported. This is handy for ensuring backwards compatibility in existing modules that are converted to this new failure signaling approach.</p> <h2>INTERFACE</h2> <h3>Accessing the API</h3>
<p>To install the new &quot;fail&quot; and &quot;ON_FAILURE&quot; keywords, simple load the module:</p>

<pre>    use Lexical::Failure;
</pre>
<p><i>Changing the names of the API keywords</i></p>
<p>To avoid name conflicts, you can change the name of either (or both) of the keywords that the module sets up, by passing a named argument when loading the module. The name of the argument should be the standard name of the keyword you want to rename, and the value of the argument should be a string containing the new name. For example:</p>

<pre>    use Lexical::Failure (
        fail       =&gt; 'return_error',
        ON_FAILURE =&gt; 'set_error_handler',
    );
    sub import {
        my ($package, %named_arg) = @_;
        set_error_handler( $named_arg{'fail'} );
    }
    sub inverse_square {
        my ($n) = @_;
        return_error &quot;Can't invert zero&quot; if $n == 0;
        return 1/$n**2;
    }
</pre> <h3>Signaling failure with &quot;fail&quot;</h3>
<p>Once the module is loaded, you simply use the &quot;fail&quot; keyword in place of &quot;return&quot;, &quot;return undef&quot;, &quot;die&quot;, &quot;croak&quot;, &quot;confess&quot;, or any other mechanism by which you would normally indicate failure.</p>
<p>You can call &quot;fail&quot; with any number of arguments, including none, and these will be passed to whichever failure handler the client code eventually selects (see below).</p>
<p>Note that &quot;fail&quot; is a keyword, not a subroutine (that is, it's like &quot;return&quot; itself, and not something you can call as part of a larger expression).</p>
<p>Note too that, as failure handlers operate at the interface level of a module, calling &quot;fail&quot; in a nested call within the package signals the failure from the package boundary (i.e. like &quot;croak&quot; and &quot;carp&quot; do).</p> <h3>Specifying a lexically scoped failure handler with &quot;ON_FAILURE&quot;</h3>
<p>You set up a failure-signaling interface for client code by placing the &quot;ON_FAILURE&quot; keyword in your module's &quot;import()&quot; subroutine (or in a subroutine called from your &quot;import()&quot;).</p>
<p>The keyword expects one argument, which specifies how failures in the module are to be handled in the lexical scope where your module was loaded. The single argument can be:</p>
<ul> <li>a string containing the name of a named failure handler</li> <li>a reference to a variable, into which failure signals will be stored</li> <li>a reference to a subroutine, which will be used as a callback and invoked whenever a failure is to be signalled</li> <li>&quot;undef&quot; (or no argument at all), in which case &quot;ON_FAILURE&quot; does nothing. This means you don't need to bother checking whether a failure specifier was passed in to your &quot;import()&quot;. Just pass in the resulting &quot;undef&quot; value...and it's ignored.</li>
</ul>
<p>Typically, then, you have your &quot;import()&quot; subroutine accept an argument through which client code indicates its desired failure mode:</p>

<pre>    package Your::Module;
    sub import {
        my ($package, %named_arg) = @_;
        ON_FAILURE $named_arg{'fail'};
    }
</pre>
<p>Then the client code can specify different reporting strategies in different lexical scopes:</p>

<pre>    # Hereafter, report failures by returning undef...
    use Your::Module  fail =&gt; 'undef';
    {
        # But in this block, make errors fatal...
        use Your::Module  fail =&gt; 'croak';
        {
            # And in here, set a flag...
            my $nested_error_flag;
            use Your::Module  fail =&gt; \$nested_error_flag;
            {
                # And in here, any error is quietly loggged...
                use Your::Module  fail =&gt; sub { $logger-&gt;error(@_) };
            }
        }
        # Back to croaking errors here
    }
    # Back to returning undef here
</pre>
<p>Each &quot;use Your::Module&quot; invokes &quot;Your::Module::import()&quot;, whereupon the call to &quot;ON_FAILURE&quot; installs the specified failure handler into the lexical scope in which &quot;use Your::Module&quot; occurred. The installed handler is specific to Your::Module, so if two or more modules are each using Lexical::Failure, client code can set failure-signaling policies for each module independently in the same scope.</p>
<p><i>Named failure handlers</i></p>
<p>If &quot;ON_FAILURE&quot; is passed a string, that string is treated as the name of a predefined failure handler. Lexical::Failure provides six standard named handlers:</p>
<dl> 
<dt>&quot;ON_FAILURE 'null'&quot;</dt> 
<dd>Specifies that each &quot;fail @args&quot; should act like:  <pre>    return;
    </pre> <p>That is: return &quot;undef&quot; in scalar context or return an empty list in list context.</p> <p>Note that, this context-sensitive behaviour can occasionally lead to subtle errors. For example, if these three subroutines are using &quot;ON_FAILURE 'null'&quot; failure signaling:</p>  <pre>    my %personal_data = (
        name   =&gt; get_name(),
        age    =&gt; get_age(),
        status =&gt; get_status(),
    );
    </pre> <p>then if any of them fails, it will return an empty list, messing up the initialization of the hash. In such cases, &quot;ON_FAILURE 'undef'&quot; is a better alternative.</p> </dd> 
<dt>&quot;ON_FAILURE 'undef'&quot;</dt> 
<dd>Specifies that each &quot;fail @args&quot; should act like:  <pre>    return undef;
    </pre> <p>Note that to get this behaviour, the argument needs to be 'undef' (a five letter string), not &quot;undef&quot; (the special undefined value).</p> <p>Note too that, when this handler is selected, &quot;fail&quot; returns an &quot;undef&quot; even in list context. This can be problematical, as an &quot;undef&quot; is (to many people's surprise) <i>true</i> in list context. For example, if &quot;get_results()&quot; returns &quot;undef&quot; on failure, the conditional test of this &quot;if&quot; will still be true:</p>  <pre>    if (my @results = get_results($data)) {
        ....
    }
    </pre> <p>because @results will then contain one element (the &quot;undef&quot;), and a non-empty array always evaluates true in boolean context.</p> <p>For this reason it's usually better to use &quot;ON_FAILURE 'null'&quot; instead.</p> </dd> 
<dt>&quot;ON_FAILURE 'die'&quot;</dt> 
<dd>Specifies that each &quot;fail @args&quot; should act like:  <pre>    die @args;
    </pre> </dd> 
<dt>&quot;ON_FAILURE 'croak'&quot;</dt> 
<dd>Specifies that each &quot;fail @args&quot; should act like:  <pre>    Carp::croak(@args);
    </pre> </dd> 
<dt>&quot;ON_FAILURE 'confess'&quot;</dt> 
<dd>Specifies that each &quot;fail @args&quot; should act like:  <pre>    Carp::confess(@args);
    </pre> </dd> 
<dt>&quot;ON_FAILURE 'failobj'&quot;</dt> 
<dd>Specifies that each &quot;fail @args&quot; should act like:  <pre>    return Lexical::Failure::Objects-&gt;new(
                msg     =&gt; ( @args == 1 ? $args[0] : &quot;@args&quot; ),
                context =&gt; [caller 1]
           );
    </pre> <p>In other words, &quot;ON_FAILURE 'failobj'&quot; causes &quot;fail&quot; to return a special object encapsulating the arguments passed to &quot;fail&quot; and the call context in which the &quot;fail&quot; occurred.</p> <p>See the documentation of Lexical::Failure::Objects for more details on this alternative.</p> </dd>
</dl>
<p>You can also set up other named failure handlers of your own devising (see &quot;Specifying additional named failure handlers&quot;).</p>
<p><i>Variables as failure handlers</i></p>
<p>If &quot;ON_FAILURE&quot; is passed a reference to a scalar, array, or hash, that variable becomes the &quot;receiver&quot; of subsequent failure reports, as follows:</p>
<dl> 
<dt>&quot;ON_FAILURE \$scalar&quot;</dt> 
<dd>Specifies that &quot;fail @args&quot; should act like:  <pre>    $scalar = [@args];
    return undef;
    </pre> </dd> 
<dt>&quot;ON_FAILURE \@array&quot;</dt> 
<dd>Specifies that &quot;fail @args&quot; should act like:  <pre>    push @array, [@args];
    return undef;
    </pre> </dd> 
<dt>&quot;ON_FAILURE \%hash&quot;</dt> 
<dd>Specifies that &quot;fail @args&quot; should act like:  <pre>    $hash{ $CURRENT_SUBNAME } = [@args];
    return undef;
    </pre> </dd>
</dl>
<p><i>Subroutines as failure handlers</i></p>
<p>&quot;ON_FAILURE&quot; can also be passed a reference to a subroutine, which then acts like a callback when failures are signalled.</p>
<p>In other words:</p>

<pre>    ON_FAILURE $subroutine_ref;
</pre>
<p>causes &quot;fail @args&quot; to act like:</p>

<pre>    return $subroutine_ref-&gt;(@args);
</pre>
<p>The availability of this alternative means that client code can create entirely new failure-signaling behaviours whenever needed. For example:</p>

<pre>    # Signal failure by logging an error and returning negatively...
    use Your::Module  fail =&gt; sub { $logger-&gt;error(@_); return -1; };
    # Signal failure by returning undef/empty list,
    # except in one critical case...
    use Your::Module  fail =&gt; sub { 
                                  my $msg = &quot;@_&quot;;
                                  croak $msg if $msg =~ /dangerous/;
                                  return;
                              };
    # The very first failure is instantly (and unluckily) fatal...
    use Your::Module  fail =&gt; sub { carp(@_); exit(13) };
</pre>
<p><i>Restricting how client code can signal failure</i></p>
<p>Because the call to &quot;ON_FAILURE&quot; must occur in your module's &quot;import()&quot; subroutine, you always have ultimate control over what types of failure signaling the client code may request from your module.</p>
<p>For example, to prevent client code from requesting &quot;return undef&quot; behaviours:</p>

<pre>    sub import {
        my ($package, %named_arg) = @_;
        croak &quot;Can't specify 'undef' as a failure handler&quot;
            if $named_arg{'fail'} eq 'undef';
        ON_FAILURE $named_arg{'fail'};
    }
</pre>
<p>or to quietly convert 'die' behaviours into (much more useful) 'croak' behaviours:</p>

<pre>    sub import {
        my ($package, %named_arg) = @_;
        $named_arg{'fail'} =~ s/^die$/croak/;
        ON_FAILURE $named_arg{'fail'};
    }
</pre>
<p><i>Specifying a module's default failure handler</i></p>
<p>In any scope where no explicit failure signaling behaviour has been specified, Lexical::Failure defaults to its standard 'croak' behaviour (see &quot;Named failure handlers&quot;).</p>
<p>However, you can also specify a different default for your module, by adding a named argument when you load Lexical::Failure:</p>

<pre>    # Default to full confession on failure...
    use Lexical::Failure  default =&gt; 'confess';
    # Default to 'return undef or empty list' on failure...
    use Lexical::Failure  default =&gt; 'null';
    # Default to instant fatality on failure...
    use Lexical::Failure  default =&gt; sub { carp(@_); exit() };
</pre>
<p>The values allowed for the 'default' option are somewhat more restrictive than those which can be passed directly to &quot;ON_FAILURE&quot;; you can specify only standard named handlers (see &quot;Named failure handlers&quot;) or a subroutine reference.</p>
<p>If you need your default to be a non-standard named handler (see &quot;Specifying additional named failure handlers&quot;) or a reference to a variable, you must arrange that in your &quot;import()&quot; instead. For example:</p>

<pre>    sub import {
        my ($package, %named_arg) = @_;
        # Install failure signaling, if specified...
        if (defined $named_arg{'fail'}) {
            ON_FAILURE $named_arg{'fail'};
        }
        # Otherwise, default to pushing errors onto a package variable
        # (yeah, this is a HORRIBLE idea, but it's what our boss decided!)
        else {
            ON_FAILURE \@Your::Module::errors;
        }
    }
</pre>
<p><i>Specifying additional named failure handlers</i></p>
<p>The six standard named failure handlers provide convenient declarative shortcuts for client code. That is, instead of constantly having to create messy subroutines like:</p>

<pre>    use Your::Module 
        fail =&gt; sub {
            return Lexical::Failure::Objects-&gt;new(
                        msg     =&gt; (@_ == 1 ? $_[0] : &quot;@_&quot;),
                        context =&gt; [caller 1],
                   );
        };
</pre>
<p>client code can just request:</p>

<pre>    use Your::Module  fail =&gt; 'failobj';
</pre>
<p>However, you may wish to offer a similar declarative interface for other failure-signaling behaviours that your client code is likely to need. For example:</p>

<pre>    use Your::Module  fail =&gt; 'logged';
    use Your::Module  fail =&gt; 'exit';
    use Your::Module  fail =&gt; 'loud undef';
</pre>
<p>Lexical::Failure provides a simple way to set up extra named handlers like these. You just specify the name and associated callback for each when loading the module:</p>

<pre>    package Your::Module;
    use Lexical::Failure  handlers =&gt; {
        'logged'     =&gt;  sub { $logger-&gt;error(@_);     },
        'exit'       =&gt;  sub { say @_; exit;           },
        'loud undef' =&gt;  sub { carp(@_); return undef; },
    };
</pre>
<p>The 'handlers' option expects a reference to a hash, in which each key is the name of a new named failure handler, and each corresponding value is a reference to a subroutine implementing the behaviour of that named handler.</p>
<p>Once specified, any of the new handler names may be passed to &quot;ON_FAILURE&quot; to specify that &quot;fail&quot; should use the corresponding callback to signal failures.</p>
<p>Note that any extra named handlers defined in this way are only available from the module in which they are defined.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;Unknown failure handler: %s&quot;</dt> 
<dd>You called &quot;ON_FAILURE&quot; with a string as the handler specification. However, that string was not one of the standard named handlers ('confess', 'croak', 'die', 'failobj', 'undef', or 'null'), nor any of the extra handlers you may have specified with a 'handlers' option when loading Lexical::Failure. <p>Did you perhaps misspell the handler name?</p> </dd> 
<dt>&quot;Unknown default failure handler: %s&quot;</dt> 
<dd>When loading Lexical::Failure, you specified a default handler for all scopes like so:  <pre>    use Lexical::Failure  default =&gt; 'SOME_STRING';
    </pre> <p>However, the string you specified did not match the name of any of the standard handlers ('confess', 'croak', 'die', 'failobj', 'undef', or 'null') nor the name of any handler you had specified yourself using the 'handlers' option.</p> <p>Did you perhaps misspell the handler name?</p> </dd> 
<dt>&quot;Can't call ON_FAILURE after compilation&quot;</dt> 
<dd>Lexical failure handlers must be specified at compile-time (usually in your module's &quot;import()&quot; subroutine). However, you called &quot;ON_FAILURE&quot; at runtime. <p>Move the call into your module's &quot;import()&quot;, or into some other subroutine that &quot;import()&quot; calls.</p> </dd> 
<dt>&quot;Can't call ON_FAILURE outside a subroutine&quot;</dt> 
<dd>You probably attempted to set up a lexical handler at the top level of your module's source code. For example:  <pre>    package Your::Module;
    use Lexical::Failure;
    ON_FAILURE('die');
    </pre> <p>The lexical hinting mechanism that Lexical::Failure uses only works when &quot;ON_FAILURE&quot; is called from within your module's &quot;import()&quot; subroutine (or from a subroutine that &quot;import()&quot; itself calls).</p> <p>To achieve the &quot;set a default handler for my module&quot; effect intended in the previous example, rewrite it either as:</p>  <pre>    package Your::Module;
    use Lexical::Failure;
    sub import { ON_FAILURE('die'); }
    </pre> <p>or simply:</p>  <pre>    package Your::Module;
    use Lexical::Failure default =&gt; 'die';
    </pre> </dd> 
<dt>&quot;Missing rename for %s&quot;</dt> 
<dd>You tried to rename either &quot;fail&quot; or &quot;ON_FAILURE&quot; as part of your &quot;use Lexical::Failure&quot; call, but forgot to include the new name for the subroutine (i.e. you left out the argument expected after 'fail' or 'ON_FAILURE').</dd> 
<dt>&quot;Missing specification for %s&quot;</dt> 
<dd>You tried to specify either the 'default' or 'handlers' option as part of your &quot;use Lexical::Failure&quot; call, but forgot to include the corresponding default value or handlers hash (i.e. you left out the argument expected after 'default' or 'handlers').</dd> 
<dt>&quot;Value for %s option must be a %s&quot;</dt> 
<dd>You passed a <i>keyword</i> &quot;=&gt;&quot; <i>value</i> pair to &quot;use Lexical::Failure&quot;, but the value was of the wrong type for that particular keyword. See &quot;Changing the names of the API keywords&quot; or &quot;Specifying a module's default failure handler&quot; or &quot;Specifying additional named failure handlers&quot; for the correct usage.</dd> 
<dt>&quot;Handlers in 'handlers' hash must all be code references&quot;</dt> 
<dd>The 'handlers' option to &quot;use Lexical::Failure&quot; expects a reference to a hash in which each value is a code reference. At least one of the values in the hash you passed was something else.</dd> 
<dt>&quot;Unexpected argument (%s)&quot;</dt> 
<dd>&quot;use Lexical::Failure&quot; accepts only four arguments:  <pre>    use Lexical::Failure (
        fail       =&gt; $NEW_NAME,
        ON_FAILURE =&gt; $NEW_NAME,
        default    =&gt; $HANDLER_NAME,
        handlers   =&gt; \%HANDLER_HASH,
    );
    </pre> <p>You attempted to pass it something else. Or perhaps you misspelled one of the above keywords?</p> </dd> 
<dt>&quot;Invalid handler type (%s) in call to ON_FAILURE&quot;</dt> 
<dd>The argument passed to &quot;ON_FAILURE&quot; must be either a string (i.e. the name of a named handler) or a reference to a subroutine (i.e. the handler itself) or a reference to a variable (i.e. the lvalue into which error messages are to be assigned). <p>You passed it something else (probably a regex or a reference to a reference).</p> </dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Lexical::Failure requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>Requires the modules: Scope::Upper, Keyword::Simple, and Test::Effects.</p>
<p>Also requires the Lexical::Failure::Objects helper module included in its distribution.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-lexical-failure@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>Damian Conway &quot;&lt;DCONWAY@CPAN.org&gt;&quot;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2013, Damian Conway &quot;&lt;DCONWAY@CPAN.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
