---
title: "Params::Validate(3)"
name: "params-validate"
section: "3"
letter: "p"
url: "/docs/linux/man/3-params-validate/"
description: "Params::Validate – Validate method/function parameters"
---

<p>Params::Validate – Validate method/function parameters</p> <h2>VERSION</h2>
<p>version 1.31</p> <h2>SYNOPSIS</h2>
<pre><code>    use Params::Validate qw(:all);
    # takes named params (hash or hashref)
    sub foo {
        validate(
            @_, {
                foo =&gt; 1,    # mandatory
                bar =&gt; 0,    # optional
            }
        );
    }
    # takes positional params
    sub bar {
        # first two are mandatory, third is optional
        validate_pos( @_, 1, 1, 0 );
    }
    sub foo2 {
        validate(
            @_, {
                foo =&gt;
                    # specify a type
                    { type =&gt; ARRAYREF },
                bar =&gt;
                    # specify an interface
                    { can =&gt; [ 'print', 'flush', 'frobnicate' ] },
                baz =&gt; {
                    type      =&gt; SCALAR,     # a scalar ...
                                             # ... that is a plain integer ...
                    regex     =&gt; qr/^\d+$/,
                    callbacks =&gt; {           # ... and smaller than 90
                        'less than 90' =&gt; sub { shift() &lt; 90 },
                    },
                }
            }
        );
    }
    sub callback_with_custom_error {
        validate(
            @_,
            {
                foo =&gt; {
                    callbacks =&gt; {
                        'is an integer' =&gt; sub {
                            return 1 if $_[0] =~ /^-?[1-9][0-9]*$/;
                            die "$_[0] is not a valid integer value";
                        },
                    },
                }
            }
        );
    }
    sub with_defaults {
        my %p = validate(
            @_, {
                # required
                foo =&gt; 1,
                # $p{bar} will be 99 if bar is not given. bar is now
                # optional.
                bar =&gt; { default =&gt; 99 }
            }
        );
    }
    sub pos_with_defaults {
        my @p = validate_pos( @_, 1, { default =&gt; 99 } );
    }
    sub sets_options_on_call {
        my %p = validate_with(
            params =&gt; \@_,
            spec   =&gt; { foo =&gt; { type =&gt; SCALAR, default =&gt; 2 } },
            normalize_keys =&gt; sub { $_[0] =~ s/^-//; lc $_[0] },
        );
    }</code></pre><h2>DESCRIPTION</h2>
<p><b>I would recommend you consider using Params::ValidationCompiler</b> <b>instead. That module, despite being pure Perl, is </b><b><i>significantly</i></b><b> faster than</b> <b>this one, at the cost of having to adopt a type system such as Specio,</b> <b>Type::Tiny, or the one shipped with Moose</b>.</p>
<p>This module allows you to validate method or function call parameters to an arbitrary level of specificity. At the simplest level, it is capable of validating the required parameters were given and that no unspecified additional parameters were passed in.</p>
<p>It is also capable of determining that a parameter is of a specific type, that it is an object of a certain class hierarchy, that it possesses certain methods, or applying validation callbacks to arguments.</p> <h3>EXPORT</h3>
<p>The module always exports the validate() and validate_pos() functions.</p>
<p>It also has an additional function available for export, &quot;validate_with&quot;, which can be used to validate any type of parameters, and set various options on a per-invocation basis.</p>
<p>In addition, it can export the following constants, which are used as part of the type checking. These are &quot;SCALAR&quot;, &quot;ARRAYREF&quot;, &quot;HASHREF&quot;, &quot;CODEREF&quot;, &quot;GLOB&quot;, &quot;GLOBREF&quot;, and &quot;SCALARREF&quot;, &quot;UNDEF&quot;, &quot;OBJECT&quot;, &quot;BOOLEAN&quot;, and &quot;HANDLE&quot;. These are explained in the section on Type Validation.</p>
<p>The constants are available via the export tag &quot;:types&quot;. There is also an &quot;:all&quot; tag which includes all of the constants as well as the validation_options() function.</p> <h2>PARAMETER VALIDATION</h2>
<p>The validation mechanisms provided by this module can handle both named or positional parameters. For the most part, the same features are available for each. The biggest difference is the way that the validation specification is given to the relevant subroutine. The other difference is in the error messages produced when validation checks fail.</p>
<p>When handling named parameters, the module will accept either a hash or a hash reference.</p>
<p>Subroutines expecting named parameters should call the validate() subroutine like this:</p>

<pre>    validate(
        @_, {
            parameter1 =&gt; validation spec,
            parameter2 =&gt; validation spec,
            ...
        }
    );
</pre>
<p>Subroutines expecting positional parameters should call the validate_pos() subroutine like this:</p>

<pre>    validate_pos( @_, { validation spec }, { validation spec } );
</pre> <h3>Mandatory/Optional Parameters</h3>
<p>If you just want to specify that some parameters are mandatory and others are optional, this can be done very simply.</p>
<p>For a subroutine expecting named parameters, you would do this:</p>

<pre>    validate( @_, { foo =&gt; 1, bar =&gt; 1, baz =&gt; 0 } );
</pre>
<p>This says that the &quot;foo&quot; and &quot;bar&quot; parameters are mandatory and that the &quot;baz&quot; parameter is optional. The presence of any other parameters will cause an error.</p>
<p>For a subroutine expecting positional parameters, you would do this:</p>

<pre>    validate_pos( @_, 1, 1, 0, 0 );
</pre>
<p>This says that you expect at least 2 and no more than 4 parameters. If you have a subroutine that has a minimum number of parameters but can take any maximum number, you can do this:</p>

<pre>    validate_pos( @_, 1, 1, (0) x (@_ - 2) );
</pre>
<p>This will always be valid as long as at least two parameters are given. A similar construct could be used for the more complex validation parameters described further on.</p>
<p>Please note that this:</p>

<pre>    validate_pos( @_, 1, 1, 0, 1, 1 );
</pre>
<p>makes absolutely no sense, so don't do it. Any zeros must come at the end of the validation specification.</p>
<p>In addition, if you specify that a parameter can have a default, then it is considered optional.</p> <h3>Type Validation</h3>
<p>This module supports the following simple types, which can be exported as constants:</p>
<ul> <li>SCALAR <p>A scalar which is not a reference, such as 10 or 'hello'. A parameter that is undefined is <b>not</b> treated as a scalar. If you want to allow undefined values, you will have to specify &quot;SCALAR | UNDEF&quot;.</p> </li> <li>ARRAYREF <p>An array reference such as &quot;[1, 2, 3]&quot; or &quot;\@foo&quot;.</p> </li> <li>HASHREF <p>A hash reference such as &quot;{ a =&gt; 1, b =&gt; 2 }&quot; or &quot;\%bar&quot;.</p> </li> <li>CODEREF <p>A subroutine reference such as &quot;\&amp;foo_sub&quot; or &quot;sub { print &quot;hello&quot; }&quot;.</p> </li> <li>GLOB <p>This one is a bit tricky. A glob would be something like *FOO, but not &quot;\*FOO&quot;, which is a glob reference. It should be noted that this trick:</p>  <pre>    my $fh = do { local *FH; };
    </pre> <p>makes $fh a glob, not a glob reference. On the other hand, the return value from &quot;Symbol::gensym&quot; is a glob reference. Either can be used as a file or directory handle.</p> </li> <li>GLOBREF <p>A glob reference such as &quot;\*FOO&quot;. See the GLOB entry above for more details.</p> </li> <li>SCALARREF <p>A reference to a scalar such as &quot;\$x&quot;.</p> </li> <li>UNDEF <p>An undefined value</p> </li> <li>OBJECT <p>A blessed reference.</p> </li> <li>BOOLEAN <p>This is a special option, and is just a shortcut for &quot;UNDEF | SCALAR&quot;.</p> </li> <li>HANDLE <p>This option is also special, and is just a shortcut for &quot;GLOB | GLOBREF&quot;. However, it seems likely that most people interested in either globs or glob references are likely to really be interested in whether the parameter in question could be a valid file or directory handle.</p> </li>
</ul>
<p>To specify that a parameter must be of a given type when using named parameters, do this:</p>

<pre>    validate(
        @_, {
            foo =&gt; { type =&gt; SCALAR },
            bar =&gt; { type =&gt; HASHREF }
        }
    );
</pre>
<p>If a parameter can be of more than one type, just use the bitwise or (&quot;|&quot;) operator to combine them.</p>

<pre>    validate( @_, { foo =&gt; { type =&gt; GLOB | GLOBREF } );
</pre>
<p>For positional parameters, this can be specified as follows:</p>

<pre>    validate_pos( @_, { type =&gt; SCALAR | ARRAYREF }, { type =&gt; CODEREF } );
</pre> <h3>Interface Validation</h3>
<p>To specify that a parameter is expected to have a certain set of methods, we can do the following:</p>

<pre>    validate(
        @_, {
            foo =&gt;
                # just has to be able to -&gt;bar
                { can =&gt; 'bar' }
        }
    );
 ... or ...
    validate(
        @_, {
            foo =&gt;
                # must be able to -&gt;bar and -&gt;print
                { can =&gt; [qw( bar print )] }
        }
    );
</pre> <h3>Class Validation</h3>
<p>A word of warning. When constructing your external interfaces, it is probably better to specify what methods you expect an object to have rather than what class it should be of (or a child of). This will make your API much more flexible.</p>
<p>With that said, if you want to validate that an incoming parameter belongs to a class (or child class) or classes, do:</p>

<pre>    validate(
        @_,
        { foo =&gt; { isa =&gt; 'My::Frobnicator' } }
    );
 ... or ...
    validate(
        @_,
        # must be both, not either!
        { foo =&gt; { isa =&gt; [qw( My::Frobnicator IO::Handle )] } }
    );
</pre> <h3>Regex Validation</h3>
<p>If you want to specify that a given parameter must match a specific regular expression, this can be done with &quot;regex&quot; spec key. For example:</p>

<pre>    validate(
        @_,
        { foo =&gt; { regex =&gt; qr/^\d+$/ } }
    );
</pre>
<p>The value of the &quot;regex&quot; key may be either a string or a pre-compiled regex created via &quot;qr&quot;.</p>
<p>If the value being checked against a regex is undefined, the regex is explicitly checked against the empty string ('') instead, in order to avoid &quot;Use of uninitialized value&quot; warnings.</p>
<p>The &quot;Regexp::Common&quot; module on CPAN is an excellent source of regular expressions suitable for validating input.</p> <h3>Callback Validation</h3>
<p>If none of the above are enough, it is possible to pass in one or more callbacks to validate the parameter. The callback will be given the <b>value</b> of the parameter as its first argument. Its second argument will be all the parameters, as a reference to either a hash or array. Callbacks are specified as hash reference. The key is an id for the callback (used in error messages) and the value is a subroutine reference, such as:</p>

<pre>    validate(
        @_,
        {
            foo =&gt; {
                callbacks =&gt; {
                    'smaller than a breadbox' =&gt; sub { shift() &lt; $breadbox },
                    'green or blue'           =&gt; sub {
                        return 1 if $_[0] eq 'green' || $_[0] eq 'blue';
                        die &quot;$_[0] is not green or blue!&quot;;
                    }
                }
            }
        }
    );
    validate(
        @_, {
            foo =&gt; {
                callbacks =&gt; {
                    'bigger than baz' =&gt; sub { $_[0] &gt; $_[1]-&gt;{baz} }
                }
            }
        }
    );
</pre>
<p>The callback should return a true value if the value is valid. If not, it can return false or die. If you return false, a generic error message will be thrown by &quot;Params::Validate&quot;.</p>
<p>If your callback dies instead you can provide a custom error message. If the callback dies with a plain string, this string will be appended to an exception message generated by &quot;Params::Validate&quot;. If the callback dies with a reference (blessed or not), then this will be rethrown as-is by &quot;Params::Validate&quot;.</p> <h3>Untainting</h3>
<p>If you want values untainted, set the &quot;untaint&quot; key in a spec hashref to a true value, like this:</p>

<pre>    my %p = validate(
        @_, {
            foo =&gt; { type =&gt; SCALAR, untaint =&gt; 1 },
            bar =&gt; { type =&gt; ARRAYREF }
        }
    );
</pre>
<p>This will untaint the &quot;foo&quot; parameter if the parameters are valid.</p>
<p>Note that untainting is only done if <i>all parameters</i> are valid. Also, only the return values are untainted, not the original values passed into the validation function.</p>
<p>Asking for untainting of a reference value will not do anything, as &quot;Params::Validate&quot; will only attempt to untaint the reference itself.</p> <h3>Mandatory/Optional Revisited</h3>
<p>If you want to specify something such as type or interface, plus the fact that a parameter can be optional, do this:</p>

<pre>    validate(
        @_, {
            foo =&gt; { type =&gt; SCALAR },
            bar =&gt; { type =&gt; ARRAYREF, optional =&gt; 1 }
        }
    );
</pre>
<p>or this for positional parameters:</p>

<pre>    validate_pos(
        @_,
        { type =&gt; SCALAR },
        { type =&gt; ARRAYREF, optional =&gt; 1 }
    );
</pre>
<p>By default, parameters are assumed to be mandatory unless specified as optional.</p> <h3>Dependencies</h3>
<p>It also possible to specify that a given optional parameter depends on the presence of one or more other optional parameters.</p>

<pre>    validate(
        @_, {
            cc_number =&gt; {
                type     =&gt; SCALAR,
                optional =&gt; 1,
                depends  =&gt; [ 'cc_expiration', 'cc_holder_name' ],
            },
            cc_expiration  =&gt; { type =&gt; SCALAR, optional =&gt; 1 },
            cc_holder_name =&gt; { type =&gt; SCALAR, optional =&gt; 1 },
        }
    );
</pre>
<p>In this case, &quot;cc_number&quot;, &quot;cc_expiration&quot;, and &quot;cc_holder_name&quot; are all optional. However, if &quot;cc_number&quot; is provided, then &quot;cc_expiration&quot; and &quot;cc_holder_name&quot; must be provided as well.</p>
<p>This allows you to group together sets of parameters that all must be provided together.</p>
<p>The validate_pos() version of dependencies is slightly different, in that you can only depend on one other parameter. Also, if for example, the second parameter 2 depends on the fourth parameter, then it implies a dependency on the third parameter as well. This is because if the fourth parameter is required, then the user must also provide a third parameter so that there can be four parameters in total.</p>
<p>&quot;Params::Validate&quot; will die if you try to depend on a parameter not declared as part of your parameter specification.</p> <h3>Specifying defaults</h3>
<p>If the validate() or validate_pos() functions are called in a list context, they will return a hash or containing the original parameters plus defaults as indicated by the validation spec.</p>
<p>If the function is not called in a list context, providing a default in the validation spec still indicates that the parameter is optional.</p>
<p>The hash or array returned from the function will always be a copy of the original parameters, in order to leave @_ untouched for the calling function.</p>
<p>Simple examples of defaults would be:</p>

<pre>    my %p = validate( @_, { foo =&gt; 1, bar =&gt; { default =&gt; 99 } } );
    my @p = validate_pos( @_, 1, { default =&gt; 99 } );
</pre>
<p>In scalar context, a hash reference or array reference will be returned, as appropriate.</p> <h2>USAGE NOTES</h2> <h3>Validation failure</h3>
<p>By default, when validation fails &quot;Params::Validate&quot; calls Carp::confess(). This can be overridden by setting the &quot;on_fail&quot; option, which is described in the &quot;GLOBAL&quot; OPTIONS section.</p> <h3>Method calls</h3>
<p>When using this module to validate the parameters passed to a method call, you will probably want to remove the class/object from the parameter list <b>before</b> calling validate() or validate_pos(). If your method expects named parameters, then this is necessary for the validate() function to actually work, otherwise @_ will not be usable as a hash, because it will first have your object (or class) <b>followed</b> by a set of keys and values.</p>
<p>Thus the idiomatic usage of validate() in a method call will look something like this:</p>

<pre>    sub method {
        my $self = shift;
        my %params = validate(
            @_, {
                foo =&gt; 1,
                bar =&gt; { type =&gt; ARRAYREF },
            }
        );
    }
</pre> <h3>Speeding Up Validation</h3>
<p>In most cases, the validation spec will remain the same for each call to a subroutine. In that case, you can speed up validation by defining the validation spec just once, rather than on each call to the subroutine:</p>

<pre>    my %spec = ( ... );
    sub foo {
        my %params = validate( @_, \%spec );
    }
</pre>
<p>You can also use the &quot;state&quot; feature to do this:</p>

<pre>    use feature 'state';
    sub foo {
        state $spec = { ... };
        my %params = validate( @_, $spec );
    }
</pre> <h2>&quot;GLOBAL&quot; OPTIONS</h2>
<p>Because the API for the validate() and validate_pos() functions does not make it possible to specify any options other than the validation spec, it is possible to set some options as pseudo-'globals'. These allow you to specify such things as whether or not the validation of named parameters should be case sensitive, for one example.</p>
<p>These options are called pseudo-'globals' because these settings are <b>only applied to calls originating from the package that set the</b> <b>options</b>.</p>
<p>In other words, if I am in package &quot;Foo&quot; and I call validation_options(), those options are only in effect when I call validate() from package &quot;Foo&quot;.</p>
<p>While this is quite different from how most other modules operate, I feel that this is necessary in able to make it possible for one module/application to use Params::Validate while still using other modules that also use Params::Validate, perhaps with different options set.</p>
<p>The downside to this is that if you are writing an app with a standard calling style for all functions, and your app has ten modules, <b>each</b> <b>module must include a call to </b><b>validation_options()</b>. You could of course write a module that all your modules use which uses various trickery to do this when imported.</p> <h3>Options</h3>
<ul> <li>normalize_keys =&gt; $callback <p>This option is only relevant when dealing with named parameters.</p> <p>This callback will be used to transform the hash keys of both the parameters and the parameter spec when validate() or validate_with() are called.</p> <p>Any alterations made by this callback will be reflected in the parameter hash that is returned by the validation function. For example:</p>  <pre>    sub foo {
        return validate_with(
            params =&gt; \@_,
            spec   =&gt; { foo =&gt; { type =&gt; SCALAR } },
            normalize_keys =&gt;
                sub { my $k = shift; $k =~ s/^-//; return uc $k },
        );
    }
    %p = foo( foo =&gt; 20 );
    # $p{FOO} is now 20
    %p = foo( -fOo =&gt; 50 );
    # $p{FOO} is now 50
    </pre> <p>The callback must return a defined value.</p> <p>If a callback is given then the deprecated &quot;ignore_case&quot; and &quot;strip_leading&quot; options are ignored.</p> </li> <li>allow_extra =&gt; $boolean <p>If true, then the validation routine will allow extra parameters not named in the validation specification. In the case of positional parameters, this allows an unlimited number of maximum parameters (though a minimum may still be set). Defaults to false.</p> </li> <li>on_fail =&gt; $callback <p>If given, this callback will be called whenever a validation check fails. It will be called with a single parameter, which will be a string describing the failure. This is useful if you wish to have this module throw exceptions as objects rather than as strings, for example.</p> <p>This callback is expected to die() internally. If it does not, the validation will proceed onwards, with unpredictable results.</p> <p>The default is to simply use the Carp module's confess() function.</p> </li> <li>stack_skip =&gt; $number <p>This tells Params::Validate how many stack frames to skip when finding a subroutine name to use in error messages. By default, it looks one frame back, at the immediate caller to validate() or validate_pos(). If this option is set, then the given number of frames are skipped instead.</p> </li> <li>ignore_case =&gt; $boolean <p>DEPRECATED</p> <p>This is only relevant when dealing with named parameters. If it is true, then the validation code will ignore the case of parameter names. Defaults to false.</p> </li> <li>strip_leading =&gt; $characters <p>DEPRECATED</p> <p>This too is only relevant when dealing with named parameters. If this is given then any parameters starting with these characters will be considered equivalent to parameters without them entirely. For example, if this is specified as '-', then &quot;-foo&quot; and &quot;foo&quot; would be considered identical.</p> </li>
</ul> <h2>PER-INVOCATION OPTIONS</h2>
<p>The validate_with() function can be used to set the options listed above on a per-invocation basis. For example:</p>

<pre>    my %p = validate_with(
        params =&gt; \@_,
        spec   =&gt; {
            foo =&gt; { type    =&gt; SCALAR },
            bar =&gt; { default =&gt; 10 }
        },
        allow_extra =&gt; 1,
    );
</pre>
<p>In addition to the options listed above, it is also possible to set the option &quot;called&quot;, which should be a string. This string will be used in any error messages caused by a failure to meet the validation spec.</p>
<p>This subroutine will validate named parameters as a hash if the &quot;spec&quot; parameter is a hash reference. If it is an array reference, the parameters are assumed to be positional.</p>

<pre>    my %p = validate_with(
        params =&gt; \@_,
        spec   =&gt; {
            foo =&gt; { type    =&gt; SCALAR },
            bar =&gt; { default =&gt; 10 }
        },
        allow_extra =&gt; 1,
        called      =&gt; 'The Quux::Baz class constructor',
    );
    my @p = validate_with(
        params =&gt; \@_,
        spec   =&gt; [
            { type    =&gt; SCALAR },
            { default =&gt; 10 }
        ],
        allow_extra =&gt; 1,
        called      =&gt; 'The Quux::Baz class constructor',
    );
</pre> <h2>DISABLING VALIDATION</h2>
<p>If the environment variable &quot;PERL_NO_VALIDATION&quot; is set to something true, then validation is turned off. This may be useful if you only want to use this module during development but don't want the speed hit during production.</p>
<p>The only error that will be caught will be when an odd number of parameters are passed into a function/method that expects a hash.</p>
<p>If you want to selectively turn validation on and off at runtime, you can directly set the $Params::Validate::NO_VALIDATION global variable. It is <b>strongly</b> recommended that you <b>localize</b> any changes to this variable, because other modules you are using may expect validation to be on when they execute. For example:</p>

<pre>    {
        local $Params::Validate::NO_VALIDATION = 1;
        # no error
        foo( bar =&gt; 2 );
    }
    # error
    foo( bar =&gt; 2 );
    sub foo {
        my %p = validate( @_, { foo =&gt; 1 } );
        ...;
    }
</pre>
<p>But if you want to shoot yourself in the foot and just turn it off, go ahead!</p> <h2>SPECIFYING AN IMPLEMENTATION</h2>
<p>This module ships with two equivalent implementations, one in XS and one in pure Perl. By default, it will try to load the XS version and fall back to the pure Perl implementation as needed. If you want to request a specific version, you can set the &quot;PARAMS_VALIDATE_IMPLEMENTATION&quot; environment variable to either &quot;XS&quot; or &quot;PP&quot;. If the implementation you ask for cannot be loaded, then this module will die when loaded.</p> <h2>TAINT MODE</h2>
<p>The XS implementation of this module has some problems Under taint mode with versions of Perl before 5.14. If validation <i>fails</i>, then instead of getting the expected error message you'll get a message like &quot;Insecure dependency in eval_sv&quot;. This can be worked around by either untainting the arguments yourself, using the pure Perl implementation, or upgrading your Perl.</p> <h2>LIMITATIONS</h2>
<p>Right now there is no way (short of a callback) to specify that something must be of one of a list of classes, or that it must possess one of a list of methods. If this is desired, it can be added in the future.</p>
<p>Ideally, there would be only one validation function. If someone figures out how to do this, please let me know.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Params-Validate/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Params-Validate can be found at &lt;https://github.com/houseabsolute/Params-Validate&gt;.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time (let's all have a chuckle at that together).</p>
<p>To donate, log into PayPal and send money to autarch@urth.org, or use the button at &lt;https://houseabsolute.com/foss-donations/&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Ilya Martynov &lt;ilya@martynov.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Andy Grundman &lt;andyg@activestate.com&gt;</li> <li>Diab Jerius &lt;djerius@cfa.harvard.edu&gt;</li> <li>E. Choroba &lt;choroba@matfyz.cz&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Ivan Bessarabov &lt;ivan@bessarabov.ru&gt;</li> <li>J.R. Mash &lt;jmash.code@gmail.com&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Noel Maddy &lt;zhtwnpanta@gmail.com&gt;</li> <li>Olivier Mengué &lt;dolmen@cpan.org&gt;</li> <li>Tony Cook &lt;tony@develop-help.com&gt;</li> <li>Vincent Pit &lt;perl@profvince.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2001 - 2022 by Dave Rolsky and Ilya Martynov.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
