---
title: "Params::ValidationCompiler(3)"
name: "params-validationcompiler"
section: "3"
letter: "p"
url: "/docs/linux/man/3-params-validationcompiler/"
description: "Params::ValidationCompiler – Build an optimized subroutine parameter validator once, use it forever"
---

<p>Params::ValidationCompiler – Build an optimized subroutine parameter validator once, use it forever</p> <h2>VERSION</h2>
<p>version 0.31</p> <h2>SYNOPSIS</h2>
<pre><code>    use Types::Standard qw( Int Str );
    use Params::ValidationCompiler qw( validation_for );
    {
        my $validator = validation_for(
            params =&gt; {
                foo =&gt; { type =&gt; Int },
                bar =&gt; {
                    type     =&gt; Str,
                    optional =&gt; 1,
                },
                baz =&gt; {
                    type    =&gt; Int,
                    default =&gt; 42,
                },
            },
        );
        sub foo {
            my %args = $validator-&gt;(@_);
        }
    }
    {
        my $validator = validation_for(
            params =&gt; [
                { type =&gt; Int },
                {
                    type     =&gt; Str,
                    optional =&gt; 1,
                },
            ],
        );
        sub bar {
            my ( $int, $str ) = $validator-&gt;(@_);
        }
    }
    {
        my $validator = validation_for(
            params =&gt; [
                foo =&gt; { type =&gt; Int },
                bar =&gt; {
                    type     =&gt; Str,
                    optional =&gt; 1,
                },
            ],
            named_to_list =&gt; 1,
        );
        sub baz {
            my ( $foo, $bar ) = $validator-&gt;(@_);
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module creates a customized, highly efficient parameter checking subroutine. It can handle named or positional parameters, and can return the parameters as key/value pairs or a list of values.</p>
<p>In addition to type checks, it also supports parameter defaults, optional parameters, and extra &quot;slurpy&quot; parameters.</p> <h2>PARAMETERS</h2>
<p>This module has two options exports, &quot;validation_for&quot; and &quot;source_for&quot;. Both of these subs accept the same options:</p> <h3>params</h3>
<p>An arrayref or hashref containing a parameter specification.</p>
<p>If you pass a hashref then the generated validator sub will expect named parameters. The &quot;params&quot; value should be a hashref where the parameter names are keys and the specs are the values.</p>
<p>If you pass an arrayref and &quot;named_to_list&quot; is false, the validator will expect positional params. Each element of the &quot;params&quot; arrayref should be a parameter spec.</p>
<p>If you pass an arrayref and &quot;named_to_list&quot; is true, the validator will expect named params, but will return a list of values. In this case the arrayref should contain a <i>list</i> of key/value pairs, where parameter names are the keys and the specs are the values.</p>
<p>Each spec can contain either a boolean or hashref. If the spec is a boolean, this indicates required (true) or optional (false).</p>
<p>The spec hashref accepts the following keys:</p>
<ul> <li>type <p>A type object. This can be a Moose type (from Moose or MooseX::Types), a Type::Tiny type, or a Specio type.</p> <p>If the type has coercions, those will always be used.</p> </li> <li>default <p>This can either be a simple (non-reference) scalar or a subroutine reference. The sub ref will be called without any arguments (for now).</p> </li> <li>optional <p>A boolean indicating whether or not the parameter is optional. By default, parameters are required unless you provide a default.</p> </li>
</ul> <h3>slurpy</h3>
<p>If this is a simple true value, then the generated subroutine accepts additional arguments not specified in &quot;params&quot;. By default, extra arguments cause an exception.</p>
<p>You can also pass a type constraint here, in which case all extra arguments must be values of the specified type.</p> <h3>named_to_list</h3>
<p>If this is true, the generated subroutine will expect a list of key-value pairs or a hashref and it will return a list containing only values. The &quot;params&quot; you pass must be a arrayref of key-value pairs. The order of these pairs determines the order in which values are returned.</p>
<p>You cannot combine &quot;slurpy&quot; with &quot;named_to_list&quot; as there is no way to know how to order the extra return values.</p> <h3>return_object</h3>
<p>If this is true, the generated subroutine will return an object instead of a hashref. You cannot set this option to true if you set either or &quot;slurpy&quot; or &quot;named_to_list&quot;.</p>
<p>The object's methods correspond to the parameter names passed to the subroutine. While calling methods on an object is slower than accessing a hashref, the advantage is that if you typo a parameter name you'll get a helpful error.</p>
<p>If you have Class::XSAccessor installed then this will be used to create the class's methods, which makes it fairly fast.</p>
<p>The returned object is in a generated class. Do not rely on this class name being anything in specific, and don't check this object using &quot;isa&quot;, &quot;DOES&quot;, or anything similar.</p>
<p>When &quot;return_object&quot; is true, the parameter spec hashref also accepts to the following additional keys:</p>
<ul> <li>getter <p>Use this to set an explicit getter method name for the parameter. By default the method name will be the same as the parameter name. Note that if the parameter name is not a valid sub name, then you will get an error compiling the validation sub unless you specify a getter for the parameter.</p> </li> <li>predicate <p>Use this to ask for a predicate method to be created for this parameter. The predicate method returns true if the parameter was passed and false if it wasn't. Note that this is only useful for optional parameters, but you can ask for a predicate for any parameter.</p> </li>
</ul> <h2>EXPORTS</h2>
<p>The exported subs are:</p> <h3>validation_for(...)</h3>
<p>This returns a subroutine that implements the specific parameter checking. This subroutine expects to be given the parameters to validate in @_. If all the parameters are valid, it will return the validated parameters (with defaults as appropriate), either as a list of key-value pairs or as a list of just values. If any of the parameters are invalid it will throw an exception.</p>
<p>For validators expected named params, the generated subroutine accepts either a list of key-value pairs or a single hashref. Otherwise the validator expects a list of values.</p>
<p>For now, you must shift off the invocant yourself.</p>
<p>This subroutine accepts the following additional parameters:</p>
<ul> <li>name <p>If this is given, then the generated subroutine will be named using Sub::Util. This is strongly recommended as it makes it possible to distinguish different check subroutines when profiling or in stack traces.</p> <p>This name will also be used in some exception messages, even if Sub::Util is not available.</p> <p>Note that you must install Sub::Util yourself separately, as it is not required by this distribution, in order to avoid requiring a compiler.</p> </li> <li>name_is_optional <p>If this is true, then the name is ignored when &quot;Sub::Util&quot; is not installed. If this is false, then passing a name when Sub::Util cannot be loaded causes an exception.</p> <p>This is useful for CPAN modules where you want to set a name if you can, but you do not want to add a prerequisite on Sub::Util.</p> </li> <li>debug <p>Sets the &quot;EVAL_CLOSURE_PRINT_SOURCE&quot; environment variable to true before calling &quot;Eval::Closure::eval_closure()&quot;. This causes the source of the subroutine to be printed before it's &quot;eval&quot;'d.</p> </li>
</ul> <h3>source_for(...)</h3>
<p>This returns a two element list. The first is a string containing the source code for the generated sub. The second is a hashref of &quot;environment&quot; variables to be used when generating the subroutine. These are the arguments that are passed to Eval::Closure.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Params-ValidationCompiler/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Params-ValidationCompiler can be found at &lt;https://github.com/houseabsolute/Params-ValidationCompiler&gt;.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time (let's all have a chuckle at that together).</p>
<p>To donate, log into PayPal and send money to autarch@urth.org, or use the button at &lt;https://houseabsolute.com/foss-donations/&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Gregory Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Gregory Oschwald &lt;oschwald@gmail.com&gt;</li> <li>Tomasz Konojacki &lt;me@xenu.pl&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 - 2023 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
