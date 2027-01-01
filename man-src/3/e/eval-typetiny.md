---
title: "Eval::TypeTiny(3)"
name: "eval-typetiny"
section: "3"
letter: "e"
url: "/docs/linux/man/3-eval-typetiny/"
description: "Eval::TypeTiny – utility to evaluate a string of Perl code in a clean environment"
---

<p>Eval::TypeTiny – utility to evaluate a string of Perl code in a clean environment</p> <h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>This module is used by Type::Tiny to compile coderefs from strings of Perl code, and hashrefs of variables to close over.</p> <h3>Functions</h3>
<p>By default this module exports one function, which works much like the similarly named function from Eval::Closure:</p>
<dl> 
<dt>&quot;eval_closure(source =&gt; $source, environment =&gt; \%env, %opt)&quot;</dt> 

</dl>
<p>Other functions can be imported on request:</p>
<dl> 
<dt>&quot;set_subname( $fully_qualified_name, $coderef )&quot;</dt> 
<dd>Works like the similarly named function from Sub::Util, but will fallback to doing nothing if neither Sub::Util nor Sub::Name are available. Also will cowardly refuse the set the name of a coderef a second time if it's already named it.</dd> 
<dt>&quot;type_to_coderef( $type, %options )&quot;</dt> 
<dd>Turns a Type::Tiny object into a coderef, suitable for installing into a symbol table to create a function like &quot;ArrayRef&quot; or &quot;Int&quot;. (Actually should work for any object which provides &quot;is_parameterizable&quot;, &quot;parameterize&quot;, and &quot;qualified_name&quot; methods, such as Type::Coercion.) <p>$options{post_method} can be a string of Perl indicating a method to call on the type constraint before returning it. For example '-&gt;moose_type'.</p> <p>$options{description} can be a description of the coderef which may be shown in stack traces, etc.</p> <p>The coderef will be named using &quot;set_subname&quot; unless $options{anonymous} is true.</p> <p>If $type is undef, then it is assumed that the type constraint hasn't been defined yet but will later, yet you still want a function now. $options{type_library} and $options{type_name} will be used to find the type constraint when the function gets called.</p> </dd>
</dl> <h3>Constants</h3>
<p>The following constants may be exported, but are not by default.</p>
<dl> 
<dt>&quot;HAS_LEXICAL_SUBS&quot;</dt> 
<dd>Boolean indicating whether Eval::TypeTiny has support for lexical subs. (This feature requires Perl 5.18.)</dd> 
<dt>&quot;ALIAS_IMPLEMENTATION&quot;</dt> 
<dd>Returns a string indicating what implementation of &quot;alias =&gt; 1&quot; is being used. Eval::TypeTiny will automatically choose the best implementation. This constant can be matched against the &quot;IMPLEMENTATION_*&quot; constants.</dd> 
<dt>&quot;IMPLEMENTATION_NATIVE&quot;</dt> 
<dd>If &quot;ALIAS_IMPLEMENTATION eq IMPLEMENTATION_NATIVE&quot; then Eval::TypeTiny is currently using Perl 5.22's native alias feature. This requires Perl 5.22.</dd> 
<dt>&quot;IMPLEMENTATION_DEVEL_LEXALIAS&quot;</dt> 
<dd>If &quot;ALIAS_IMPLEMENTATION eq IMPLEMENTATION_DEVEL_LEXALIAS&quot; then Eval::TypeTiny is currently using Devel::LexAlias to provide aliases.</dd> 
<dt>&quot;IMPLEMENTATION_PADWALKER&quot;</dt> 
<dd>If &quot;ALIAS_IMPLEMENTATION eq IMPLEMENTATION_PADWALKER&quot; then Eval::TypeTiny is currently using PadWalker to provide aliases.</dd> 
<dt>&quot;IMPLEMENTATION_TIE&quot;</dt> 
<dd>If &quot;ALIAS_IMPLEMENTATION eq IMPLEMENTATION_TIE&quot; then Eval::TypeTiny is using the fallback implementation of aliases using &quot;tie&quot;. This is the slowest implementation, and may cause problems in certain edge cases, like trying to alias already-tied variables, but it's the only way to implement &quot;alias =&gt; 1&quot; without a recent version of Perl or one of the two optional modules mentioned above.</dd> 
<dt>&quot;NICE_PROTOTYPES&quot;</dt> 
<dd>If this is true, then type_to_coderef will give parameterizable type constraints the slightly nicer prototype of &quot;(;$)&quot; instead of the default &quot;(;@)&quot;. This allows constructs like:  <pre>   ArrayRef[Int] | HashRef[Int]
    </pre> <p>... to &quot;just work&quot;.</p> </dd>
</dl> <h2>EVALUATION ENVIRONMENT</h2>
<p>The evaluation is performed in the presence of strict, but the absence of warnings. (This is different to Eval::Closure which enables warnings for compiled closures.)</p>
<p>The feature pragma is not active in the evaluation environment, so the following will not work:</p>

<pre>   use feature qw(say);
   use Eval::TypeTiny qw(eval_closure);
   
   my $say_all = eval_closure(
      source =&gt; 'sub { say for @_ }',
   );
   $say_all-&gt;(&quot;Hello&quot;, &quot;World&quot;);
</pre>
<p>The feature pragma does not &quot;carry over&quot; into the stringy eval. It is of course possible to import pragmas into the evaluated string as part of the string itself:</p>

<pre>   use Eval::TypeTiny qw(eval_closure);
   
   my $say_all = eval_closure(
      source =&gt; 'sub { use feature qw(say); say for @_ }',
   );
   $say_all-&gt;(&quot;Hello&quot;, &quot;World&quot;);
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Eval::Closure, Error::TypeTiny::Compilation.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
