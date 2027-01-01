---
title: "Sub::HandlesVia::CodeGenerator(3)"
name: "sub-handlesvia-codegenerator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia-codegenerator/"
description: "Sub::HandlesVia::CodeGenerator – looks at a Handler and generates a string of Perl code for it"
---

<p>Sub::HandlesVia::CodeGenerator – looks at a Handler and generates a string of Perl code for it</p> <h2>DESCRIPTION</h2>
<p><b>This module is part of Sub::HandlesVia's internal API.</b> It is mostly of interest to people extending Sub::HandlesVia.</p>
<p>Sub::HandlesVia toolkits create a code generator for each attribute they're dealing with, and use the code generator to generate Perl code for one or more delegated methods.</p> <h2>CONSTRUCTORS</h2> <h3>new( %attributes )</h3>
<p>Standard Moose-like constructor.</p> <h2>ATTRIBUTES</h2> <h3>&quot;toolkit&quot; <b>Object</b></h3>
<p>The toolkit which made this code generator.</p> <h3>&quot;target&quot; <b>ClassName|RoleName</b></h3>
<p>The target package for generated methods.</p> <h3>&quot;sandboxing_package&quot; <b>ClassName|RoleName|Undef</b></h3>
<p>Package name to use as a sandbox; the default is usually fine.</p> <h3>&quot;attribute&quot; <b>Str|ArrayRef</b></h3>
<p>The attribute delegated to.</p> <h3>&quot;attribute_spec&quot; <b>HashRef</b></h3>
<p>Informational only.</p> <h3>&quot;is_method&quot; <b>Bool</b></h3>
<p>Indicates whether the generated code should be methods rather than functions. This defaults to true, and false isn't really tested or well-defined.</p> <h3>&quot;env&quot; <b>HashRef</b></h3>
<p>Variables which need to be closed over when compiling coderefs.</p> <h3>&quot;isa&quot; <b>Maybe[TypeTiny]</b></h3>
<p>The type constraint for the attribute.</p> <h3>&quot;coerce&quot; <b>Bool</b></h3>
<p>Should the attribute coerce?</p> <h3>&quot;method_installer&quot; <b>CodeRef</b></h3>
<p>A coderef which can be called with $method_name and $coderef, will install the method. Note that it isn't passed the package to install into (which can be found in &quot;target&quot;), so that would need to be closed over.</p> <h3>&quot;generator_for_self&quot; <b>CodeRef</b></h3>
<p>A coderef which if called, generates a string like '$_[0]'.</p>
<p>Has a sensible default.</p>
<p>All the &quot;generator_for_XXX&quot; methods are called as methods, so have the code generator object as an invocant.</p> <h3>&quot;generator_for_slot&quot; <b>CodeRef</b></h3>
<p>A coderef which if called, generates a string like '$_[0]{attrname}'.</p> <h3>&quot;generator_for_get&quot; <b>CodeRef</b></h3>
<p>A coderef which if called, generates a string like '$_[0]-&gt;attrname'.</p> <h3>&quot;generator_for_set&quot; <b>CodeRef</b></h3>
<p>A coderef which if called with a parameter, generates a string like &quot;\$_[0]-&gt;_set_attrname( $parameter )&quot;.</p> <h3>&quot;generator_for_simple_default&quot; <b>CodeRef</b></h3>
<p>A coderef which if called with a parameter, generates a string like 'undef' or 'q[]' or '{}'.</p>
<p>The parameter is a handler object, which offers a &quot;default_for_reset&quot; attribute which might be able to provide a useful fallback.</p> <h3>&quot;generator_for_args&quot; <b>CodeRef</b></h3>
<p>A coderef which if called, generates a string like '@_[1..$#_]'.</p>
<p>Has a sensible default.</p> <h3>&quot;generator_for_argc&quot; <b>CodeRef</b></h3>
<p>A coderef which if called, generates a string like '$#_'.</p>
<p>Has a sensible default.</p> <h3>&quot;generator_for_argc&quot; <b>CodeRef</b></h3>
<p>A coderef which if called with a parameter, generates a string like &quot;\$_[$parameter + 1]&quot;.</p>
<p>Has a sensible default.</p> <h3>&quot;generator_for_currying&quot; <b>CodeRef</b></h3>
<p>A coderef which if called with a parameter, generates a string like &quot;splice(\@_,1,0,$parameter);&quot;.</p>
<p>Has a sensible default.</p> <h3>&quot;generator_for_usage_string&quot; <b>CodeRef</b></h3>
<p>The default is this coderef:</p>

<pre>  sub {
    @_==3 or die;
    shift;
    my $method_name = shift;
    my $guts = shift;
    return &quot;\$instance-&gt;$method_name($guts)&quot;;
  }
</pre> <h3>&quot;generator_for_type_assertion&quot; <b>CodeRef</b></h3>
<p>Called as a method and passed a hashref compilation environment, a type constraint, and a variable name. Generates code to assert that the variable value meets the type constraint, with coercion if appropriate.</p> <h3>&quot;generator_for_error&quot; <b>CodeRef</b></h3>
<p>Called as a method and passed a Perl string which is an expression evaluating to an error message. Generates code to throw the error.</p> <h3>&quot;generator_for_prelude&quot; <b>CodeRef</b></h3>
<p>By default is a coderef returning the empty string. Can be used to generate some additional statements which will be inserted near the top of the method being generated. (Typically after parameter checks but before doing anything serious.) This can be used to unlock a read-only attribute, for example.</p> <h3>&quot;get_is_lvalue&quot; <b>Bool</b></h3>
<p>Indicates wheter the code generated by &quot;generator_for_get&quot; will be suitable for used as an lvalue.</p> <h3>&quot;set_checks_isa&quot; <b>Bool</b></h3>
<p>Indicates wheter the code generated by &quot;generator_for_set&quot; will do type checks.</p> <h3>&quot;set_strictly&quot; <b>Bool</b></h3>
<p>Indicates wheter we want to ensure that the setter is always called, and we should not try to bypass it, even if we have an lvalue getter.</p> <h2>METHODS</h2>
<p>For each &quot;generator_for_XXX&quot; attribute, there's a corresponding &quot;generate_XXX&quot; method to actually call the coderef, possibly including additional processing.</p> <h3>&quot;generate_and_install_method( $method_name, $handler )&quot;</h3>
<p>Given a handler and a method name, will generate a coderef for the handler and install it into the target package.</p> <h3>&quot;generate_coderef_for_handler( $method_name, $handler )&quot;</h3>
<p>As above, but just returns the coderef rather than installs it.</p> <h3>&quot;install_method( $method_name, $coderef )&quot;</h3>
<p>Installs a coderef into the target package with the given name.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-sub-handlesvia/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Sub::HandlesVia.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020, 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
