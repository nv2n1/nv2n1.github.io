---
title: "Type::Params::Parameter(3)"
name: "type-params-parameter"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-params-parameter/"
description: "Type::Params::Parameter – internal representation of a parameter in a function signature"
---

<p>Type::Params::Parameter – internal representation of a parameter in a function signature</p> <h2>STATUS</h2>
<p>This module is not covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>This is mostly internal code, but can be used to provide basic introspection for signatures.</p> <h3>Constructor</h3>
<dl> 
<dt>new(%attributes)</dt> 

</dl> <h3>Attributes</h3>
<p>All attributes are read-only.</p>
<dl> 
<dt>&quot;type&quot; <b>TypeTiny</b></dt> 
<dd>Type constraint for the parameter.</dd> 
<dt>&quot;default&quot; <b>CodeRef|ScalarRef|Ref|Str|Undef</b></dt> 
<dd>A default for the parameter: either a coderef to generate a value, a reference to a string of Perl code to generate the value, an a reference to an empty array or empty hash, a literal string to use as a default, or a literal undef to use as a default.</dd> 
<dt>&quot;strictness&quot; <b>Bool|ScalarRef</b></dt> 
<dd>A boolean indicating whether to be stricter with type checks, or a reference to a string of Perl code naming a Perl variable or constant which controls strict behaviour.</dd> 
<dt>&quot;clone&quot; <b>Bool</b></dt> 
<dd>The method for accessing this is called &quot;should_clone&quot; for no particular reason.</dd> 
<dt>&quot;coerce&quot; <b>Bool</b></dt> 
<dd>Defaults to true if &quot;type&quot; has a coercion.</dd> 
<dt>&quot;optional&quot; <b>Bool</b></dt> 
<dd>Defaults to true if there is a &quot;default&quot; or if &quot;type&quot; is a subtype of <b>Optional</b>.</dd> 
<dt>&quot;in_list&quot; <b>Bool</b></dt> 
<dd>Boolean that is only used when the signature has the &quot;list_to_named&quot; feature enabled.</dd> 
<dt>&quot;default_on_undef&quot; <b>Bool</b></dt> 
<dd>Should the default be triggered if the caller passes an explicit undef?</dd>
</dl>
<p><i>Attributes related to named parameters</i></p>
<dl> 
<dt>&quot;name&quot; <b>Str</b></dt> 
 
<dt>&quot;alias&quot; <b>ArrayRef[Str]</b></dt> 
 
<dt>&quot;getter&quot; <b>Str</b></dt> 
 
<dt>&quot;predicate&quot; <b>Str</b></dt> 

</dl> <h3>Methods</h3>
<p><i>Predicates</i></p>
<p>Predicate methods return true/false to indicate the presence or absence of attributes.</p>
<dl> 
<dt>&quot;has_type&quot;</dt> 
 
<dt>&quot;has_default&quot;</dt> 
 
<dt>&quot;has_strictness&quot;</dt> 
 
<dt>&quot;has_name&quot;</dt> 
 
<dt>&quot;has_alias&quot;</dt> 

</dl>
<p><i>Other methods</i></p>
<dl> 
<dt>&quot;might_supply_new_value&quot;</dt> 
<dd>Indicates that the parameter can't simply be referenced within @_ because a default value might be used, the given value might be coerced, or the given value might be cloned using Storable.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Type::Params, Type::Params::Signature.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2023-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
