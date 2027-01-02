---
title: "Syntax::Operator::Equ(3)"
name: "syntax-operator-equ"
section: "3"
letter: "s"
url: "/docs/linux/man/3-syntax-operator-equ/"
description: "\"Syntax::Operator::Equ\" – equality operators that distinguish \"undef\""
---

<p>&quot;Syntax::Operator::Equ&quot; – equality operators that distinguish &quot;undef&quot;</p> <h2>SYNOPSIS</h2>
<p>On Perl v5.38 or later:</p><pre><code>   use v5.38;
   use Syntax::Operator::Equ;
   if($x equ $y) {
      say "x and y are both undef, or both defined and equal strings";
   }
   if($i === $j) {
      say "i and j are both undef, or both defined and equal numbers";
   }</code></pre><p>Or via Syntax::Keyword::Match on Perl v5.14 or later:</p><pre><code>   use v5.14;
   use Syntax::Keyword::Match;
   use Syntax::Operator::Equ;
   match($str : equ) {
      case(undef) { say "The variable is not defined" }
      case("")    { say "The variable is defined but is empty" }
      default     { say "The string is non-empty" }
   }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides infix operators that implement equality tests of strings or numbers similar to perl's &quot;eq&quot; and &quot;==&quot; operators, except that they consider &quot;undef&quot; to be a distinct value, separate from the empty string or the number zero.</p>
<p>These operators do not warn when either or both operands are &quot;undef&quot;. They yield true if both operands are &quot;undef&quot;, false if exactly one operand is, or otherwise behave the same as the regular string or number equality tests if both operands are defined.</p>
<p>Support for custom infix operators was added in the Perl 5.37.x development cycle and is available from development release v5.37.7 onwards, and therefore in Perl v5.38 onwards. The documentation of XS::Parse::Infix describes the situation in more detail.</p>
<p>While Perl versions before this do not support custom infix operators, they can still be used via &quot;XS::Parse::Infix&quot; and hence XS::Parse::Keyword. Custom keywords which attempt to parse operator syntax may be able to use these. One such module is Syntax::Keyword::Match; see the SYNOPSIS example given above.</p> <h2>OPERATORS</h2> <h3>equ</h3>
<pre>   my $equal = $lhs equ $rhs;
</pre>
<p>Yields true if both operands are &quot;undef&quot;, or if both are defined and contain equal string values. Yields false if given exactly one &quot;undef&quot;, or two unequal strings.</p> <h3>===</h3>
<pre>   my $equal = $lhs === $rhs;
</pre>
<p>Yields true if both operands are &quot;undef&quot;, or if both are defined and contain equal numerical values. Yields false if given exactly one &quot;undef&quot;, or two unequal numbers.</p>
<p>Note that while this operator will not cause warnings about uninitialized values, it can still warn if given defined stringy values that are not valid as numbers.</p> <h2>FUNCTIONS</h2>
<p>As a convenience, the following functions may be imported which implement the same behaviour as the infix operators, though are accessed via regular function call syntax.</p>
<p>These wrapper functions are implemented using XS::Parse::Infix, and thus have an optimising call-checker attached to them. In most cases, code which calls them should not in fact have the full runtime overhead of a function call because the underlying test operator will get inlined into the calling code at compiletime. In effect, code calling these functions should run with the same performance as code using the infix operators directly.</p> <h3>is_strequ</h3>
<pre>   my $equal = is_strequ( $lhs, $rhs );
</pre>
<p>A function version of the &quot;equ&quot; stringy operator.</p> <h3>is_numequ</h3>
<pre>   my $equal = is_numequ( $lhs, $rgh );
</pre>
<p>A function version of the &quot;===&quot; numerical operator.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Syntax::Operator::Eqr - string equality and regexp match operator</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
