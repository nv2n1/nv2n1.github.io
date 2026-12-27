---
title: "Params::Check(3)"
name: "params-check"
section: "3"
letter: "p"
url: "/docs/linux/man/3-params-check/"
description: "Params::Check – A generic input parsing/checking mechanism."
---

<p>Params::Check – A generic input parsing/checking mechanism.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Params::Check qw[check allow last_error];
    sub fill_personal_info {
        my %hash = @_;
        my $x;
        my $tmpl = {
            firstname   =&gt; { required   =&gt; 1, defined =&gt; 1 },
            lastname    =&gt; { required   =&gt; 1, store =&gt; \$x },
            gender      =&gt; { required   =&gt; 1,
                             allow      =&gt; [qr/M/i, qr/F/i],
                           },
            married     =&gt; { allow      =&gt; [0,1] },
            age         =&gt; { default    =&gt; 21,
                             allow      =&gt; qr/^\d+$/,
                           },
            phone       =&gt; { allow =&gt; [ sub { return 1 if /$valid_re/ },
                                        '1-800-PERL' ]
                           },
            id_list     =&gt; { default        =&gt; [],
                             strict_type    =&gt; 1
                           },
            employer    =&gt; { default =&gt; 'NSA', no_override =&gt; 1 },
        };
        ### check() returns a hashref of parsed args on success ###
        my $parsed_args = check( $tmpl, \%hash, $VERBOSE )
                            or die qw[Could not parse arguments!];
        ... other code here ...
    }
    my $ok = allow( $colour, [qw|blue green yellow|] );
    my $error = Params::Check::last_error();</code></pre><h2>DESCRIPTION</h2>
<p>Params::Check is a generic input parsing/checking mechanism.</p>
<p>It allows you to validate input via a template. The only requirement is that the arguments must be named.</p>
<p>Params::Check can do the following things for you:</p>
<ul> <li>Convert all keys to lowercase</li> <li>Check if all required arguments have been provided</li> <li>Set arguments that have not been provided to the default</li> <li>Weed out arguments that are not supported and warn about them to the user</li> <li>Validate the arguments given by the user based on strings, regexes, lists or even subroutines</li> <li>Enforce type integrity if required</li>
</ul>
<p>Most of Params::Check's power comes from its template, which we'll discuss below:</p> <h2>Template</h2>
<p>As you can see in the synopsis, based on your template, the arguments provided will be validated.</p>
<p>The template can take a different set of rules per key that is used.</p>
<p>The following rules are available:</p>
<dl> 
<dt>default</dt> 
<dd>This is the default value if none was provided by the user. This is also the type &quot;strict_type&quot; will look at when checking type integrity (see below).</dd> 
<dt>required</dt> 
<dd>A boolean flag that indicates if this argument was a required argument. If marked as required and not provided, <b>check()</b> will fail.</dd> 
<dt>strict_type</dt> 
<dd>This does a ref() check on the argument provided. The &quot;ref&quot; of the argument must be the same as the &quot;ref&quot; of the default value for this check to pass. <p>This is very useful if you insist on taking an array reference as argument for example.</p> </dd> 
<dt>defined</dt> 
<dd>If this template key is true, enforces that if this key is provided by user input, its value is &quot;defined&quot;. This just means that the user is not allowed to pass &quot;undef&quot; as a value for this key and is equivalent to: <br/> allow =&gt; sub { defined $_[0] &amp;&amp; OTHER TESTS }</dd> 
<dt>no_override</dt> 
<dd>This allows you to specify &quot;constants&quot; in your template. ie, they keys that are not allowed to be altered by the user. It pretty much allows you to keep all your &quot;configurable&quot; data in one place; the &quot;Params::Check&quot; template.</dd> 
<dt>store</dt> 
<dd>This allows you to pass a reference to a scalar, in which the data will be stored:  <pre>    my $x;
    my $args = check(foo =&gt; { default =&gt; 1, store =&gt; \$x }, $input);
    </pre> <p>This is basically shorthand for saying:</p>  <pre>    my $args = check( { foo =&gt; { default =&gt; 1 }, $input );
    my $x    = $args-&gt;{foo};
    </pre> <p>You can alter the global variable $Params::Check::NO_DUPLICATES to control whether the &quot;store&quot;'d key will still be present in your result set. See the &quot;Global Variables&quot; section below.</p> </dd> 
<dt>allow</dt> 
<dd>A set of criteria used to validate a particular piece of data if it has to adhere to particular rules. <p>See the allow() function for details.</p> </dd>
</dl> <h2>Functions</h2> <h3>check( \%tmpl, \%args, [$verbose] );</h3>
<p>This function is not exported by default, so you'll have to ask for it via:</p>

<pre>    use Params::Check qw[check];
</pre>
<p>or use its fully qualified name instead.</p>
<p>&quot;check&quot; takes a list of arguments, as follows:</p>
<dl> 
<dt>Template</dt> 
<dd>This is a hash reference which contains a template as explained in the &quot;SYNOPSIS&quot; and &quot;Template&quot; section.</dd> 
<dt>Arguments</dt> 
<dd>This is a reference to a hash of named arguments which need checking.</dd> 
<dt>Verbose</dt> 
<dd>A boolean to indicate whether &quot;check&quot; should be verbose and warn about what went wrong in a check or not. <p>You can enable this program wide by setting the package variable $Params::Check::VERBOSE to a true value. For details, see the section on &quot;Global Variables&quot; below.</p> </dd>
</dl>
<p>&quot;check&quot; will return when it fails, or a hashref with lowercase keys of parsed arguments when it succeeds.</p>
<p>So a typical call to check would look like this:</p>

<pre>    my $parsed = check( \%template, \%arguments, $VERBOSE )
                    or warn q[Arguments could not be parsed!];
</pre>
<p>A lot of the behaviour of check() can be altered by setting package variables. See the section on &quot;Global Variables&quot; for details on this.</p> <h3>allow( $test_me, \@criteria );</h3>
<p>The function that handles the &quot;allow&quot; key in the template is also available for independent use.</p>
<p>The function takes as first argument a key to test against, and as second argument any form of criteria that are also allowed by the &quot;allow&quot; key in the template.</p>
<p>You can use the following types of values for allow:</p>
<dl> 
<dt>string</dt> 
<dd>The provided argument MUST be equal to the string for the validation to pass.</dd> 
<dt>regexp</dt> 
<dd>The provided argument MUST match the regular expression for the validation to pass.</dd> 
<dt>subroutine</dt> 
<dd>The provided subroutine MUST return true in order for the validation to pass and the argument accepted. <p>(This is particularly useful for more complicated data).</p> </dd> 
<dt>array ref</dt> 
<dd>The provided argument MUST equal one of the elements of the array ref for the validation to pass. An array ref can hold all the above values.</dd>
</dl>
<p>It returns true if the key matched the criteria, or false otherwise.</p> <h3><b>last_error()</b></h3>
<p>Returns a string containing all warnings and errors reported during the last time &quot;check&quot; was called.</p>
<p>This is useful if you want to report then some other way than &quot;carp&quot;'ing when the verbose flag is on.</p>
<p>It is exported upon request.</p> <h2>Global Variables</h2>
<p>The behaviour of Params::Check can be altered by changing the following global variables:</p> <h3>$Params::Check::VERBOSE</h3>
<p>This controls whether Params::Check will issue warnings and explanations as to why certain things may have failed. If you set it to 0, Params::Check will not output any warnings.</p>
<p>The default is 1 when warnings are enabled, 0 otherwise;</p> <h3>$Params::Check::STRICT_TYPE</h3>
<p>This works like the &quot;strict_type&quot; option you can pass to &quot;check&quot;, which will turn on &quot;strict_type&quot; globally for all calls to &quot;check&quot;.</p>
<p>The default is 0;</p> <h3>$Params::Check::ALLOW_UNKNOWN</h3>
<p>If you set this flag, unknown options will still be present in the return value, rather than filtered out. This is useful if your subroutine is only interested in a few arguments, and wants to pass the rest on blindly to perhaps another subroutine.</p>
<p>The default is 0;</p> <h3>$Params::Check::STRIP_LEADING_DASHES</h3>
<p>If you set this flag, all keys passed in the following manner:</p>

<pre>    function( -key =&gt; 'val' );
</pre>
<p>will have their leading dashes stripped.</p> <h3>$Params::Check::NO_DUPLICATES</h3>
<p>If set to true, all keys in the template that are marked as to be stored in a scalar, will also be removed from the result set.</p>
<p>Default is false, meaning that when you use &quot;store&quot; as a template key, &quot;check&quot; will put it both in the scalar you supplied, as well as in the hashref it returns.</p> <h3>$Params::Check::PRESERVE_CASE</h3>
<p>If set to true, Params::Check will no longer convert all keys from the user input to lowercase, but instead expect them to be in the case the template provided. This is useful when you want to use similar keys with different casing in your templates.</p>
<p>Understand that this removes the case-insensitivity feature of this module.</p>
<p>Default is 0;</p> <h3>$Params::Check::ONLY_ALLOW_DEFINED</h3>
<p>If set to true, Params::Check will require all values passed to be &quot;defined&quot;. If you wish to enable this on a 'per key' basis, use the template option &quot;defined&quot; instead.</p>
<p>Default is 0;</p> <h3>$Params::Check::SANITY_CHECK_TEMPLATE</h3>
<p>If set to true, Params::Check will sanity check templates, validating for errors and unknown keys. Although very useful for debugging, this can be somewhat slow in hot-code and large loops.</p>
<p>To disable this check, set this variable to &quot;false&quot;.</p>
<p>Default is 1;</p> <h3>$Params::Check::WARNINGS_FATAL</h3>
<p>If set to true, Params::Check will &quot;croak&quot; when an error during template validation occurs, rather than return &quot;false&quot;.</p>
<p>Default is 0;</p> <h3>$Params::Check::CALLER_DEPTH</h3>
<p>This global modifies the argument given to caller() by Params::Check::check() and is useful if you have a custom wrapper function around Params::Check::check(). The value must be an integer, indicating the number of wrapper functions inserted between the real function call and Params::Check::check().</p>
<p>Example wrapper function, using a custom stacktrace:</p>

<pre>    sub check {
        my ($template, $args_in) = @_;
        local $Params::Check::WARNINGS_FATAL = 1;
        local $Params::Check::CALLER_DEPTH = $Params::Check::CALLER_DEPTH + 1;
        my $args_out = Params::Check::check($template, $args_in);
        my_stacktrace(Params::Check::last_error) unless $args_out;
        return $args_out;
    }
</pre>
<p>Default is 0;</p> <h2>Acknowledgements</h2>
<p>Thanks to Richard Soderberg for his performance improvements.</p> <h2>BUG REPORTS</h2>
<p>Please report bugs or other issues to &lt;bug-params-check@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p>
