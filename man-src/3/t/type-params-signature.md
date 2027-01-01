---
title: "Type::Params::Signature(3)"
name: "type-params-signature"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-params-signature/"
description: "Type::Params::Signature – internal representation of a function signature"
---

<p>Type::Params::Signature – internal representation of a function signature</p> <h2>STATUS</h2>
<p>This module is not covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>This is mostly internal code, but can be used to provide basic introspection for signatures.</p> <h3>Constructors</h3>
<dl> 
<dt>new(%attributes)</dt> 
 
<dt>&quot;new_from_compile($style, %attributes)&quot;</dt> 
 
<dt>new_from_v2api(\%attributes)</dt> 

</dl> <h3>Attributes</h3>
<p>All attributes are read-only.</p>
<dl> 
<dt>&quot;package&quot; <b>ClassName</b></dt> 
<dd>The package we're providing a signature for. Will be used to look up any stringy type names.</dd> 
<dt>&quot;subname&quot; <b>Str</b></dt> 
<dd>The sub we're providing a signature for.</dd> 
<dt>&quot;description&quot; <b>Str</b></dt> 
 
<dt>&quot;method&quot; <b>ArrayRef[InstanceOf['Type::Params::Parameter']]</b></dt> 
 
<dt>&quot;head&quot; <b>ArrayRef[InstanceOf['Type::Params::Parameter']]</b></dt> 
 
<dt>&quot;tail&quot; <b>ArrayRef[InstanceOf['Type::Params::Parameter']]</b></dt> 
 
<dt>&quot;parameters&quot; <b>ArrayRef[InstanceOf['Type::Params::Parameter']]</b></dt> 
 
<dt>&quot;slurpy&quot; <b>InstanceOf['Type::Params::Parameter']</b></dt> 
 
<dt>&quot;on_die&quot; <b>CodeRef</b></dt> 
 
<dt>&quot;strictness&quot; <b>Bool|ScalarRef</b></dt> 
 
<dt>&quot;next&quot; <b>CodeRef</b></dt> 
 
<dt>&quot;goto_next&quot; <b>CodeRef</b></dt> 
<dd>Alias for &quot;next&quot;.</dd> 
<dt>&quot;can_shortcut&quot; <b>Bool</b></dt> 
<dd>Indicates whether the signature has no potential to alter @_ allowing it to be returned without being copied if type checks pass. Generally speaking, you should not provide this to the constructor and rely on Type::Params::Signature to figure it out.</dd> 
<dt>&quot;coderef&quot; <b>InstanceOf['Eval::TypeTiny::CodeAccumulator']</b></dt> 
<dd>You probably don't want to provide this to the constructor. The whole point of this module is to build it for you!</dd>
</dl>
<p><i>Attributes related to named parameters</i></p>
<dl> 
<dt>&quot;is_named&quot; <b>Bool</b></dt> 
 
<dt>&quot;allow_dash&quot; <b>Bool</b></dt> 
 
<dt>&quot;bless&quot; <b>Bool|ClassName</b></dt> 
 
<dt>&quot;class&quot; <b>ClassName</b></dt> 
 
<dt>&quot;constructor&quot; <b>Str</b></dt> 
 
<dt>&quot;class_attributes&quot; <b>HashRef</b></dt> 
<dd>HashRef suitable for passing to the &quot;import&quot; method of Class::XSAccessor. A default will be generated based on &quot;parameters&quot;</dd> 
<dt>&quot;named_to_list&quot; <b>ArrayRef</b></dt> 
<dd>Can be coerced from a bool based on &quot;parameters&quot;.</dd> 
<dt>&quot;list_to_named&quot; <b>Bool</b></dt> 
 
<dt>&quot;oo_trace&quot; <b>Bool</b></dt> 
<dd>Defaults to true. Indicates whether blessed $arg hashrefs created by the signature will include a '~~caller' key.</dd>
</dl>
<p><i>Bare attributes</i></p>
<p>These attributes may be passed to the constructors and may do something, but no methods are provided to access the values later.</p>
<dl> 
<dt>&quot;positional&quot; or &quot;pos&quot; <b>ArrayRef</b></dt> 
 
<dt>&quot;named&quot; <b>ArrayRef</b></dt> 
 
<dt>&quot;multiple&quot; or &quot;multi&quot; <b>ArrayRef</b></dt> 
 
<dt>&quot;returns&quot; <b>Bool</b></dt> 
<dd>Shortcut for setting &quot;returns_scalar&quot; and &quot;returns_list&quot; simultaneously.</dd> 
<dt>&quot;want_source&quot; <b>Bool</b></dt> 
 
<dt>&quot;want_details&quot; <b>Bool</b></dt> 
 
<dt>&quot;want_object&quot; <b>Bool</b></dt> 
 
<dt>&quot;rationalize_slurpies&quot; <b>Bool</b></dt> 

</dl> <h3>Methods</h3>
<p><i>Predicates</i></p>
<p>Predicate methods return true/false to indicate the presence or absence of attributes.</p>
<dl> 
<dt>&quot;has_description&quot;</dt> 
 
<dt>&quot;has_head&quot;</dt> 
 
<dt>&quot;has_tail&quot;</dt> 
 
<dt>&quot;has_parameters&quot;</dt> 
 
<dt>&quot;has_slurpy&quot;</dt> 
 
<dt>&quot;has_on_die&quot;</dt> 
 
<dt>&quot;has_strictness&quot;</dt> 
 
<dt>&quot;has_returns_scalar&quot;</dt> 
 
<dt>&quot;has_returns_list&quot;</dt> 

</dl>
<p><i>Class making methods</i></p>
<p>These methods will be called automatically during object construction and should not typically be called. They are public methods in case it is desired to subclass Type::Params::Signature.</p>
<dl> 
<dt>&quot;make_class_pp&quot;</dt> 
<dd>Builds the class specified in &quot;bless&quot; by evaluating Perl code.</dd> 
<dt>&quot;make_class_xs&quot;</dt> 
<dd>Builds the class specified in &quot;bless&quot; using Class::XSAccessor.</dd> 
<dt>&quot;make_class&quot;</dt> 
<dd>Calls either &quot;make_class_pp&quot; or &quot;make_class_xs&quot;.</dd> 
<dt>&quot;make_class_pp_code&quot;</dt> 
<dd>Generates the code for &quot;make_class_pp&quot;.</dd>
</dl>
<p><i>Other methods</i></p>
<dl> 
<dt>&quot;BUILD&quot;</dt> 
<dd>Called by the constructors. You should not call this.</dd> 
<dt>&quot;return_wanted&quot;</dt> 
<dd>Normally returns the signature coderef, unless &quot;want_source&quot;, &quot;want_details&quot;, or &quot;want_object&quot; were provided to the constructor, in which case it will return the source code for the coderef, a hashref of details, or $self.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>&quot;PERL_TYPE_PARAMS_XS&quot;</dt> 
<dd>Affects the building of accessors for $arg objects. If set to true, will use Class::XSAccessor. If set to false, will use pure Perl. If this environment variable does not exist, will use Class::XSAccessor. <p>If Class::XSAccessor is not installed or is too old, pure Perl will always be used as a fallback.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Type::Params, Type::Params::Parameter, Type::Params::Alternatives.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2023-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
