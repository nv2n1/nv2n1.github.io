---
title: "Sublike::Extended(3)"
name: "sublike-extended"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sublike-extended/"
description: "\"Sublike::Extended\" – enable extended features when parsing \"sub\"-like syntax"
---

<p>&quot;Sublike::Extended&quot; – enable extended features when parsing &quot;sub&quot;-like syntax</p> <h2>SYNOPSIS</h2>
<pre><code>   use v5.26;
   use Sublike::Extended;
   use experimental 'signatures';
   extended sub greet (:$name = "world") {
      say "Hello, $name";
   }
   greet( name =&gt; $ENV{USER} );</code></pre><p>Or, since version 0.29:</p><pre><code>   use v5.26;
   use Sublike::Extended 0.29 'sub';
   use experimental 'signatures';
   sub greet (:$name = "world") {
      say "Hello, $name";
   }
   greet( name =&gt; $ENV{USER} );</code></pre><h2>DESCRIPTION</h2>
<p>This module extends the syntax for declaring named or anonymous subroutines using Perl's builtin &quot;sub&quot; keyword, or other similar keywords provided by third-party modules, to enable parsing of extra features.</p>
<p>By default, this module provides a new keyword, &quot;extended&quot;, which parses the extra syntax required. Optionally <i>since version 0.29</i>, this module can additionally take over the handling of the &quot;sub&quot; keyword itself, allowing this extra syntax to be used without the &quot;extended&quot; prefix keyword. As this ability may be surprising to unsuspecting readers, this is not done by default and must be explicitly requested with the &quot;sub&quot; import argument:</p>

<pre>   use Sublike::Extended 'sub';
</pre>
<p>On Perl 5.38 or above, this can also take over handling of the &quot;method&quot; keyword when using &quot;feature 'class'&quot;.</p>

<pre>   use Sublike::Extended 'method';
</pre>
<p>Currently, the only extended features that are provided are related to the parsing of a subroutine signature. Since signatures are only available on Perl version 5.26 or later, this module is unlikely to be useful in earlier versions of Perl.</p> <h3>Named Parameters</h3>
<p>Extended subroutines can declare named parameters in the signature, after any positional ones. These take the form of a name prefixed by a colon character. The caller of such a function should pass values for these parameters by the usual name-value pair syntax that would be used for passing into a regular hash. Within the body of the subroutine the values passed into these are unpacked into regular lexical variables.</p>

<pre>   sub colour (:$red, :$green, :$blue) {
      ... # $red, $green and $blue are available as regular lexicals
   }
   # argument order at the caller site is not important
   colour(green =&gt; 1, blue =&gt; 2, red =&gt; 3);
</pre>
<p>Positional parameters <i>can</i> be placed after optional positional ones, but in order to make use of them the caller would have to pass a value for every positional parameter including the optional ones first. This is unlikely to be very useful; if you want to have optional parameters and named parameters, use named optional ones after any <i>mandatory</i> positional parameters.</p>
<p>As with positional parameters, they are normally mandatory, but can be made optional by supplying a defaulting expression. If the caller fails to pass a value corresponding to an optional parameter, the default expression is evaluated and used instead.</p>

<pre>   sub f (:$x0, :$x1, :$x2 = 0) { ... }
   # The caller must provide x0 and x1, but x2 is optional
</pre>
<p><i>Since version 0.23</i> named parameters can be given defaulting expressions with the &quot;//=&quot; or &quot;||=&quot; operators, meaning their defaults apply also if the caller passed a present-but-undef, or present-but-false value.</p>

<pre>   sub f (:$x0, :$x1, :$x2 //= 0) { ... }
   # $x2 will be set to 0 even if the caller passes  x2 =&gt; undef
</pre>
<p>An optional slurpy hash or (<i>since version 0.24</i>) slurpy array is also permitted after all of these. It will contain the values of any other name-value pairs given by the caller, after those corresponding to named parameters have already been extracted.</p>

<pre>   sub g (:$alpha, :$beta, %rest) { ... }
   sub g (:$alpha, :$beta, @rest) { ... }
</pre>
<p>In the case of a slurpy array, it will contain every argument value that was not consumed as a named parameter pair, in the original order passed by the caller, including any duplicates.</p>
<p>This syntax is compatible with that proposed by PPC0024 &lt;https://github.com/Perl/PPCs/blob/main/ppcs/ppc0024-signature-named-parameters.md&gt;, which will become available in Perl version 5.43.5.</p> <h3>Parameter Attributes</h3>
<p>Parameters to extended subroutines can use attribute syntax to apply extra attributes to individual parameters.</p>

<pre>   sub info ($x :Attribute) { ... }
</pre>
<p>Any attributes that are available are ones that have been previously registered with XS::Parse::Sublike using its XS-level API. The particular behaviour of such an attribute would be defined by whatever module provided the attribute.</p> <h3>Refalias Parameters</h3>
<p><i>Since version 0.40.</i></p>
<p>Parameters to extended subroutines can use refalias syntax in order to create lexical variables that alias, rather than contain copies of, variables that callers pass in references.</p>

<pre>   sub h (\@items) { ... }
   # The caller must provide an ARRAY reference
   my @arr = (1, 2, 3, 4, 5);
   h(\@arr);
</pre>
<p>This syntax is similar to refalias assignment as provided by &quot;The 'refaliasing' feature&quot; in feature. This example creates a lexical array variable within the body of the function, which aliases an array passed <i>by reference</i> from the caller.</p>
<p>Refaliased variables may be scalars, arrays, or hashes. For argument handling purposes each will act like a positional scalar which consumes a reference to a variable of the matching type. If the caller does not pass a reference, or a reference to a mismatched type of variable, an exception is thrown as part of argument handling in the signature.</p>
<p><i>Since version 0.41</i> named parameters may also use refalias assignment, using the syntax &quot;:\VAR&quot; - such as &quot;:\@items&quot;.</p>
<p>As with other parameters, a defaulting expression can be provided, which makes the parameter optional for the caller. If the caller does not provide a corresponding value, this value is used as if the caller passed it. In this case, note that the defaulting expression must still yield a <i>reference to</i> a container of the appropriate shape to match the declared parameter variable. While all of the &quot;=&quot;, &quot;//=&quot; and &quot;||=&quot; operators can be used here, because the value must be a reference, it is unlikely that the distinction between testing for definedness vs boolean truth will be useful.</p>
<p>Note that <i>as of version 0.41</i> optional named refalias parameters are allowed, but a limitation of the implementation means that if a corresponding value for the parameter is not provided by the caller and the defaulting expression yields a reference to an incompatible variable, the resulting exception message fails to identify the name of the variable involved; instead just quoting three questionmarks:</p>

<pre>   $ perl -E 'use Sublike::Extended &quot;sub&quot;; sub f ( :\@arr = \undef ) {}  f()'
   refaliases are experimental at -e line 1.
   Expected named argument '???' to main::f to be a reference to ARRAY at -e line 1.
</pre>
<p>The body of the function can see the value stored by the referred variable and make modifications to it. Any such modifications will be reflected in the variable whose reference was passed by the caller, or the value created by the defaulting expression if it was used.</p> <h2>KEYWORDS</h2> <h3>extended</h3>
<pre>   extended sub NAME (SIGNATURE...) { BODY... }
   extended sub (SIGNATURE...) { BODY... };
</pre>
<p>This prefix keyword enables extra parsing features when handling a &quot;sub&quot; (or other sub-like function keyword).</p>
<p>This keyword can be freely mixed with other &quot;sub&quot;-prefix keywords, such as &quot;async&quot; from Future::AsyncAwait</p>

<pre>   async extended sub f (:$param) { ... }
</pre>
<p>This can also be used with other keywords that provide &quot;sub&quot;-like syntax, such as &quot;method&quot; from Object::Pad or the core &quot;use feature 'class'&quot;.</p>

<pre>   extended method f (:$param) { ... }
</pre> <h2>TODO</h2>
<dl> 
<dt>•</dt> 
<dd>Support defined-or and true-or positional parameters even on versions of Perl before they were officially added (v5.38).</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
